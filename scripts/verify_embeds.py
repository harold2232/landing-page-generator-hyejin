#!/usr/bin/env python3
"""
웹플로우에 넣은 임베드 코드가 render 결과와 한 글자도 다르지 않은지 확인합니다.

웹플로우 `data_element_settings_tool > get_settings`(key: code)를 여러 임베드에 한 번에 호출하면
결과가 커서 파일로 저장됩니다. 그 파일과 dist 폴더를 넘기면 라벨별로 비교합니다.
라벨은 body / hero / style / redirect 로 붙여서 호출하세요.

사용법
  python3 scripts/verify_embeds.py <get_settings 결과 파일> dist/<slug>
"""
import json
import sys
from pathlib import Path

TARGETS = {
    "body": "mobile/body.html",
    "hero": "mobile/hero.html",
    "style": "mobile/style.html",
    "redirect": "form-scripts/redirect.html",
}


def extract(path: Path) -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    blocks = raw if isinstance(raw, list) else [raw]
    codes = {}
    for blk in blocks:
        text = blk.get("text", "") if isinstance(blk, dict) else str(blk)
        for line in text.split("\n"):
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                d = json.loads(line)
                codes[d["label"]] = d["result"][0]["data"]["searches"][0]["matches"][0]["value"]["value"]["value"]
            except Exception:
                continue
    return codes


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    codes = extract(Path(sys.argv[1]))
    dist = Path(sys.argv[2])
    ok = True
    for label, rel in TARGETS.items():
        if label not in codes:
            continue
        want = (dist / rel).read_text(encoding="utf-8").strip()
        got = codes[label].strip()
        same = want == got
        ok &= same
        print(f"{label:9s} {'일치' if same else f'다름 (웹플로우 {len(got):,}자 / 렌더 {len(want):,}자)'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
