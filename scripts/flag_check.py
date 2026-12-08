#!/usr/bin/env python3
"""
spec.json 카피에서 의료광고 심의 위험 문구를 '표시만' 합니다. 문구를 고치지 않습니다.
기준: references/medical-ad-flags.md

사용법
  python3 scripts/flag_check.py specs/<slug>.json            # 표 출력
  python3 scripts/flag_check.py specs/<slug>.json --md out.md # 마크다운 파일로도 저장
"""
import argparse
import json
import re
from pathlib import Path

RULES = [
    # code, 수준, 설명, 정규식
    ("SIDE_EFFECT", "높음", "부작용 관련 오인 표현", r"부작용"),
    ("SUPERLATIVE", "높음", "최상급·보장 표현", r"최고|최초|유일|100\s*%(?!\s*/?\s*무료)|완벽|보장|반드시|확실|무조건|요요\s*(없|zero|제로)|평생"),
    ("RESULT_NUM", "높음", "효과 수치 단정", r"\d+(\.\d+)?\s*(kg|킬로|㎏|cm|사이즈|인치)|(\d+\s*(주|달|개월|일))\s*만에"),
    ("EFFICACY", "중간", "효능 단정 표현", r"막습니다|막아|태우|태웁|억제|분해|높입니다|바꿔드립니다|바꿉니다|빠집니다|해결합니다"),
    ("CLINICAL", "중간", "임상·연구 표현 근거 필요", r"임상|연구로|입증|검증된"),
    ("INDUCE", "확인", "환자 유인·할인 표시 확인", r"무료|할인|증정|선착순|한정|특가|이벤트가"),
    ("SOCIAL_NUM", "확인", "신청자 수 등 수치 근거 확인", r"\d+\s*명"),
    ("PATENT", "확인", "특허 번호·상태 일치 확인", r"특허|제\s*10-\d"),
]
SECTION_RULES = {
    "reviews": ("REVIEW", "높음", "치료경험담(후기) 섹션 포함"),
    "ba": ("BA", "높음", "치료 전후 비교 사진 섹션 포함"),
}
LEVEL_ORDER = {"높음": 0, "중간": 1, "확인": 2}


def strip_tags(s: str) -> str:
    s = re.sub(r"<br\s*/?>", " / ", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.replace("&amp;", "&").replace("&rarr;", "→")


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.startswith("_"):
                continue
            yield from walk(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


def check(spec: dict) -> list:
    rows = []
    secs = spec.get("sections", {})
    for name, (code, lvl, why) in SECTION_RULES.items():
        if secs.get(name, {}).get("enabled"):
            rows.append({"level": lvl, "code": code, "where": f"sections.{name}", "text": "(섹션 전체)", "why": why})

    targets = list(walk(secs, "sections")) + list(walk(spec.get("native", {}), "native"))
    for where, raw in targets:
        if where.endswith((".enabled", ".icon", ".side", "_w", ".aspect", ".position")):
            continue
        text = strip_tags(raw)
        for code, lvl, why, pat in RULES:
            m = re.search(pat, text)
            if m:
                rows.append({"level": lvl, "code": code, "where": where, "text": text, "why": f"{why} — '{m.group(0)}'"})
    # '확인' 수준은 섹션당 유형별 1건으로 묶어 표를 짧게
    seen, merged = set(), []
    for r in rows:
        if r["level"] == "확인":
            key = (r["code"], ".".join(r["where"].split(".")[:2]).split("[")[0])
            if key in seen:
                continue
            seen.add(key)
        merged.append(r)
    merged.sort(key=lambda r: (LEVEL_ORDER[r["level"]], r["where"]))
    return merged


def to_md(rows: list) -> str:
    out = ["| 수준 | 유형 | 위치 | 문구 | 이유 |", "|---|---|---|---|---|"]
    for r in rows:
        t = r["text"] if len(r["text"]) <= 60 else r["text"][:57] + "…"
        out.append(f"| {r['level']} | {r['code']} | `{r['where']}` | {t} | {r['why']} |")
    hi = sum(1 for r in rows if r["level"] == "높음")
    out.append("")
    out.append(f"총 {len(rows)}건 (높음 {hi}건). 참고용 표시이며 최종 판단은 의료광고 심의 기준에 따릅니다.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("--md", type=Path, default=None)
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    md = to_md(check(spec))
    print(md)
    if a.md:
        a.md.write_text(md, encoding="utf-8")


if __name__ == "__main__":
    main()
