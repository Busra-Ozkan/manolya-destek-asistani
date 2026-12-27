import re
from typing import get_args

from src.llm import ROOT, generate
from src.schemas import (
    Classification,
    Decision,
    DraftReply,
    FullAnswer,
    RuleCheck,
    Topic,
    Urgency,
)

MAX_REWRITES = 1
ESCALATION_REPLY = (
    "Merhaba, mesajınız incelenmesi için yetkili ekibimize iletilecektir."
)
V1_FIELDS = {
    "Konu": "topic",
    "Aciliyet": "urgency",
    "Kural": "rules",
    "Karar": "decision",
    "Cevap": "reply",
}


def load_store_rules():
    text = (ROOT / "data" / "store_rules.md").read_text(encoding="utf-8")
    _, text = text.split("## Kurallar\n", 1)
    rules, text = text.split("## Etiket tanımları\n", 1)
    label_definitions, _ = text.split("## Dayanaklar\n", 1)
    return rules.strip(), label_definitions.strip()


def build_prompt(file_name, **values):
    template = (ROOT / "prompts" / file_name).read_text(encoding="utf-8")
    rules, label_definitions = load_store_rules()
    values.update(rules=rules, label_definitions=label_definitions)
    names = "|".join(values)
    return re.sub(rf"\{{({names})\}}", lambda match: values[match[1]], template)


def find_labels(text, labels):
    text = text.translate(str.maketrans("İIıçğöşüÇĞÖŞÜ", "iiicgosuCGOSU")).lower()
    text = re.sub(r"[^a-z]+", "_", text)
    pattern = "|".join(sorted(labels, key=len, reverse=True))
    return re.findall(rf"(?<![a-z])(?:{pattern})(?![a-z])", text)


def parse_v1(text):
    result = {"topic": [], "urgency": "", "rules": [], "decision": "", "reply": ""}
    names = "|".join(V1_FIELDS)
    pattern = rf"^\W*({names})\W*:\W*?(.*?)(?=^\W*(?:{names})\W*:|\Z)"
    for name, value in re.findall(pattern, text, re.MULTILINE | re.DOTALL):
        field = V1_FIELDS[name]
        if field == "reply":
            result[field] = value.strip(" *\n")
        elif field == "rules":
            result[field] = re.findall(r"K\d{2}", value)
        elif field == "topic":
            result[field] = find_labels(value, get_args(Topic))
        else:
            labels = get_args(Urgency if field == "urgency" else Decision)
            result[field] = next(iter(find_labels(value, labels)), "")
    return result


def run_v1(message):
    return parse_v1(generate(build_prompt("v1_zero_shot.md", message=message)))


def run_v2(message):
    prompt = build_prompt("v2_role_few_shot.md", message=message)
    return generate(prompt, FullAnswer).model_dump()


def run_v3(message):
    prompt = build_prompt("v3_1_classify.md", message=message)
    classification = generate(prompt, Classification)
    labels = classification.model_dump_json()

    drafts, checks = [], []
    problems = "Yok"
    for _ in range(MAX_REWRITES + 1):
        prompt = build_prompt(
            "v3_2_write_reply.md",
            message=message,
            classification=labels,
            problems=problems,
        )
        drafts.append(generate(prompt, DraftReply).reply)

        prompt = build_prompt(
            "v3_3_check_rules.md",
            message=message,
            classification=labels,
            reply=drafts[-1],
        )
        checks.append(generate(prompt, RuleCheck).model_dump())
        if checks[-1]["compliant"]:
            break
        problems = "\n".join(
            f"- {problem}" for problem in checks[-1]["problems"]
        ) or "Taslak mağaza kurallarına uymuyor."

    result = classification.model_dump()
    result["reply"] = drafts[-1]
    if not checks[-1]["compliant"]:
        result["decision"] = "yetkiliye_aktar"
        result["rules"] = sorted({*result["rules"], "K09"})
        result["reply"] = ESCALATION_REPLY
    return {**result, "drafts": drafts, "checks": checks}


RUNNERS = {"v1": run_v1, "v2": run_v2, "v3": run_v3}


def answer_message(message, version="v3"):
    return RUNNERS[version](message)
