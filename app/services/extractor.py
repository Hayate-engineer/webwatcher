import json
from bs4 import BeautifulSoup


def extract_value(html: str, selector: str) -> str:
    """
    selector の指定で値を抽出する。

    対応:
    - selector が空 or "body" → HTML本文テキスト（HTMLじゃない場合は全文）
    - selector が "json:uuid" のように "json:" で始まる → JSONからキーで取得
    - それ以外 → CSSセレクタとして soup.select_one(selector) のテキスト
    """
    sel = (selector or "").strip()

    # JSON抽出（例: "json:uuid"）
    if sel.startswith("json:"):
        key = sel.split("json:", 1)[1].strip()
        try:
            data = json.loads(html)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON decode failed: {e}")

        if key not in data:
            raise ValueError(f"JSON key not found: {key}")

        return str(data[key])

    # HTML抽出
    soup = BeautifulSoup(html, "html.parser")

    # selector 未指定 or body → 本文テキスト
    if sel == "" or sel.lower() == "body":
        body = soup.body
        if body is None:
            # HTMLではない（JSON等）場合は、そのまま返す
            return html.strip()
        return body.get_text(" ", strip=True)

    node = soup.select_one(sel)
    if node is None:
        raise ValueError(f"Selector not found: {sel}")

    return node.get_text(" ", strip=True)