# List 템플릿 — Industrial DS

> 필터·정렬 + 카드 그리드의 콘텐츠 탐색 화면

이 문서는 AI 코딩 도구(Claude Code 등)가 읽는 템플릿 규칙입니다. 사람이 보는 페이지는 같은 이름의 `.html` 입니다.

## 규칙 (반드시 지킬 것)

- 색·간격·반경·글자 크기는 `var(--ds-…)` 토큰으로만 쓴다. hex 색상값과 px 직접값을 새로 만들지 않는다.
- "사용된 토큰" 표에 없는 토큰이 필요하면 임의로 만들지 말고, 같은 역할의 토큰을 찾아 쓰고 사용자에게 알린다.
- "화면 구조" 표의 골격(카드 개수, 구분 방식, CTA 위치, 컬럼 수)은 요청이 따로 없으면 그대로 지킨다. 바꿔야 하면 먼저 사용자에게 묻는다.
- 입력 필드는 항상 라벨 → 입력 → 도움말 순서의 한 묶음으로 만들고, 필수 표시와 오류 상태를 함께 둔다.
- 버튼·입력창의 높이는 `--ds-control-*` 을 쓴다. 클릭 영역을 임의로 줄이지 않는다.
- 버튼·입력창·칩·배지 같은 공통 컴포넌트는 사이트 루트의 `components.md` 에 있는 마크업과 클래스를 그대로 쓰고, 새로 만들지 않는다.
- 라이트/다크 모두에서 보여야 한다. 색은 시맨틱 토큰만 쓰면 자동으로 따라온다.
- 화면에 쓰는 문구는 요청한 화면에 맞게 바꾸되, 구조와 클래스 이름은 유지한다.

## 디자인 의도

탐색 화면은 "고르는 일"이 먼저다. 맨 위에 카테고리 필터 칩을 한 줄로 두고, 아래에 같은 크기의 카드를 격자로 나열한다. 카드끼리는 Stack Group Gap(24px)으로 충분히 띄우고, 카드 안의 이미지·제목·보조 글은 Component Gap-xs(8px)로 붙인다. 카드 전체가 하나의 링크다.

## 화면 구조

토큰을 적용하기 전에 먼저 맞춰야 하는 골격입니다. 시안·요청과 다르면 사용자에게 먼저 확인하세요.

| Element | Value |
| --- | --- |
| 페이지 제목 | top-left — h1 하나, 필터 위. 제목 아래 간격 16px. |
| 필터 | chip-row — 카테고리 칩 한 줄(가로 스크롤 허용), 선택된 칩은 action.primary.bg. 칩 사이 8px. |
| 카드 구성 | thumb + title + meta — 이미지(비율 4:3) → 제목(1줄) → 보조 글(1줄). 카드 전체가 링크. |
| 카드 그리드 | 3-column — repeat(3,1fr), 카드 사이 24px. 760px 이하 2컬럼. |
| 섹션 구분 | none — 구분선 없이 간격으로만 나눈다. 필터와 그리드 사이 24px. |
| 빈 상태 | empty-block — 결과가 없으면 그리드 자리에 안내 문구 1개와 "필터 초기화" 버튼. |

## 사용한 컴포넌트

이 템플릿은 공통 컴포넌트를 조합해 만든다. 클래스와 마크업은 사이트 루트의 `components.md` 에서 해당 컴포넌트 절을 그대로 따른다.

| 컴포넌트 | 쓴 클래스 | 규칙 |
| --- | --- | --- |
| Button | `.ds-btn`, `.ds-btn--md`, `.ds-btn--tertiary` | `components.md` 의 "Button" 절 (`components.html#button`) |
| Field | `.ds-help` | `components.md` 의 "Field" 절 (`components.html#field`) |
| Chip | `.ds-chip`, `.ds-chip--md` | `components.md` 의 "Chip" 절 (`components.html#chip`) |
| Card | `.ds-card` | `components.md` 의 "Card" 절 (`components.html#card`) |

## 사용된 토큰

값은 라이트 / 다크 순서입니다.

| Token | Value | 사용처 |
| --- | --- | --- |
| `--ds-color-action-primary-bg` | #154cc5 / #5784e6 | Semantic/action.primary.bg — 주 버튼 배경 |
| `--ds-color-bg-subtle` | #dbdde1 / #3e4855 | Semantic/bg.subtle — 약한 구분 면 |
| `--ds-color-text-secondary` | #515e70 / #bec3cb | Semantic/text.secondary — 보조 글자 |
| `--ds-font-size-xl` | 23px | Font/Size/xl |
| `--ds-font-weight-bold` | 700 | Font/Weight/bold |
| `--ds-font-weight-medium` | 500 | Font/Weight/medium |
| `--ds-line-heading` | 1.25 | Font/Line height/Heading |
| `--ds-radius-md` | 4px | Radius/md |
| `--ds-space-component-gap-md` | 16px | Layout/Gap/Component Gap-md — 컴포넌트 사이, 좌우 여백 |
| `--ds-space-component-gap-xs` | 8px | Layout/Gap/Component Gap-xs — 아주 가까운 요소 사이 |
| `--ds-space-section-gap` | 40px | Layout/Gap/Section Gap — 페이지 단위 구역 사이 |
| `--ds-space-stack-group-gap` | 24px | Layout/Gap/Stack Group Gap — 그룹(카드·섹션) 사이 |
| `--krds-action-disabled` | #cdd1d5 / #33363d | 비활성 칩 배경 |
| `--krds-action-primary-selected` | #ecf2fe / #020f27 | 선택된 칩 배경 |
| `--krds-action-white` | #ffffff / #000000 | 칩 기본 배경 |
| `--krds-background-gray-subtler` | #f4f5f6 / #131416 | 화면 배경 (연한 회색) |
| `--krds-border-disabled` | #b1b8be / #464c53 | 체크박스 비활성 테두리 |
| `--krds-border-focus` | #256ef4 | 키보드 포커스 링 색. KRDS 파일에 포커스 링 정의가 없어 element/primary(파랑)를 씀 |
| `--krds-border-gray` | #b1b8be / #464c53 | 칩 기본 테두리 |
| `--krds-border-gray-light` | #cdd1d5 / #33363d | 옵션 목록 테두리 |
| `--krds-border-primary` | #256ef4 | 선택된 칩 테두리 |
| `--krds-border-width-regular` | 1px | 테두리 1 |
| `--krds-button-disabled-fill` | #cdd1d5 / #33363d | 채워진 버튼 비활성 배경 |
| `--krds-button-min-width-lg` | 90px | 버튼 최소 폭 Large |
| `--krds-button-min-width-md` | 78px | 버튼 최소 폭 Medium |
| `--krds-button-tertiary-border` | #58616a / #8a949e | Tertiary 버튼 테두리 |
| `--krds-button-tertiary-fill` | #ffffff00 / #00000000 | Tertiary 버튼 배경 (투명) |
| `--krds-button-tertiary-fill-hover` | #f4f5f6 / #131416 | Tertiary 버튼 호버 |
| `--krds-button-tertiary-fill-pressed` | #e6e8ea / #33363d | Tertiary 버튼 눌림 |
| `--krds-chip-check-size` | 20px | 칩 체크 표시 크기 |
| `--krds-element-primary` | #256ef4 | 선택된 체크박스·라디오 |
| `--krds-focus-ring-offset` | 2px | 포커스 링 간격 (KRDS 파일에 정의 없음, 접근성용 임시값) |
| `--krds-font-family` | Pretendard … | 글꼴 (Pretendard GOV) |
| `--krds-font-size-label-lg` | 19px | 라벨 Large |
| `--krds-font-size-label-md` | 17px | 라벨 Medium |
| `--krds-font-size-label-xs` | 13px | 힌트·메시지 |
| `--krds-font-weight-regular` | 400 | 글자 굵기 |
| `--krds-gap-2` | 4px | 간격 4 |
| `--krds-icon-chip-check` | SVG 아이콘 | 아이콘 assets/icons/chip-check.svg |
| `--krds-icon-disabled-on` | #6d7882 | 비활성 채워진 버튼 아이콘 (회색 면 위) |
| `--krds-icon-gray` | #33363d / #f4f5f6 | 아이콘 (셀렉트 화살표, Tertiary·Text 버튼 아이콘) |
| `--krds-icon-size-md` | 20px | 아이콘 크기 Medium (버튼 M, 셀렉트 M) |
| `--krds-line-height-body` | 1.5 | 줄 높이 |
| `--krds-padding-5` | 12px | 안쪽 여백 12 |
| `--krds-padding-6` | 16px | 안쪽 여백 16 |
| `--krds-padding-7` | 20px | 안쪽 여백 20 |
| `--krds-padding-8` | 24px | 안쪽 여백 24 |
| `--krds-radius-medium2` | 6px | 모서리 6 |
| `--krds-radius-medium3` | 8px | 모서리 8 |
| `--krds-radius-medium4` | 8px | 모서리 8 |
| `--krds-size-height-7` | 48px | 높이 48 |
| `--krds-size-height-8` | 56px | 높이 56 |
| `--krds-surface-white` | #ffffff / #000000 | 카드 면 |
| `--krds-text-basic` | #1e2124 / #f4f5f6 | 기본 글자 |
| `--krds-text-disabled-on` | #6d7882 | 비활성 면 위의 글자 |
| `--krds-text-primary` | #0b50d0 / #b1cefb | 보조 버튼 글자 |
| `--krds-text-subtle` | #464c53 / #cdd1d5 | 보조 글자, 힌트 |

## 상태

- 기본
- 선택 — 선택된 칩은 채워진 파란 칩
- 호버 — 카드 테두리가 강조
- 빈 상태 — 결과 없음 안내 (스크립트 예시 포함)

## Figma 제작 지침

```text
Figma MCP 의 use_figma 로 새 프레임을 만든다. 만들기 전에 /figma-use 지침을 먼저 읽는다.
프레임은 데스크톱 1440 폭과 모바일 390 폭 두 개를 만든다. 요청에 없으면 둘 다 만든다.
모든 프레임·그룹은 Auto Layout 으로 만든다. 간격과 안쪽 여백은 아래 값을 그대로 쓴다.
가능하면 색·간격·반경을 Figma 변수로 연결한다. 변수가 없으면 값을 직접 넣되, 레이어 이름에 토큰 이름을 적는다.
글꼴은 Pretendard 를 쓴다. 없으면 Inter 로 대체하고 사용자에게 알린다.
만든 뒤 스크린샷으로 확인하고, "화면 구조" 표와 다른 부분이 있으면 고친다.

프레임 이름: "List / Desktop 1440", "List / Mobile 390". 배경 bg.canvas. 본문 최대 폭 1040, 가운데 정렬, 위 여백 40px.
본문은 세로 Auto Layout, 자식 사이 24px: 제목 → 칩 줄 → 카드 그리드.
칩 줄은 가로 Auto Layout, 간격 8px, 칩 높이 32px, 완전한 둥근 모서리. 선택 칩은 action.primary.bg + action.primary.text, 나머지는 bg.subtle + text.secondary.
카드 그리드는 데스크톱 3열, 모바일 2열. 카드 사이 24px(행과 열 모두). 카드는 폭 fill, 안쪽 여백 16px, 모서리 8px, bg.surface + 테두리 border.default.
카드 안은 세로 Auto Layout, 간격 8px: 이미지(4:3, 모서리 4px, bg.subtle) → 제목(16, Medium, 1줄) → 보조 글(12, text.secondary).
카드는 6개를 둔다. 빈 상태는 별도 프레임 "List / Empty" 로 만든다 (안내 문구 + 보조 버튼, 높이 40px).
```

## 참고 코드

단독 실행되는 HTML 한 파일입니다. HTML 프로토타입을 만들 때는 이 구조·클래스·토큰을 그대로 가져다 쓰고, 요청한 화면에 맞게 내용만 바꿉니다.

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>List — Industrial DS</title>
<style>
/* 1. 토큰 — ds.json 에서 가져온 값 */
:root{
  --ds-font-size-xl:23px;
  --ds-font-weight-bold:700;
  --ds-font-weight-medium:500;
  --ds-line-heading:1.25;
  --ds-radius-md:4px;
  --ds-space-component-gap-md:16px;
  --ds-space-component-gap-xs:8px;
  --ds-space-section-gap:40px;
  --ds-space-stack-group-gap:24px;
  --krds-border-width-regular:1px;
  --krds-button-min-width-lg:90px;
  --krds-button-min-width-md:78px;
  --krds-chip-check-size:20px;
  --krds-focus-ring-offset:2px;
  --krds-font-family:'Pretendard GOV', Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', system-ui, sans-serif;
  --krds-font-size-label-lg:19px;
  --krds-font-size-label-md:17px;
  --krds-font-size-label-xs:13px;
  --krds-font-weight-regular:400;
  --krds-gap-2:4px;
  --krds-icon-chip-check:url("data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAiIGhlaWdodD0iMjAiIHZpZXdCb3g9IjAgMCAyMCAyMCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgaWQ9ImVsZW1lbnQiPgo8cGF0aCBpZD0iVmVjdG9yIDEiIGQ9Ik0zLjMzNTk0IDkuOTk5NjdMOS4zODg1NyAxNS44MzNMMTcuNTAyNiAzLjMzMzAxIiBzdHJva2Utd2lkdGg9IjIuNCIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIiBzdHJva2U9IiMyNTZFRjQiLz4KPC9nPgo8L3N2Zz4K");
  --krds-icon-size-md:20px;
  --krds-line-height-body:1.5;
  --krds-padding-5:12px;
  --krds-padding-6:16px;
  --krds-padding-7:20px;
  --krds-padding-8:24px;
  --krds-radius-medium2:6px;
  --krds-radius-medium3:8px;
  --krds-radius-medium4:8px;
  --krds-size-height-7:48px;
  --krds-size-height-8:56px;
  --ds-color-action-primary-bg:#154cc5;
  --ds-color-bg-subtle:#dbdde1;
  --ds-color-text-secondary:#515e70;
  --krds-action-disabled:#cdd1d5;
  --krds-action-primary-selected:#ecf2fe;
  --krds-action-white:#ffffff;
  --krds-background-gray-subtler:#f4f5f6;
  --krds-border-disabled:#b1b8be;
  --krds-border-focus:#256ef4;
  --krds-border-gray:#b1b8be;
  --krds-border-gray-light:#cdd1d5;
  --krds-border-primary:#256ef4;
  --krds-button-disabled-fill:#cdd1d5;
  --krds-button-tertiary-border:#58616a;
  --krds-button-tertiary-fill:#ffffff00;
  --krds-button-tertiary-fill-hover:#f4f5f6;
  --krds-button-tertiary-fill-pressed:#e6e8ea;
  --krds-element-primary:#256ef4;
  --krds-icon-disabled-on:#6d7882;
  --krds-icon-gray:#33363d;
  --krds-surface-white:#ffffff;
  --krds-text-basic:#1e2124;
  --krds-text-disabled-on:#6d7882;
  --krds-text-primary:#0b50d0;
  --krds-text-subtle:#464c53;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --ds-color-action-primary-bg:#5784e6;
    --ds-color-bg-subtle:#3e4855;
    --ds-color-text-secondary:#bec3cb;
    --krds-action-disabled:#33363d;
    --krds-action-primary-selected:#020f27;
    --krds-action-white:#000000;
    --krds-background-gray-subtler:#131416;
    --krds-border-disabled:#464c53;
    --krds-border-focus:#256ef4;
    --krds-border-gray:#464c53;
    --krds-border-gray-light:#33363d;
    --krds-border-primary:#256ef4;
    --krds-button-disabled-fill:#33363d;
    --krds-button-tertiary-border:#8a949e;
    --krds-button-tertiary-fill:#00000000;
    --krds-button-tertiary-fill-hover:#131416;
    --krds-button-tertiary-fill-pressed:#33363d;
    --krds-element-primary:#256ef4;
    --krds-icon-disabled-on:#6d7882;
    --krds-icon-gray:#f4f5f6;
    --krds-surface-white:#000000;
    --krds-text-basic:#f4f5f6;
    --krds-text-disabled-on:#6d7882;
    --krds-text-primary:#b1cefb;
    --krds-text-subtle:#cdd1d5;
    color-scheme:dark;
  }
}
[data-theme="dark"]{
  --ds-color-action-primary-bg:#5784e6;
  --ds-color-bg-subtle:#3e4855;
  --ds-color-text-secondary:#bec3cb;
  --krds-action-disabled:#33363d;
  --krds-action-primary-selected:#020f27;
  --krds-action-white:#000000;
  --krds-background-gray-subtler:#131416;
  --krds-border-disabled:#464c53;
  --krds-border-focus:#256ef4;
  --krds-border-gray:#464c53;
  --krds-border-gray-light:#33363d;
  --krds-border-primary:#256ef4;
  --krds-button-disabled-fill:#33363d;
  --krds-button-tertiary-border:#8a949e;
  --krds-button-tertiary-fill:#00000000;
  --krds-button-tertiary-fill-hover:#131416;
  --krds-button-tertiary-fill-pressed:#33363d;
  --krds-element-primary:#256ef4;
  --krds-icon-disabled-on:#6d7882;
  --krds-icon-gray:#f4f5f6;
  --krds-surface-white:#000000;
  --krds-text-basic:#f4f5f6;
  --krds-text-disabled-on:#6d7882;
  --krds-text-primary:#b1cefb;
  --krds-text-subtle:#cdd1d5;
  color-scheme:dark;
}

/* 2. 공통 컴포넌트 */
*,*::before,*::after{box-sizing:border-box}
.ds-root{font-family:var(--krds-font-family);font-size:var(--krds-font-size-label-md);line-height:var(--krds-line-height-body);color:var(--krds-text-basic);background:var(--krds-background-gray-subtler);-webkit-font-smoothing:antialiased}
.ds-root h1,.ds-root h2,.ds-root h3,.ds-root p{margin:0}
.ds-card{background:var(--krds-surface-white);border:var(--krds-border-width-regular) solid var(--krds-border-gray-light);border-radius:var(--krds-radius-medium4);padding:var(--krds-padding-8)}
.ds-btn{display:inline-flex;align-items:center;justify-content:center;gap:var(--krds-gap-2);height:var(--krds-size-height-8);min-width:var(--krds-button-min-width-lg);padding:0 var(--krds-padding-7);border:var(--krds-border-width-regular) solid transparent;border-radius:var(--krds-radius-medium3);font-family:var(--krds-font-family);font-size:var(--krds-font-size-label-lg);font-weight:var(--krds-font-weight-regular);line-height:var(--krds-line-height-body);cursor:pointer;text-decoration:none;white-space:nowrap}
.ds-btn--md{height:var(--krds-size-height-7);min-width:var(--krds-button-min-width-md);padding:0 var(--krds-padding-6);border-radius:var(--krds-radius-medium2);font-size:var(--krds-font-size-label-md)}
.ds-btn--tertiary{background:var(--krds-button-tertiary-fill);border-color:var(--krds-button-tertiary-border);color:var(--krds-text-basic)}
.ds-btn--tertiary:hover{background:var(--krds-button-tertiary-fill-hover)}
.ds-btn--tertiary:active{background:var(--krds-button-tertiary-fill-pressed)}
.ds-btn:disabled{background:var(--krds-button-disabled-fill);border-color:transparent;color:var(--krds-text-disabled-on);cursor:not-allowed}
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible{outline:2px solid var(--krds-border-focus);outline-offset:var(--krds-focus-ring-offset)}
.ds-btn--md .ds-btn__icon{width:var(--krds-icon-size-md);height:var(--krds-icon-size-md)}
.ds-btn--tertiary{--icon-color:var(--krds-icon-gray)}
.ds-btn:disabled{--icon-color:var(--krds-icon-disabled-on)}
.ds-help{font-size:var(--krds-font-size-label-xs);line-height:var(--krds-line-height-body);color:var(--krds-text-subtle)}
.ds-chip{display:inline-flex;align-items:center;justify-content:center;gap:var(--krds-gap-2);height:var(--krds-size-height-8);padding:0 var(--krds-padding-6);border:var(--krds-border-width-regular) solid var(--krds-border-gray);border-radius:var(--krds-radius-medium3);background:var(--krds-action-white);color:var(--krds-text-basic);font-family:var(--krds-font-family);font-size:var(--krds-font-size-label-lg);font-weight:var(--krds-font-weight-regular);line-height:var(--krds-line-height-body);cursor:pointer;white-space:nowrap;overflow:clip}
.ds-chip--md{height:var(--krds-size-height-7);padding:0 var(--krds-padding-5);border-radius:var(--krds-radius-medium2);font-size:var(--krds-font-size-label-md)}
.ds-chip[aria-pressed="true"]{background:var(--krds-action-primary-selected);border-color:var(--krds-border-primary);color:var(--krds-text-primary)}
.ds-chip:disabled{background:var(--krds-action-disabled);border-color:var(--krds-border-disabled);color:var(--krds-text-disabled-on);cursor:not-allowed}
.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before{content:"";flex:none;width:var(--krds-chip-check-size);height:var(--krds-chip-check-size);background-color:var(--krds-element-primary);-webkit-mask:var(--krds-icon-chip-check) center/100% 100% no-repeat;mask:var(--krds-icon-chip-check) center/100% 100% no-repeat}
.ds-chip:focus-visible{outline:2px solid var(--krds-border-focus);outline-offset:var(--krds-focus-ring-offset)}

/* 3. List 템플릿 */
.l-page{max-width:1040px;margin:0 auto;padding:var(--ds-space-section-gap) var(--ds-space-component-gap-md);display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
.l-title{font-size:var(--ds-font-size-xl);line-height:var(--ds-line-heading);font-weight:var(--ds-font-weight-bold)}
.l-chips{display:flex;gap:var(--ds-space-component-gap-xs);overflow-x:auto;padding-bottom:var(--ds-space-component-gap-xs)}
.l-chips .ds-chip{flex:none}
.l-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--ds-space-stack-group-gap)}
.l-item{display:flex;flex-direction:column;gap:var(--ds-space-component-gap-xs);padding:var(--ds-space-component-gap-md);color:inherit;text-decoration:none}
.l-item:hover{border-color:var(--ds-color-action-primary-bg)}
.l-item:focus-visible{outline:2px solid var(--ds-color-action-primary-bg);outline-offset:2px}
.l-thumb{aspect-ratio:4/3;border-radius:var(--ds-radius-md);background:var(--ds-color-bg-subtle)}
.l-name{font-weight:var(--ds-font-weight-medium);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l-empty{display:flex;flex-direction:column;align-items:center;gap:var(--ds-space-component-gap-md);padding:var(--ds-space-section-gap) 0;color:var(--ds-color-text-secondary)}
@media (max-width:760px){.l-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
</head>
<body class="ds-root">
<main class="l-page">
  <h1 class="l-title">콘텐츠 탐색</h1>
  <div class="l-chips" role="group" aria-label="카테고리 필터">
    <button class="ds-chip ds-chip--md" type="button" data-cat="all" aria-pressed="true">전체</button>
    <button class="ds-chip ds-chip--md" type="button" data-cat="a" aria-pressed="false">디자인</button>
    <button class="ds-chip ds-chip--md" type="button" data-cat="b" aria-pressed="false">개발</button>
    <button class="ds-chip ds-chip--md" type="button" data-cat="c" aria-pressed="false">기획</button>
    <button class="ds-chip ds-chip--md" type="button" data-cat="d" aria-pressed="false">마케팅</button>
  </div>
  <div class="l-grid" id="l-grid">
    <a class="l-item ds-card" href="#" data-cat="a"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 1</p><p class="ds-help">디자인 · 3분</p></a>
    <a class="l-item ds-card" href="#" data-cat="b"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 2</p><p class="ds-help">개발 · 5분</p></a>
    <a class="l-item ds-card" href="#" data-cat="c"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 3</p><p class="ds-help">기획 · 4분</p></a>
    <a class="l-item ds-card" href="#" data-cat="a"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 4</p><p class="ds-help">디자인 · 2분</p></a>
    <a class="l-item ds-card" href="#" data-cat="d"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 5</p><p class="ds-help">마케팅 · 6분</p></a>
    <a class="l-item ds-card" href="#" data-cat="b"><div class="l-thumb" aria-hidden="true"></div><p class="l-name">콘텐츠 제목 6</p><p class="ds-help">개발 · 7분</p></a>
  </div>
  <div class="l-empty" id="l-empty" hidden><p>조건에 맞는 콘텐츠가 없어요.</p><button class="ds-btn ds-btn--tertiary ds-btn--md" id="l-reset" type="button">필터 초기화</button></div>
</main>
<script>
(function(){
  var chips=[].slice.call(document.querySelectorAll('.l-chips .ds-chip')),items=[].slice.call(document.querySelectorAll('.l-item')),empty=document.getElementById('l-empty');
  function apply(cat){chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.dataset.cat===cat));});
    var n=0;items.forEach(function(i){var show=cat==='all'||i.dataset.cat===cat;i.hidden=!show;if(show)n++;});empty.hidden=n>0;}
  chips.forEach(function(c){c.addEventListener('click',function(){apply(c.dataset.cat);});});
  document.getElementById('l-reset').addEventListener('click',function(){apply('all');});
  items.forEach(function(i){i.addEventListener('click',function(e){e.preventDefault();});});
})();
</script>
</body>
</html>
```

## 끝나기 전 자체 검수

- [ ] 코드에 hex 색상값(`#`로 시작하는 값)이 없다.
- [ ] 코드의 모든 `var(--ds-…)` 가 "사용된 토큰" 표나 tokens.css 에 있다.
- [ ] "화면 구조" 표의 항목을 하나씩 대조했고, 다른 부분은 사용자에게 알렸다.
- [ ] 모든 입력창에 라벨이 있고, 필수 항목에 표시가 있다.
- [ ] 키보드 포커스가 보이고, 버튼·입력창 높이가 토큰 값이다.
- [ ] 다크 테마(`data-theme="dark"`)에서도 글자가 읽힌다.

## 프롬프트 예시

- HTML: `<이 문서의 URL> 이 템플릿을 사용해서 이벤트 결제 페이지를 단일 HTML 프로토타입으로 만들어줘.`
- Figma: `<이 문서의 URL> 이 템플릿으로 이벤트 결제 페이지를 Figma 프레임으로 만들어줘.`
