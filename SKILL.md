---
name: landing-page-generator
description: |
  병의원 DB 랜딩페이지(웹플로우) 자동 제작 스킬 — 이 브랜치(menopause_landing)는 갱년기 패키지 전용.
  검증된 라이브 페이지 구조(코드 섹션 + 사진 슬롯 + 하단 신청 도크)를 템플릿으로 두고,
  대화로 병원 정보를 받아 카피(오하시 B·C형)를 채우고, 심의 위험 문구를 표시하고,
  필요한 사진만 Higgsfield(GPT Image 2)로 만들어 웹플로우 새 페이지로 구성한다.
  Use when: 랜딩페이지, 상세페이지, DB 랜딩, 이벤트 페이지, 갱년기 패키지 페이지 제작·수정 요청 시
---

# 랜딩페이지 생성기 — 갱년기 패키지 (menopause_landing)

## 이 스킬이 하는 일
라이브로 검증된 `evtnow /menopause-apply` 페이지를 그대로 템플릿으로 삼아,
**같은 구조·같은 디자인**으로 새 병원·새 오퍼의 갱년기 랜딩을 만든다.
AI는 히어로 같은 **사진 슬롯만** 채우고, 카피·레이아웃·폼은 코드로 관리한다.
디자인 개선 레이어(`design.polish`)는 **기본 OFF**. 2026-12-08 v2 테스트에서 HS가 기존 디자인이 더 낫다고 판단함 → HS가 요청할 때만 켠다.

```
[1] 정보 수집 (대화)          agents/01-intake.md
[2] 카피 작성 (오하시 B·C형)   agents/02-copy.md        → spec.json 의 sections.* 채움
[3] 심의 위험 표시 (표시만)    agents/03-compliance.md  → scripts/flag_check.py
[4] 사진 슬롯 (히어로 먼저)    agents/04-visual.md      → HS 제공 이미지 우선, 생성은 요청 시·크레딧 확인 후
[5] 디자인 개선 (기본 OFF)     agents/06-design-polish.md → HS 요청 시에만, 사진·행간·자간 유지
[6] 렌더 + 미리보기 검수       scripts/render.py        → dist/<slug>/
[7] 웹플로우 구성 (스테이지까지) agents/05-webflow.md    → 기준 페이지 복제 후 교체, 퍼블리시는 HS가
```

## 시작 전에 (다른 대화창에서 처음 쓸 때)
1. 레포가 작업공간에 없으면 받는다:
   `git clone --depth 1 -b menopause_landing https://github.com/harold2232/landing-page-generator-hyejin`
   (수정 사항을 올려야 하면 레포를 push 권한으로 연결한 뒤 같은 브랜치에 커밋)
2. `pip install jinja2 Pillow` (없을 때만)
3. 웹플로우·Higgsfield 연결 도구가 이 대화에 있는지 확인한다. 없으면 HS에게 연결을 요청한다.

## 반드시 지킬 규칙
- **HS의 디자인 값은 되돌리지 않는다.** 줄간격·자간은 일부러 좁게 쓴 값이다. 템플릿 CSS의 행간/자간을 넓히지 말 것.
- **시킨 것만 옮기지 않는다.** 상세페이지답게, AI 티 나지 않게 디자이너 관점에서 판단해 개선안을 함께 낸다(단, 적용 전 설명).
- **Higgsfield 크레딧은 견적을 보여주고 확인받은 뒤에만 쓴다.** 히어로 1장 먼저 → 확인 → 나머지.
- **B/A·원장·후기 사진은 병원 제공 실사만.** AI로 만들지 않는다(허위·과장 광고가 된다).
- **심의 위험은 표시만 한다.** 문구를 임의로 고치지 않고, 표와 함께 대안을 제안만 한다.
- **웹플로우는 퍼블리시하지 않는다.** 페이지 구성·저장까지만, 퍼블리시는 HS가 승인 후 직접.
- 영어 문구를 만들면 한글 번역을 같이 준다.
- 파일을 크게 만들거나 구조를 바꾸기 전에는 주요 방향을 먼저 확인한다.

## 파일 지도
| 경로 | 내용 |
|---|---|
| `templates/menopause/spec.json` | 기본값 = 현재 라이브 페이지. 새 페이지는 이걸 복사해 `specs/<slug>.json` 으로 작성 |
| `templates/menopause/mobile/body.html` | 본문 섹션 9개 (히어로·혜택·기전 그래프·인슐린·특허·후기·B/A·원장 클로징) |
| `templates/menopause/mobile/style.html` | 공통 스타일 (색·폰트·애니메이션 — 라이브와 동일) |
| `templates/menopause/mobile/hero.html` | 히어로 사진 + 블랙 그라데이션 + 손글씨 키워드 |
| `templates/menopause/mobile/polish.html` | 디자인 개선 레이어 (덮어쓰기 CSS, 켜고 끄기 가능) |
| `templates/menopause/form-scripts/` | 신청 도크·약관 모달·UTM·리다이렉트 스크립트 (라이브 원본) |
| `templates/menopause/form.md` | 웹플로우 기본 폼 구조와 바꿀 수 있는 값 |
| `templates/menopause/pc/` | PC 버전 (작업 예정 — README 참고) |
| `references/` | 오하시 카피 규칙, 심의 위험 기준, 웹플로우 기준 페이지 정보 |
| `scripts/render.py` | spec → 임베드 코드 + preview.html |
| `scripts/flag_check.py` | spec 카피의 심의 위험 문구 표시 |

## 산출물
- `specs/<slug>.json` — 이번 페이지의 모든 값 (다음 수정 때 이것만 고치면 됨)
- `dist/<slug>/` — 웹플로우에 넣을 임베드 코드, 미리보기, 리포트 (git 에는 올리지 않음)
- 웹플로우 새 페이지 + 땡큐 페이지 (미퍼블리시 상태)
