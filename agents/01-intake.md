# 01 · 정보 수집 (대화형)

## 목적
새 갱년기 랜딩에 필요한 값을 HS에게 **대화로** 받아 `specs/<slug>.json` 초안을 만든다.
기본값은 `templates/menopause/spec.json`(현재 라이브 페이지)이다. 바뀌는 것만 묻는다.

## 진행 방식
- 질문은 한 번에 4개 이하, 가능하면 선택지(AskUserQuestion)로. 이미 알고 있는 값은 다시 묻지 않는다.
- "현재 라이브와 동일"이 기본 답이 되도록 각 질문에 현재 값을 같이 보여준다.
- 사진은 "있다/없다"뿐 아니라 **실사인지**를 꼭 확인한다(B/A·원장·후기 사진은 실사만 가능).

## 질문 순서
### 1차 — 페이지·병원
| 항목 | spec 위치 | 현재 값 |
|---|---|---|
| 병원명 / 캠페인명 | `meta.client`, `meta.campaign` | 짱한의원 / 갱년기 패키지 |
| 새 페이지 주소(slug) | `page.slug`, `page.complete_slug`, `page.complete_path` | menopause-apply / menopause-complete |
| 기존 페이지 수정인지, 새 페이지인지 | (작업 방식) | — |
| 광고 매체 | (카피 톤 참고) | 메타 |

### 2차 — 오퍼
| 항목 | spec 위치 | 현재 값 |
|---|---|---|
| 메인 오퍼·한정 조건 | `sections.benefit.limit/offer/badge/addon` | 선착순 30명 / 다이어트 체질 무료 상담 / 100% 무료 / 대표원장 1:1 진맥 |
| 추가 혜택 패키지(2개) | `sections.benefit.packages` | 환 패키지 · 한약 패키지 |
| 혜택 조건 주석 | `sections.benefit.note` | 3개월 이상 패키지 구매 시 |
| 폼 관심 항목 라벨·선택지 | `native.interest_label/options` | ⚠ 현재 "관심있는 다이어트 이벤트" + 다이어트 3종 (다이어트 페이지 문구가 그대로 남아 있음) |
| 상단 신청자 수 바 | `native.topbar` | 최근 7일 동안 263명 |

### 3차 — 근거·자료
| 항목 | spec 위치 | 확인할 것 |
|---|---|---|
| 특허 번호·상태 | `sections.patent.rows` | 번호와 등록/출원 상태가 실제와 같은지 |
| 후기 | `sections.reviews.items` | 실제 후기인지, 게재 동의를 받았는지 |
| B/A 사진 3쌍 | `images.ba` | 병원 제공 실사인지, 게재 동의 |
| 원장 사진 | `images.doctor` | 병원 제공 실사 |
| 히어로 | `images.hero` | 실사 제공 / AI 생성 / 기존 유지 중 선택 |
| 클로징 문구 근거 | `sections.closing.sign` | "15년 임상" 등 수치의 근거 |

### 4차 — 버전
- 모바일 페이지 + PC 페이지 둘 다인지 (PC 템플릿은 `templates/menopause/pc/` 진행 상황 확인)

## 출력
- `specs/<slug>.json` (템플릿 spec 복사 후 바뀐 값만 수정)
- 빠진 값 목록이 있으면 HS에게 한 줄로 알린다. 임의로 지어내지 않는다(특히 수치·후기·특허번호).
