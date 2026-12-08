#!/usr/bin/env python3
"""
spec.json + 템플릿 → 웹플로우에 붙여넣을 임베드 코드와 확인용 미리보기를 만듭니다.

사용법
  python3 scripts/render.py templates/menopause/spec.json            # 기본 출력: dist/<slug>/
  python3 scripts/render.py my_spec.json --out dist/test

출력
  dist/<slug>/mobile/body.html     → 웹플로우 본문 HtmlEmbed (section_links7 안)
  dist/<slug>/mobile/style.html    → 공통 스타일 HtmlEmbed
  dist/<slug>/mobile/hero.html     → 히어로 스타일 HtmlEmbed
  dist/<slug>/form-scripts/redirect.html → 신청 완료 이동 스크립트 (폼 안 HtmlEmbed)
  dist/<slug>/preview.html         → 상단바·하단 신청 도크까지 붙인 확인용 페이지
  dist/<slug>/report.json          → 임베드별 글자 수, 경고

spec 의 meta.template 으로 templates/<이름>/ 를 찾습니다. spec 이 다른 위치에 있어도 됩니다.
"""
import argparse
import base64
import json
import mimetypes
import sys
from pathlib import Path

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined
except ImportError:  # 다른 대화창의 새 작업공간에서 처음 돌릴 때
    sys.exit("jinja2 가 필요합니다: pip install jinja2 (필요하면 --break-system-packages)")

ROOT = Path(__file__).resolve().parent.parent
EMBED_LIMIT = 50_000          # 웹플로우 HtmlEmbed 글자 수 한도
DATA_URI_LIMIT = 40_000       # 이보다 큰 로컬 이미지는 웹플로우 에셋으로 올려서 URL 로 넣을 것


def load_spec(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def resolve_image(url: str, tpl_dir: Path, warnings: list) -> str:
    """http(s) URL 은 그대로, 템플릿 폴더 기준 로컬 경로는 data URI 로."""
    if not url:
        warnings.append("비어 있는 이미지 URL 이 있습니다")
        return ""
    if url.startswith(("http://", "https://", "data:")):
        return url
    p = (tpl_dir / url).resolve()
    if not p.exists():
        warnings.append(f"로컬 이미지 없음: {url}")
        return ""
    mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode()
    if len(data) > DATA_URI_LIMIT:
        warnings.append(f"{url} 가 커서({len(data):,}자) 임베드 한도를 넘길 수 있습니다 → 웹플로우 에셋으로 올려 URL 로 바꾸세요")
    return f"data:{mime};base64,{data}"


def build_context(spec: dict, tpl_dir: Path, warnings: list) -> dict:
    im = spec["images"]
    hero = im["hero"]
    img = {
        "hero": resolve_image(hero["url"], tpl_dir, warnings),
        "hero_aspect": hero.get("aspect", "274/224"),
        "hero_position": hero.get("position", "center"),
        "doctor": resolve_image(im["doctor"]["url"], tpl_dir, warnings),
        "ba": [
            {
                "before": resolve_image(r["before"], tpl_dir, warnings),
                "after": resolve_image(r["after"], tpl_dir, warnings),
                "position": r.get("position", "center center"),
            }
            for r in im.get("ba", [])
        ],
    }
    ctx = dict(spec)
    ctx["img"] = img
    return ctx


def make_env(tpl_dir: Path) -> Environment:
    # CSS 안의 "{#" 와 충돌하지 않도록 주석 구분자를 {## ##} 로 바꿉니다.
    return Environment(
        loader=FileSystemLoader(str(tpl_dir)),
        autoescape=False,
        undefined=StrictUndefined,
        comment_start_string="{##",
        comment_end_string="##}",
        keep_trailing_newline=True,
    )


PREVIEW_SHELL = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>[미리보기] {title}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>
html,body{{margin:0;background:#e9e6e8;}}
.pv-frame{{max-width:{maxw};margin:0 auto;background:#fff;min-height:100vh;position:relative;padding-bottom:150px;}}
#jt-topbar{{position:sticky;top:0;z-index:20;display:flex;justify-content:center;align-items:center;font-family:Pretendard,sans-serif;font-weight:700;}}
.pv-dock{{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:100%;max-width:{maxw};z-index:30;background:#fff;border-radius:18px 18px 0 0;
  box-shadow:0 -10px 30px -12px rgba(0,0,0,.35);padding:14px 16px 16px;font-family:Pretendard,sans-serif;box-sizing:border-box;}}
.pv-dock .row{{display:grid;grid-template-columns:1fr 1.6fr;gap:8px;margin-bottom:8px;}}
.pv-dock label{{display:block;font-size:12px;font-weight:800;color:#241b29;margin-bottom:4px;}}
.pv-dock .in{{height:40px;border:1px solid #eadde3;border-radius:10px;background:#faf7f8;}}
.pv-dock .sel{{height:40px;border:1px solid #eadde3;border-radius:10px;background:#faf7f8;display:flex;align-items:center;padding:0 12px;font-size:13px;color:#7b6a74;margin-bottom:10px;}}
.pv-note{{font:600 11px/1.4 Pretendard,sans-serif;color:#a2939c;text-align:center;margin:6px 0 0;}}
#jjang-submit{{display:block;width:100%;height:50px;border-radius:12px;font-family:Pretendard,sans-serif;font-size:17px;}}
</style>
{style}
{hero}
</head><body>
<div class="pv-frame">
  <div id="jt-topbar" class="jt-topbar"><span class="jt-topbar-text">{tb_before}</span>&nbsp;<span class="jt-topbar-num">{tb_num}</span><span class="jt-topbar-text">{tb_after}</span></div>
{body}
</div>
<div class="pv-dock">
  <div class="row"><div><label>이름</label><div class="in"></div></div><div><label>연락처</label><div class="in"></div></div></div>
  <label>{interest_label}</label><div class="sel">{interest_first} ▾</div>
  <button id="jjang-submit" type="button">{submit}</button>
  <p class="pv-note">※ 미리보기용 모형 폼입니다. 실제 폼은 웹플로우 기본 요소로 유지됩니다.</p>
</div>
</body></html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    spec = load_spec(args.spec)
    tpl_name = spec["meta"]["template"]
    tpl_dir = ROOT / "templates" / tpl_name
    if not tpl_dir.exists():
        sys.exit(f"템플릿 폴더가 없습니다: {tpl_dir}")

    warnings: list = []
    ctx = build_context(spec, tpl_dir, warnings)
    env = make_env(tpl_dir)

    out = args.out or (ROOT / "dist" / spec["page"]["slug"])
    (out / "mobile").mkdir(parents=True, exist_ok=True)
    (out / "form-scripts").mkdir(parents=True, exist_ok=True)

    rendered = {}
    for name in ("body", "style", "hero"):
        html = env.get_template(f"mobile/{name}.html").render(**ctx).strip() + "\n"
        rendered[name] = html
        (out / "mobile" / f"{name}.html").write_text(html, encoding="utf-8")

    redirect = env.get_template("form-scripts/redirect.html").render(**ctx)
    (out / "form-scripts" / "redirect.html").write_text(redirect, encoding="utf-8")

    sizes = {k: len(v) for k, v in rendered.items()}
    for k, n in sizes.items():
        if n > EMBED_LIMIT:
            warnings.append(f"{k} 임베드가 {n:,}자로 웹플로우 한도({EMBED_LIMIT:,}자)를 넘습니다")

    nat = spec["native"]
    preview = PREVIEW_SHELL.format(
        title=spec["page"]["title"],
        maxw=spec["theme"].get("mobile_max_width", "414px"),
        style=rendered["style"],
        hero=rendered["hero"],
        body=rendered["body"],
        tb_before=nat["topbar"]["before"],
        tb_num=nat["topbar"]["num"],
        tb_after=nat["topbar"]["after"],
        interest_label=nat["interest_label"],
        interest_first=(nat["interest_options"] or ["선택"])[0],
        submit=nat.get("submit_text") or "무료 상담 신청하기",
    )
    (out / "preview.html").write_text(preview, encoding="utf-8")

    report = {"out": str(out), "embed_sizes": sizes, "warnings": warnings}
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
