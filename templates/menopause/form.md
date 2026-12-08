# 신청 폼 (웹플로우 기본 요소)

폼은 임베드가 아니라 웹플로우 기본 폼이다. 템플릿은 **폼을 새로 만들지 않고** 기준 페이지를 복제해 그대로 쓴다.
구조와 요소 ID 는 `references/webflow-base.md`.

## 페이지마다 바꾸는 값 (spec.native)
| 값 | 위치 | 방법 |
|---|---|---|
| 상단바 "최근 7일 동안 / 263명 / 이 신청했어요!" | #jt-topbar 안 텍스트 블록 3개 | set_text |
| 관심 항목 라벨 | .jj-head > .jj-label | set_text |
| 관심 항목 선택지 3개 | select#jjang-interest > option | set_text 시도 → 안 되면 HS가 디자이너에서 수정 |
| 미니 버튼 문구 | #jjang-expand | set_text |
| 폼 이름 | FormWrapper 설정 form.name | get_settings 로 키 확인 후 set_settings |
| 완료 후 이동 주소 | 리다이렉트 임베드 TARGET + 폼 redirect 설정 | 임베드는 render 결과로 교체, 폼 redirect 설정도 같은 값으로 |

## 바꾸지 않는 것
- 필드 name (DB 컬럼 연결)
- 숨김 필드(IP, UA, UTM)와 스크립트들 — 라이브에서 검증된 원본 (`form-scripts/`)
- 개인정보 모달 문구 — 컨테이너스 공통 약관

## 스크립트 원본 (form-scripts/)
| 파일 | 역할 |
|---|---|
| form-submit.html | 연락처 세 칸 → 한 값으로 합치기, 필수 동의 체크, 제출 처리 |
| terms-modal.html | [약관보기] → 개인정보 모달 열기/닫기 |
| dock-collapse.html | 하단 신청 도크 접기·펼치기 |
| redirect.html | 제출 성공 시 땡큐 페이지로 이동 (**TARGET 만 템플릿 변수**) |
| viewport-fit.html | 모바일 키보드가 올라올 때 도크 위치 보정 |
| utm-capture.html | URL 의 utm·fbclid·gclid 를 세션에 저장 후 숨김 필드에 채움 |
| terms-modal-legacy.html | 서울21세기 페이지용 구버전 모달 스크립트 (복제 시 함께 따라옴, 영향 없음) |
