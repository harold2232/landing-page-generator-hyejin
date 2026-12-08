# 웹플로우 기준 페이지 (갱년기)

2026-12-08 에 라이브 페이지를 읽어서 정리한 값. 복제 후에는 요소 ID 가 바뀔 수 있으니 05-webflow.md 의 "요소 찾기" 방식으로 다시 찾는다.

| 항목 | 값 |
|---|---|
| 사이트 | 컨테이너스 주식회사 (shortName `evtnow`) — site_id `66bbfc1286561912b640b3e3` |
| 기준 신청 페이지 | `갱년기패키지 신청` /menopause-apply — page_id `6b176e291af53e64dcfb5a2e` |
| 기준 땡큐 페이지 | `갱년기패키지 땡큐` /menopause-complete — page_id `6b176e2959d30201fc2644fb` |
| 원형 페이지 | 짱한의원-특허 약재 /event-apply-2 (갱년기 페이지의 원본) |

## 페이지 구조 (기준 신청 페이지)
```
page wrapper
├─ #jt-topbar                       기본 요소: "최근 7일 동안 | 263명 | 이 신청했어요!"
├─ section_links7 > … > links7_item-image-wrapper
│   └─ HtmlEmbed  ← 본문 (mobile/body.html)
├─ FormWrapper #jjang-dock (.jj-dock)  폼 이름 "갱년기패키지", redirect /menopause-complete
│   ├─ FormForm .jj-card
│   │   ├─ 접기 핸들, 이름, 연락처(010 선택 + 4 + 4 / 한 칸 입력), 관심 항목 select
│   │   ├─ 숨김: IP, User-Agent, 연락처 합본, utm_source/medium/campaign/term/content
│   │   ├─ 동의: 전체동의, [필수] 개인정보, [선택] 광고성 정보, [약관보기]
│   │   ├─ 제출 버튼 #jjang-submit
│   │   ├─ HtmlEmbed  form-submit (JJANG_FORM)
│   │   └─ HtmlEmbed  terms-modal (JJANG_TERMS)
│   ├─ 성공/실패 메시지
│   ├─ 미니 바 #jjang-mini "신청하고 혜택 받기 >>"
│   ├─ HtmlEmbed  dock-collapse (JJANG_DOCK)
│   ├─ HtmlEmbed  redirect (JJANG_REDIRECT)  ← 페이지마다 TARGET 변경
│   ├─ HtmlEmbed  viewport-fit (JJANG_VIEWPORT_FIT)
│   └─ HtmlEmbed  utm-capture (JJANG_UTM)
├─ #privacy-modal  개인정보 처리방침·이용약관 (컨테이너스 공통 문구)
├─ HtmlEmbed  terms-modal-legacy (seoul21-terms 용 — 갱년기 페이지에선 실질적으로 안 쓰임)
├─ HtmlEmbed  ← 공통 스타일 (mobile/style.html)
└─ HtmlEmbed  ← 히어로 스타일 (mobile/hero.html)
```

## 기준 페이지 요소 ID (참고용)
| 요소 | element id |
|---|---|
| 본문 임베드 | `f8a80021-b06c-7f94-d676-db00ddea3737` |
| 공통 스타일 임베드 | `93a2dbdc-ff4b-5a53-2ff6-be2090689a58` |
| 히어로 스타일 임베드 | `ea1d4f6d-d4db-9f28-27a9-d9e2f05496cd` |
| 리다이렉트 임베드 | `c9e55107-dc78-8dc3-abd4-5c4651be441a` |
| 상단바 텍스트 블록 (앞/숫자/뒤) | `3478d06b-61d1-6425-43d0-adf8c9c791ca` / `a344b5d8-2a6b-49cc-35d6-2719cdb217ea` / `0e546370-e98b-4dcd-416d-f8e7a215d36d` |
| 관심 항목 라벨 블록 | `531d531e-625a-6738-b56f-2184df1287e2` |
| 관심 항목 select | `3d7b1602-f965-5902-d4b3-8d815985d659` (name `관심이벤트`) |
| 미니 버튼 | `88a68bd6-e4a0-4421-c3cd-ad21c4e6a319` |
| FormWrapper | `45655a9a-aa95-e14e-aa18-e111b9fa44fa` |

## 폼 필드 이름 (DB 컬럼과 연결되므로 바꾸지 않는다)
`이름`, `연락처`, `관심이벤트`, `IP`, `User-Agent`, `개인정보수집동의`, `광고성정보수신동의`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`
