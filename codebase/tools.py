"""Công cụ chỉ đọc cho Fire Tutor; dữ liệu bài minh họa tự viết."""
import json
import re
import unicodedata
from pathlib import Path
from tracing import tool

DATA = Path(__file__).resolve().parents[1] / "data" / "lesson.json"
STOP = set("la va cua cho trong mot nhung gi toi ban minh ve nhu khi thi co duoc khong hay nao de voi nay do the sao bao nhieu".split())

def terms(text):
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return set(re.findall(r"[a-z0-9]+", text)) - STOP

@tool
def search_lesson(query: str) -> list:
    """search_lesson · Input: câu hỏi · Output: tối đa 4 đoạn code/title/text.
    Không tác động ra ngoài; chỉ đọc data/lesson.json. Tìm từ khóa là baseline, chưa phải tìm kiếm ngữ nghĩa.
    """
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    words = terms(query)
    ranked = sorted(((len(words & terms(p["title"] + " " + p["text"])), p) for p in rows), key=lambda item: item[0], reverse=True)
    return [p for score, p in ranked[:4] if score > 0]

@tool
def validate_citations(citations: list, passages: list) -> bool:
    """validate_citations · Input: mã trích dẫn và đoạn đã tìm · Output: bool.
    Không tác động ra ngoài. Chỉ kiểm mã tồn tại trong ngữ cảnh; không kiểm hỗ trợ ngữ nghĩa.
    """
    allowed = {p["code"] for p in passages}
    return bool(citations) and all(isinstance(c, str) and c in allowed for c in citations)
