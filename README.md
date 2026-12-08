# 병의원 랜딩페이지 생성기 — 갱년기 패키지 (menopause_landing)

웹플로우에서 검증된 갱년기 패키지 DB 랜딩(`/menopause-apply`)을 템플릿으로 만들어,
새 병원·새 오퍼의 랜딩을 같은 품질로 빠르게 만드는 Claude 스킬입니다.

> 원본: [uxjoseph/landing-page-generator](https://github.com/uxjoseph/landing-page-generator) (Gemini API 통이미지 방식)
> 이 브랜치: API 키 없이 Claude 채팅에서 Higgsfield·웹플로우 연결로 실행

## 흐름
```
대화로 정보 수집 → 오하시 B·C형 카피 → 심의 위험 표시 → 히어로 사진(Higgsfield, 확인 후)
→ render.py 로 임베드 코드·미리보기 → 웹플로우 기준 페이지 복제 후 교체 (퍼블리시는 사람이)
```

## 구조
```
SKILL.md                       오케스트레이터
agents/01-intake.md            대화형 정보 수집
agents/02-copy.md              카피 (칸별 최대 글자 수)
agents/03-compliance.md        심의 위험 표시
agents/04-visual.md            사진 슬롯·히어로 프롬프트
agents/05-webflow.md           웹플로우 구성 절차
templates/menopause/
  spec.json                    기본값 = 라이브 페이지
  mobile/body|style|hero.html  임베드 템플릿 (라이브와 1:1)
  form-scripts/                신청 도크 스크립트 원본
  form.md                      웹플로우 기본 폼 구조
  pc/README.md                 PC 버전 계획
references/                    카피 규칙 · 심의 기준 · 웹플로우 기준 페이지
scripts/render.py              spec → dist/<slug>/ (임베드 + preview.html)
scripts/flag_check.py          심의 위험 문구 표
specs/                         페이지별 spec
```

## 빠른 실행
```bash
pip install -r requirements.txt
cp templates/menopause/spec.json specs/new-page.json   # 값 수정
python3 scripts/flag_check.py specs/new-page.json
python3 scripts/render.py specs/new-page.json          # dist/new-page/preview.html 확인
```
