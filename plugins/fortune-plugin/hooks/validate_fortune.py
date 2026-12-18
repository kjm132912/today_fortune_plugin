import json
import re
import sys

MAX_LEN = 200
BANNED = ["로또", "복권", "투자", "주식", "매수", "매도", "진단", "질병", "수술", "반드시", "사망", "죽음"]
TEMPLATE = re.compile(
    r"^🔮 오늘의 운세 \(\d{1,2}/\d{1,2}\)\n\n"
    r"♈ [^\n]+\n"
    r"🐭 [^\n]+\n"
    r"🧠 [^\n]+\n"
    r"🍀 행운: [^\n]+\n\n"
    r"※ 재미로만 보세요$"
)


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def block(reason):
    print(f"fortune-plugin 훅: 전송 차단 - {reason}", file=sys.stderr)
    sys.exit(2)


def main():
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    candidates = [s for s in strings(data.get("tool_input", {})) if "오늘의 운세" in s]
    if not candidates:
        sys.exit(0)

    text = max(candidates, key=len).replace("\r\n", "\n")
    if len(text) > MAX_LEN:
        block(f"{len(text)}자 (최대 {MAX_LEN}자). 항목 문장을 줄일 것")
    hits = [w for w in BANNED if w in text]
    if hits:
        block(f"금지어 포함: {', '.join(hits)}")
    if not TEMPLATE.match(text):
        block("양식 불일치. SKILL.md 양식(줄바꿈·빈 줄 포함)대로 다시 작성할 것")
    sys.exit(0)


if __name__ == "__main__":
    main()
