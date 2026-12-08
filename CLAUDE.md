# CLAUDE.md

이 레포는 HS(컨테이너스)의 병의원 DB 랜딩페이지 제작 스킬이다. 원본은 uxjoseph/landing-page-generator(Gemini 통이미지 생성기)이고,
이 포크에서는 **웹플로우 + Claude 채팅 + Higgsfield** 흐름으로 다시 만들었다.

## 브랜치 규칙
- `main` — uxjoseph 원본 그대로. 건드리지 않는다.
- 소재마다 브랜치 하나: `menopause_landing`(갱년기, 첫 기준), 이후 `diet_landing`, 의료 계열 등.
- 새 소재 브랜치는 가장 가까운 소재 브랜치에서 딴다(처음엔 `menopause_landing`). 폰트·디테일은 그 브랜치 안에서 바꾼다.
- 커밋은 HS 확인 없이 해도 된다. 수정이 HS 마음에 들면 바로 브랜치에 반영·푸시한다.

## 작업 시작
`SKILL.md` 를 먼저 읽고 그 순서(agents/01 → 05)대로 진행한다.

## 명령
```bash
pip install -r requirements.txt
python3 scripts/render.py specs/<slug>.json      # 임베드 코드 + preview.html → dist/<slug>/
python3 scripts/flag_check.py specs/<slug>.json  # 심의 위험 문구 표시
```

## 템플릿을 고칠 때
- `templates/menopause/` 의 CSS·마크업은 라이브 페이지와 1:1이다. 고친 뒤 `render.py` 결과를 미리보기로 확인한다.
- 행간·자간은 HS가 일부러 좁힌 값이다. 넓히지 않는다.
- 카피 값은 spec 으로만 바꾸고, 템플릿에 문구를 직접 넣지 않는다.
- 웹플로우 임베드 한도(5만 자)를 넘기지 않는다 — `report.json` 확인.
