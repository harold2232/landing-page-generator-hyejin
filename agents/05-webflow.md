# 05 · 웹플로우 구성 (스테이지까지, 퍼블리시 없음)

## 방식: 기준 페이지 복제 → 내용 교체
신청 폼은 웹플로우 **기본 폼 요소**라야 폼 제출이 웹플로우에 쌓이고 기존 자동화(Zapier 등)로 넘어간다.
API로 폼을 새로 그리면 이 연결이 보장되지 않으므로, **폼·스크립트가 다 세팅된 기준 페이지를 복제**하고
임베드 코드와 몇 개의 텍스트만 바꾼다. (빈 페이지에서 섹션을 짜는 것과 결과물은 같고, 폼이 안전하다.)

기준 페이지 정보: `references/webflow-base.md`

## 순서
1. `webflow_guide_tool` 을 먼저 호출 (일반 규칙 → pages, elements, assets_fonts 카테고리).
2. **렌더**: `python3 scripts/render.py specs/<slug>.json` → `dist/<slug>/`
   - report.json 의 warnings 가 비어 있어야 진행. 임베드가 5만 자를 넘으면 이미지를 에셋 URL 로 바꾼다.
3. **미리보기 검수**: `dist/<slug>/preview.html` 을 아티팩트로 띄우거나 스크린샷으로 HS에게 보여주고 확인받는다.
4. **페이지 복제** (`data_pages_tool > create_page`)
   - 신청 페이지: `duplicateOf` = 기준 신청 페이지, `title`/`slug`/`seo` = spec.page
   - 땡큐 페이지: `duplicateOf` = 기준 땡큐 페이지, `slug` = spec.page.complete_slug
   - 이미 같은 slug 가 있으면 멈추고 HS에게 묻는다(덮어쓰지 않음).
5. **요소 찾기**: 복제된 페이지에서 ID 를 하드코딩하지 말고 다시 찾는다.
   - `data_element_tool > get_all_elements` 로 트리를 받고, HtmlEmbed 마다 `get_settings`(key: code) 로 코드 첫 줄을 보고 구분:
     | 임베드 | 코드 안 표식 |
     |---|---|
     | 본문 | `<div class='jt-body'>` |
     | 공통 스타일 | `jtPulse` 또는 `#jt-topbar{` |
     | 히어로 스타일 | `갱년기패키지 히어로` 또는 `.jt-hero::before` |
     | 리다이렉트 | `JJANG_REDIRECT` |
6. **임베드 교체** (`data_element_settings_tool > set_settings`, key `code`):
   본문 ← `mobile/body.html`, 공통 스타일 ← `mobile/style.html`, 히어로 ← `mobile/hero.html`, 리다이렉트 ← `form-scripts/redirect.html`
7. **기본 요소 텍스트** (`data_element_tool > set_text`): spec.native 의 상단바 3칸, 관심 항목 라벨, 미니 버튼 문구.
   - 관심 항목 `<option>` 은 DOM 요소라 set_text 가 안 될 수 있다 → 안 되면 HS에게 직접 수정할 위치를 알려준다.
   - 폼 이름(`form.name`)은 `get_settings` 로 키를 확인한 뒤 변경. 안 되면 HS에게 안내.
8. **확인**: 바꾼 임베드들을 라벨(body/hero/style/redirect)을 붙여 `get_settings`(key: code) 한 번에 읽는다 → 결과가 커서 파일로 저장되면
   `python3 scripts/verify_embeds.py <저장된 파일> dist/<slug>` 로 글자 단위 일치 확인.
   (`element_snapshot_tool` 은 HS가 디자이너에서 그 페이지를 열어 둔 상태에서만 동작한다.)
9. **퍼블리시하지 않는다.** "디자이너에서 확인 후 퍼블리시해 주세요"로 마무리.

## 알아둘 것 (2026-12-08 테스트에서 확인)
- 페이지를 복제해도 **요소 ID 는 그대로**이고 페이지 ID 만 바뀐다 → `references/webflow-base.md` 의 ID 를 component 만 새 페이지 ID 로 바꿔 쓰면 된다.
- 이 작업공간에서는 웹플로우 에셋 서버(S3)로 직접 업로드가 막혀 있다. 새 이미지는 공개 URL 을 `asset_tool > upload_image_by_url` 로 올리거나, HS가 에셋에 올린 뒤 URL 을 받는다.
- 히어로 임베드는 기존 사진이 base64 로 들어 있어 1만 자가 넘는다. 고해상도 히어로로 바꿀 때 에셋 URL 로 바꾸면 임베드가 가벼워진다.
- 공통 스타일 임베드는 바꿀 일이 없으면 그대로 둔다(라이브 원본에는 안 쓰는 옛 히어로 URL 이 한 줄 남아 있지만 영향 없음).

## 기존 페이지 수정일 때
4번(복제)을 건너뛰고 해당 페이지에서 5~8번만. 바꾸기 전 현재 임베드 코드를 `dist/<slug>/backup/` 에 저장해 둔다.
