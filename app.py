import json
import re

import streamlit as st

from src.assistant import answer_message, load_store_rules
from src.llm import ROOT, LLMError

TOPICS = {
    "iade": "İade",
    "degisim": "Değişim",
    "kusurlu_yanlis_urun": "Kusurlu veya yanlış ürün",
    "teslimat": "Teslimat",
    "odeme_kampanya": "Ödeme ve kampanya",
    "diger": "Diğer",
}
URGENCIES = {"dusuk": "Düşük", "orta": "Orta", "yuksek": "Yüksek"}
DECISIONS = {
    "uygun": "Uygun",
    "uygun_degil": "Uygun değil",
    "bilgi_eksik": "Bilgi eksik",
    "yetkiliye_aktar": "Yetkiliye aktar",
}
CARDS = ["Karar", "Aciliyet", "Konu", "Kural"]
FILTERS = ["Tümü", "Bekleyen", "İncelenen"]
STYLE = """
<style>
.block-container {padding-top: 1.25rem; padding-bottom: 1.5rem;}
.block-container h3 {font-size: 1.15rem; padding: 0.15rem 0;}
.st-key-inbox_card, .st-key-work_card {background: #FFFFFF;}
.icon {
    font-family: "Material Symbols Rounded";
    font-weight: 400;
    line-height: 1;
    vertical-align: middle;
    margin-right: 0.35rem;
}
.header {
    background: #2F5D50;
    border-radius: 0.7rem;
    padding: 0.8rem 1.5rem;
    margin-bottom: 0.75rem;
    color: #DCE7E2;
}
.header-title {font-size: 1.7rem; font-weight: 700; color: #FFFFFF;}
.count {
    background: #E6EFEB;
    border-radius: 1rem;
    padding: 0.1rem 0.6rem;
    margin-left: 0.4rem;
    font-size: 0.85rem;
    font-weight: 400;
}
.inbox-title {font-size: 1.15rem; font-weight: 600;}
.st-key-inbox_list [role="radiogroup"] {gap: 0.5rem;}
.st-key-inbox_list [role="radiogroup"] label {
    width: 100%;
    margin: 0;
    padding: 0.55rem 0.75rem;
    border: 1px solid #D5DBD8;
    border-radius: 0.5rem;
}
.st-key-inbox_list [role="radiogroup"] label:hover {background: #F3F5F4;}
.st-key-inbox_list [role="radiogroup"] label:has(input:checked) {
    background: #E6EFEB;
    border-color: #2F5D50;
}
.st-key-inbox_list [role="radiogroup"] p {
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 2;
    overflow: hidden;
    font-size: 0.9rem;
}
.cards {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.75rem;
    margin-bottom: 1rem;
}
.card {
    background: #F3F5F4;
    border: 1px solid #D5DBD8;
    border-radius: 0.5rem;
    padding: 0.6rem 0.75rem;
    min-height: 5rem;
}
.value {
    display: inline-block;
    background: #DCE7E2;
    border-radius: 0.9rem;
    padding: 0.1rem 0.7rem;
    margin-top: 0.35rem;
    font-size: 0.9rem;
}
.st-key-work_card textarea:disabled {background: #EEF1F0;}
.st-key-work_card button:disabled {
    background: #2F5D50;
    border-color: #2F5D50;
    color: #FFFFFF;
    opacity: 0.4;
}
.st-key-work_card [data-testid="stCode"] * {
    font-family: "Source Sans", sans-serif !important;
}
</style>
"""
HEADER = """
<div class="header">
<div class="header-title"><span class="icon">spa</span>Manolya Asistan</div>
<div>Manolya Boutique Destek Ekibi İçin Cevap Hazırlama Ekranı</div>
</div>
"""


@st.cache_data
def load_messages():
    path = ROOT / "data" / "final_messages.json"
    return [item["message"] for item in json.loads(path.read_text(encoding="utf-8"))]


@st.cache_data
def load_rule_names():
    rules, _ = load_store_rules()
    return dict(re.findall(r"^### (K\d{2}) - (.+)$", rules, re.MULTILINE))


def lower_turkish(text):
    return text.replace("İ", "i").replace("I", "ı").lower()


def filter_messages(status, query):
    reviews = st.session_state.reviews
    messages = load_messages()
    if status == "Bekleyen":
        messages = [message for message in messages if message not in reviews]
    elif status == "İncelenen":
        messages = [message for message in messages if message in reviews]
    query = lower_turkish(query.strip())
    return [message for message in messages if query in lower_turkish(message)]


def get_review():
    return st.session_state.reviews.get(st.session_state.message.strip())


def load_reply():
    review = get_review()
    st.session_state.reply = review["reply"] if review else ""


def select_message():
    if st.session_state.selected:
        st.session_state.message = st.session_state.selected
        load_reply()


def edit_reply():
    get_review().update(reply=st.session_state.reply, approved=False)


def approve():
    get_review()["approved"] = True


def inspect_message():
    message = st.session_state.message.strip()
    if not message:
        st.warning("Lütfen bir müşteri mesajı seçin veya yazın.")
        return
    try:
        with st.spinner("Mesaj inceleniyor..."):
            result = answer_message(message)
    except LLMError as error:
        st.error(str(error))
        return
    st.session_state.reviews[message] = {
        "result": result,
        "reply": result["reply"],
        "approved": False,
    }
    load_reply()
    st.rerun()


def show_inbox():
    title = st.empty()
    query = st.text_input(
        "Mesajlarda ara",
        placeholder="Mesajlarda ara...",
        icon=":material/search:",
        label_visibility="collapsed",
    )
    status = st.segmented_control(
        "Durum",
        FILTERS,
        default="Tümü",
        required=True,
        label_visibility="collapsed",
    )
    messages = filter_messages(status, query)
    title.markdown(
        '<div class="inbox-title">Gelen Müşteri Mesajları'
        f'<span class="count">{len(messages)}</span></div>',
        unsafe_allow_html=True,
    )
    with st.container(height=440, border=False, key="inbox_list"):
        if not messages:
            st.caption("Bu bölümde mesaj yok.")
            return
        st.radio(
            "Gelen müşteri mesajları",
            messages,
            index=None,
            key="selected",
            on_change=select_message,
            label_visibility="collapsed",
        )


def show_evaluation(result):
    values = {name: [] for name in CARDS}
    if result:
        rule_names = load_rule_names()
        values = {
            "Karar": [DECISIONS[result["decision"]]],
            "Aciliyet": [URGENCIES[result["urgency"]]],
            "Konu": [TOPICS[topic] for topic in result["topic"]],
            "Kural": [f"{rule_names[rule]} ({rule})" for rule in result["rules"]],
        }
    cards = ""
    for name in CARDS:
        items = "".join(f'<div><span class="value">{v}</span></div>' for v in values[name])
        cards += f'<div class="card"><div>{name}</div>{items}</div>'
    st.markdown(f'<div class="cards">{cards}</div>', unsafe_allow_html=True)


def show_reply(review):
    st.text_area(
        "Cevap taslağı",
        key="reply",
        height=130,
        on_change=edit_reply,
        disabled=review is None,
        label_visibility="collapsed",
    )
    st.caption(":material/info: Onaylamadan önce kontrol edin, gerekirse düzeltin.")
    reply = st.session_state.reply.strip()
    st.button("Cevabı Onayla", type="primary", on_click=approve, disabled=not reply)
    if review and review["approved"] and reply:
        st.success("Cevap onaylandı. Metni kopyalayıp müşteriye gönderebilirsiniz.")
        st.code(reply, language=None, wrap_lines=True)


st.set_page_config(page_title="Manolya Asistan", page_icon="🌸", layout="wide")
st.session_state.setdefault("message", "")
st.session_state.setdefault("reply", "")
st.session_state.setdefault("reviews", {})

st.markdown(STYLE + HEADER, unsafe_allow_html=True)

inbox, work = st.columns([1, 2], gap="small")

with inbox.container(border=True, height="stretch", key="inbox_card"):
    show_inbox()

with work.container(border=True, height="stretch", key="work_card"):
    st.subheader("Müşteri Mesajı")
    st.text_area(
        "Müşteri mesajı",
        key="message",
        height=100,
        placeholder="Soldan bir mesaj seçin veya buraya yapıştırın.",
        on_change=load_reply,
        label_visibility="collapsed",
    )
    if st.button("Mesajı İncele", type="primary", icon=":material/search:"):
        inspect_message()
    current = get_review()
    st.subheader("Değerlendirme")
    show_evaluation(current["result"] if current else None)
    st.subheader("Cevap Taslağı")
    show_reply(current)
