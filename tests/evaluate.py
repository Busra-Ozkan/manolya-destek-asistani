import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.assistant import RUNNERS, answer_message
from src.llm import LLMError

FIELDS = {
    "topic": "Konu",
    "urgency": "Aciliyet",
    "rules": "Kural",
    "decision": "Karar",
}
WORKERS = 4


def is_match(expected, actual):
    if isinstance(expected, list):
        return set(expected) == set(actual)
    return expected == actual


def evaluate_message(item, version):
    row = {"id": item["id"], "version": version, "message": item["message"]}
    try:
        output = answer_message(item["message"], version)
    except LLMError as error:
        return {**row, "error": str(error)}
    matches = {
        field: is_match(item["expected"][field], output[field]) for field in FIELDS
    }
    return {
        **row,
        "expected": item["expected"],
        "output": output,
        "matches": matches,
    }


def show(value):
    return ", ".join(value) if isinstance(value, list) else value or "(boş)"


def build_report(rows):
    versions = list(RUNNERS)
    done = {v: [r for r in rows if r["version"] == v and "error" not in r] for v in versions}

    lines = [
        "## Doğru sayıları",
        "",
        "| Alan | " + " | ".join(versions) + " |",
        "|---" * (len(versions) + 1) + "|",
    ]
    for field, title in FIELDS.items():
        cells = [
            f"{sum(r['matches'][field] for r in done[v])}/{len(done[v])}"
            for v in versions
        ]
        lines.append(f"| {title} | " + " | ".join(cells) + " |")

    rewritten = sum(len(r["output"]["drafts"]) > 1 for r in done["v3"])
    escalated = sum(not r["output"]["checks"][-1]["compliant"] for r in done["v3"])
    lines += [
        "",
        f"v3'te yeniden yazılan taslak: {rewritten}, "
        f"kontrolü geçemeyip yetkiliye aktarılan: {escalated}",
        "",
        "## Yanlış etiketler",
        "",
        "| Mesaj | Sürüm | Alan | Beklenen | Gelen |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        for field, title in FIELDS.items():
            if "error" not in row and not row["matches"][field]:
                expected = show(row["expected"][field])
                actual = show(row["output"][field])
                lines.append(
                    f"| {row['id']} | {row['version']} | {title} | {expected} | {actual} |"
                )

    errors = [r for r in rows if "error" in r]
    if errors:
        lines += ["", "## Tamamlanamayan istekler", ""]
        lines += [f"- {r['id']} {r['version']}: {r['error']}" for r in errors]

    lines += ["", "## Cevap taslakları", ""]
    previous_id = None
    for row in rows:
        if row["id"] != previous_id:
            lines += [f"### {row['id']}", "", f"> {row['message']}", ""]
            previous_id = row["id"]
        if "error" not in row:
            reply = " ".join(row["output"]["reply"].split())
            lines += [f"**{row['version']}:** {reply}", "", "Uydurma söz: ", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--set", choices=["dev", "final"], default="dev")
    set_name = parser.parse_args().set

    path = ROOT / "data" / f"{set_name}_messages.json"
    items = json.loads(path.read_text(encoding="utf-8"))
    jobs = [(item, version) for item in items for version in RUNNERS]
    with ThreadPoolExecutor(WORKERS) as pool:
        rows = list(pool.map(lambda job: evaluate_message(*job), jobs))

    run_time = datetime.now()
    report = build_report(rows)
    output_path = ROOT / "results" / f"{set_name}_{run_time:%Y%m%d_%H%M%S}"
    output_path.with_suffix(".json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    output_path.with_suffix(".md").write_text(report + "\n", encoding="utf-8")
    print(report.split("## Cevap taslakları")[0])
    print(f"Kaydedildi: {output_path}.md ve .json")


if __name__ == "__main__":
    main()
