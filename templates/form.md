# Form 템플릿 — Industrial DS

> 단일 컬럼 가입·신청 폼. 필드·약관·CTA의 수직 흐름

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

한 줄로 읽히는 한 컬럼 폼. 각 필드는 "라벨 → 입력 → 도움말"의 짧은 텍스트 묶음이고, 묶음 안은 Text Gap(6px)으로 붙인다. 필드끼리는 Component Gap-sm(12px)으로 좁게, 약관과 CTA 같은 그룹은 Stack Group Gap(24px)으로 떨어뜨린다. 시선이 위에서 아래로만 흐르도록 CTA는 폼의 맨 아래에 하나만 둔다.

## 화면 구조

토큰을 적용하기 전에 먼저 맞춰야 하는 골격입니다. 시안·요청과 다르면 사용자에게 먼저 확인하세요.

| Element | Value |
| --- | --- |
| 카드 개수 | single-card — 폼 전체를 카드 1개에 담는다. 카드 폭 최대 480px, 가운데 정렬. |
| 페이지 제목 | card-header — 카드 맨 위에 h1 하나. 카드 밖에 따로 제목을 두지 않는다. |
| 필드 묶음 | label → input → help 순서. 묶음 안 간격 6px(Text Gap), 필드 사이 16px(Component Gap-md). |
| 섹션 구분 | 그룹(필드 영역 / 약관 영역 / CTA) 사이는 Stack Group Gap 24px. 약관 영역 위에는 가로 구분선 1개. |
| 1차 CTA | bottom-block — 카드 맨 아래 폭 100% 버튼 1개(높이 48px). 보조 버튼은 두지 않는다. |
| 컬럼 수 | 1-column — 모바일에서도 같은 구조. 카드 좌우 여백만 줄어든다. |

## 사용한 컴포넌트

이 템플릿은 공통 컴포넌트를 조합해 만든다. 클래스와 마크업은 사이트 루트의 `components.md` 에서 해당 컴포넌트 절을 그대로 따른다.

| 컴포넌트 | 쓴 클래스 | 규칙 |
| --- | --- | --- |
| Button | `.ds-btn`, `.ds-btn--block`, `.ds-btn--lg`, `.ds-btn--primary` | `components.md` 의 "Button" 절 (`components.html#button`) |
| Field | `.ds-field`, `.ds-help`, `.ds-label` | `components.md` 의 "Field" 절 (`components.html#field`) |
| Select · Input | `.ds-input`, `.ds-select` | `components.md` 의 "Select · Input" 절 (`components.html#input`) |
| Checkbox · Radio | `.ds-choice`, `.ds-choice-group`, `.ds-choice__box`, `.ds-choice__label`, `.ds-choice__text` | `components.md` 의 "Checkbox · Radio" 절 (`components.html#choice`) |
| Card | `.ds-card` | `components.md` 의 "Card" 절 (`components.html#card`) |
| Divider | `.ds-divider` | `components.md` 의 "Divider" 절 (`components.html#divider`) |

## 사용된 토큰

값은 라이트 / 다크 순서입니다.

| Token | Value | 사용처 |
| --- | --- | --- |
| `--ds-color-action-primary-bg` | #154cc5 / #5784e6 | Semantic/action.primary.bg — 주 버튼 배경 |
| `--ds-color-bg-canvas` | #f7f7f8 / #181b20 | Semantic/bg.canvas — 화면 배경 |
| `--ds-color-bg-surface` | #ffffff / #2b323a | Semantic/bg.surface — 카드·패널 |
| `--ds-color-border-default` | #bec3cb / #3e4855 | Semantic/border.default — 기본 구분선 |
| `--ds-color-text-primary` | #181b20 / #f7f7f8 | Semantic/text.primary — 본문 |
| `--ds-font-sans` | Pretendard … | Font/Family/Sans |
| `--ds-font-size-base` | 16px | Font/Size/base |
| `--ds-font-size-xl` | 23px | Font/Size/xl |
| `--ds-font-weight-bold` | 700 | Font/Weight/bold |
| `--ds-line-body` | 1.5 | Font/Line height/Body |
| `--ds-line-heading` | 1.25 | Font/Line height/Heading |
| `--ds-radius-lg` | 8px | Radius/lg |
| `--ds-space-card-padding` | 24px | Layout/Card Padding — 카드 안쪽 여백 |
| `--ds-space-component-gap-md` | 16px | Layout/Gap/Component Gap-md — 컴포넌트 사이, 좌우 여백 |
| `--ds-space-section-gap` | 40px | Layout/Gap/Section Gap — 페이지 단위 구역 사이 |
| `--ds-space-stack-group-gap` | 24px | Layout/Gap/Stack Group Gap — 그룹(카드·섹션) 사이 |
| `--krds-border-disabled` | #b1b8be / #464c53 | 체크박스 비활성 테두리 |
| `--krds-border-gray-dark` | #58616a / #8a949e | 체크박스 기본 테두리 |
| `--krds-border-width-medium` | 2px | 테두리 2 (포커스·오류) |
| `--krds-border-width-regular` | 1px | 테두리 1 |
| `--krds-button-disabled-fill` | #cdd1d5 / #33363d | 채워진 버튼 비활성 배경 |
| `--krds-button-min-width-lg` | 90px | 버튼 최소 폭 Large |
| `--krds-button-primary-fill` | #256ef4 | Primary 버튼 배경 |
| `--krds-button-primary-fill-hover` | #0b50d0 | Primary 버튼 호버 |
| `--krds-button-primary-fill-pressed` | #083891 | Primary 버튼 눌림 |
| `--krds-check-size-lg` | 16px | 체크 표시 크기 Large |
| `--krds-check-size-md` | 12px | 체크 표시 크기 Medium |
| `--krds-choice-item-offset` | 3px | 체크박스·라디오 위아래 여백 |
| `--krds-dash-height-lg` | 2px | 중간 상태 막대 높이 Large |
| `--krds-dash-height-md` | 1.6px | 중간 상태 막대 높이 Medium |
| `--krds-dash-width-lg` | 14px | 중간 상태 막대 폭 Large |
| `--krds-dash-width-md` | 11.6px | 중간 상태 막대 폭 Medium |
| `--krds-element-disabled-dark` | #8a949e / #58616a | 비활성 표시(점·체크·테두리) |
| `--krds-element-disabled-light` | #cdd1d5 / #33363d | 비활성 배경 |
| `--krds-element-gray-dark` | #58616a / #8a949e | 라디오 기본 테두리 |
| `--krds-element-inverse` | #ffffff / #131416 | 체크박스·라디오 기본 배경 |
| `--krds-element-primary` | #256ef4 | 선택된 체크박스·라디오 |
| `--krds-focus-ring-offset` | 2px | 포커스 링 간격 (KRDS 파일에 정의 없음, 접근성용 임시값) |
| `--krds-font-family` | Pretendard … | 글꼴 (Pretendard GOV) |
| `--krds-font-size-label-lg` | 19px | 라벨 Large |
| `--krds-font-size-label-md` | 17px | 라벨 Medium |
| `--krds-font-size-label-sm` | 15px | 라벨 Small |
| `--krds-font-size-label-xs` | 13px | 힌트·메시지 |
| `--krds-font-weight-regular` | 400 | 글자 굵기 |
| `--krds-gap-2` | 4px | 간격 4 |
| `--krds-gap-3` | 8px | 간격 8 (필드 안 라벨·박스·메시지) |
| `--krds-gap-7` | 24px | 간격 24 (Large 목록) |
| `--krds-icon-arrow-down` | SVG 아이콘 | 아이콘 assets/icons/arrow-down.svg |
| `--krds-icon-check-lg` | SVG 아이콘 | 아이콘 assets/icons/check-lg.svg |
| `--krds-icon-check-md` | SVG 아이콘 | 아이콘 assets/icons/check-md.svg |
| `--krds-icon-disabled-on` | #6d7882 | 비활성 채워진 버튼 아이콘 (회색 면 위) |
| `--krds-icon-gray` | #33363d / #f4f5f6 | 아이콘 (셀렉트 화살표, Tertiary·Text 버튼 아이콘) |
| `--krds-icon-size-lg` | 24px | 아이콘 크기 Large (버튼 XL·L, 셀렉트 L) |
| `--krds-input-border` | #58616a / #8a949e | 입력·셀렉트 박스 테두리 |
| `--krds-input-border-active` | #256ef4 | 포커스 테두리 |
| `--krds-input-border-disabled` | #b1b8be / #464c53 | 비활성 테두리 |
| `--krds-input-border-error` | #de3412 | 오류 테두리 |
| `--krds-input-surface` | #ffffff / #1e2124 | 입력·셀렉트 박스 배경 |
| `--krds-input-surface-disabled` | #cdd1d5 / #131416 | 비활성 배경 |
| `--krds-line-height-body` | 1.5 | 줄 높이 |
| `--krds-padding-1` | 2px | 안쪽 여백 2 |
| `--krds-padding-5` | 12px | 안쪽 여백 12 |
| `--krds-padding-6` | 16px | 안쪽 여백 16 |
| `--krds-padding-7` | 20px | 안쪽 여백 20 |
| `--krds-radio-dot-lg` | 12px | 라디오 선택 점 Large |
| `--krds-radio-dot-md` | 10px | 라디오 선택 점 Medium |
| `--krds-radio-ring-lg` | 1.6px | 선택된 라디오 테두리 Large |
| `--krds-radio-ring-md` | 1.4px | 선택된 라디오 테두리 Medium |
| `--krds-radius-max` | 1000px | 완전한 원 |
| `--krds-radius-medium3` | 8px | 모서리 8 |
| `--krds-radius-small1` | 4px | 모서리 4 |
| `--krds-radius-small2` | 4px | 모서리 4 |
| `--krds-size-height-3` | 20px | 높이 20 |
| `--krds-size-height-4` | 24px | 높이 24 |
| `--krds-size-height-8` | 56px | 높이 56 |
| `--krds-surface-white-subtler` | #ffffff / #1e2124 | 옵션 목록 배경 |
| `--krds-text-basic` | #1e2124 / #f4f5f6 | 기본 글자 |
| `--krds-text-bolder` | #131416 / #e6e8ea | 라디오·체크박스 라벨 |
| `--krds-text-danger` | #bd2c0f / #f7afa1 | 오류 메시지 글자 |
| `--krds-text-disabled` | #8a949e / #58616a | 비활성 글자, 플레이스홀더 |
| `--krds-text-disabled-on` | #6d7882 | 비활성 면 위의 글자 |
| `--krds-text-inverse-static` | #ffffff | 채워진 버튼 위 글자, 체크 표시. KRDS 에서는 모드와 무관한 흰색. 다크에서는 밝아진 면 위의 대비를 위해 어두운 글자로 파생 |
| `--krds-text-subtle` | #464c53 / #cdd1d5 | 보조 글자, 힌트 |

## 상태

- 기본 — 비어 있는 입력
- 포커스 — 입력창 테두리 강조
- 오류 — 필수값이 비었을 때 입력창과 도움말이 위험색
- 비활성 — 약관에 동의하기 전에는 CTA 사용 불가 (스크립트 예시 포함)

## Figma 제작 지침

```text
Figma MCP 의 use_figma 로 새 프레임을 만든다. 만들기 전에 /figma-use 지침을 먼저 읽는다.
프레임은 데스크톱 1440 폭과 모바일 390 폭 두 개를 만든다. 요청에 없으면 둘 다 만든다.
모든 프레임·그룹은 Auto Layout 으로 만든다. 간격과 안쪽 여백은 아래 값을 그대로 쓴다.
가능하면 색·간격·반경을 Figma 변수로 연결한다. 변수가 없으면 값을 직접 넣되, 레이어 이름에 토큰 이름을 적는다.
글꼴은 Pretendard 를 쓴다. 없으면 Inter 로 대체하고 사용자에게 알린다.
만든 뒤 스크린샷으로 확인하고, "화면 구조" 표와 다른 부분이 있으면 고친다.

프레임 이름: "Form / Desktop 1440", "Form / Mobile 390". 배경은 bg.canvas, 카드는 bg.surface + 테두리 border.default.
카드: 최대 폭 480, 안쪽 여백 24px, 모서리 8px, 세로 Auto Layout, 자식 사이 간격 24px. 프레임 가운데 정렬, 위 여백 40px.
필드 묶음: 세로 Auto Layout, 간격 6px. 라벨(14, Medium) → 입력창(높이 40px, 모서리 4px, 테두리 border.strong) → 도움말(12, text.secondary).
필드 묶음끼리 간격 16px. 필수 표시(*)는 status.danger.fg.
구분선 1개(border.default) → 체크박스 3줄(높이 32px) → CTA 버튼(폭 100%, 높이 48px, action.primary.bg, 글자 action.primary.text).
모바일 프레임은 카드 좌우 여백만 16px로 줄이고 구조는 같게 둔다.
```

## 참고 코드

단독 실행되는 HTML 한 파일입니다. HTML 프로토타입을 만들 때는 이 구조·클래스·토큰을 그대로 가져다 쓰고, 요청한 화면에 맞게 내용만 바꿉니다.

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Form — Industrial DS</title>
<style>
/* 1. 토큰 — ds.json 에서 가져온 값 */
:root{
  --ds-font-sans:Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', system-ui, sans-serif;
  --ds-font-size-base:16px;
  --ds-font-size-xl:23px;
  --ds-font-weight-bold:700;
  --ds-line-body:1.5;
  --ds-line-heading:1.25;
  --ds-radius-lg:8px;
  --ds-space-card-padding:24px;
  --ds-space-component-gap-md:16px;
  --ds-space-section-gap:40px;
  --ds-space-stack-group-gap:24px;
  --krds-border-width-medium:2px;
  --krds-border-width-regular:1px;
  --krds-button-min-width-lg:90px;
  --krds-check-size-lg:16px;
  --krds-check-size-md:12px;
  --krds-choice-item-offset:3px;
  --krds-dash-height-lg:2px;
  --krds-dash-height-md:1.6px;
  --krds-dash-width-lg:14px;
  --krds-dash-width-md:11.6px;
  --krds-focus-ring-offset:2px;
  --krds-font-family:'Pretendard GOV', Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', system-ui, sans-serif;
  --krds-font-size-label-lg:19px;
  --krds-font-size-label-md:17px;
  --krds-font-size-label-sm:15px;
  --krds-font-size-label-xs:13px;
  --krds-font-weight-regular:400;
  --krds-gap-2:4px;
  --krds-gap-3:8px;
  --krds-gap-7:24px;
  --krds-icon-arrow-down:url("data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgaWQ9Imljb24vYXJyb3ctZG93biI+CjxwYXRoIGlkPSJWZWN0b3IiIGQ9Ik0xOS43MzQ0IDguNDA1MDVDMjAuMDYyOCA4LjcwMDYgMjAuMDg5NCA5LjIwNjQzIDE5Ljc5MzkgOS41MzQ4NUwxMi41OTQ3IDE3LjUzNDlDMTIuNDQzIDE3LjcwMzQgMTIuMjI2OCAxNy43OTk3IDEyIDE3Ljc5OTdDMTEuNzczMiAxNy43OTk3IDExLjU1NzEgMTcuNzAzNSAxMS40MDU0IDE3LjUzNDlMNC4yMDUzNyA5LjUzNDg5QzMuOTA5OCA5LjIwNjQ4IDMuOTM2NDMgOC43MDA2NSA0LjI2NDg0IDguNDA1MDhDNC41OTMyNCA4LjEwOTUxIDUuMDk5MDggOC4xMzYxMyA1LjM5NDY0IDguNDY0NTRMMTIgMTUuODAzOEwxOC42MDQ2IDguNDY0NTdDMTguOTAwMSA4LjEzNjE1IDE5LjQwNTkgOC4xMDk1IDE5LjczNDQgOC40MDUwNVoiIGZpbGwtcnVsZT0iZXZlbm9kZCIgY2xpcC1ydWxlPSJldmVub2RkIiBmaWxsPSIjMzMzNjNEIi8+CjwvZz4KPC9zdmc+Cg==");
  --krds-icon-check-lg:url("data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgaWQ9ImVsZW1lbnQiPgo8ZyBpZD0iUmVjdGFuZ2xlIDk4Ij4KPC9nPgo8cGF0aCBpZD0iVmVjdG9yIDEiIGQ9Ik0yLjY2NzcxIDcuOTk5ODdMNy41MDk4MSAxMi42NjY1TDE0LjAwMSAyLjY2NjU0IiBzdHJva2Utd2lkdGg9IjEuOCIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIiBzdHJva2U9IndoaXRlIi8+CjwvZz4KPC9zdmc+Cg==");
  --krds-icon-check-md:url("data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIiIGhlaWdodD0iMTIiIHZpZXdCb3g9IjAgMCAxMiAxMiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgaWQ9ImVsZW1lbnQiPgo8ZyBpZD0iUmVjdGFuZ2xlIDk4Ij4KPC9nPgo8cGF0aCBpZD0iVmVjdG9yIDEiIGQ9Ik0yIDZMNS42MzE1OCA5LjVMMTAuNSAyIiBzdHJva2Utd2lkdGg9IjEuNiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIiBzdHJva2U9IndoaXRlIi8+CjwvZz4KPC9zdmc+Cg==");
  --krds-icon-size-lg:24px;
  --krds-line-height-body:1.5;
  --krds-padding-1:2px;
  --krds-padding-5:12px;
  --krds-padding-6:16px;
  --krds-padding-7:20px;
  --krds-radio-dot-lg:12px;
  --krds-radio-dot-md:10px;
  --krds-radio-ring-lg:1.6px;
  --krds-radio-ring-md:1.4px;
  --krds-radius-max:1000px;
  --krds-radius-medium3:8px;
  --krds-radius-small1:4px;
  --krds-radius-small2:4px;
  --krds-size-height-3:20px;
  --krds-size-height-4:24px;
  --krds-size-height-8:56px;
  --ds-color-action-primary-bg:#154cc5;
  --ds-color-bg-canvas:#f7f7f8;
  --ds-color-bg-surface:#ffffff;
  --ds-color-border-default:#bec3cb;
  --ds-color-text-primary:#181b20;
  --krds-border-disabled:#b1b8be;
  --krds-border-gray-dark:#58616a;
  --krds-button-disabled-fill:#cdd1d5;
  --krds-button-primary-fill:#256ef4;
  --krds-button-primary-fill-hover:#0b50d0;
  --krds-button-primary-fill-pressed:#083891;
  --krds-element-disabled-dark:#8a949e;
  --krds-element-disabled-light:#cdd1d5;
  --krds-element-gray-dark:#58616a;
  --krds-element-inverse:#ffffff;
  --krds-element-primary:#256ef4;
  --krds-icon-disabled-on:#6d7882;
  --krds-icon-gray:#33363d;
  --krds-input-border:#58616a;
  --krds-input-border-active:#256ef4;
  --krds-input-border-disabled:#b1b8be;
  --krds-input-border-error:#de3412;
  --krds-input-surface:#ffffff;
  --krds-input-surface-disabled:#cdd1d5;
  --krds-surface-white-subtler:#ffffff;
  --krds-text-basic:#1e2124;
  --krds-text-bolder:#131416;
  --krds-text-danger:#bd2c0f;
  --krds-text-disabled:#8a949e;
  --krds-text-disabled-on:#6d7882;
  --krds-text-inverse-static:#ffffff;
  --krds-text-subtle:#464c53;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --ds-color-action-primary-bg:#5784e6;
    --ds-color-bg-canvas:#181b20;
    --ds-color-bg-surface:#2b323a;
    --ds-color-border-default:#3e4855;
    --ds-color-text-primary:#f7f7f8;
    --krds-border-disabled:#464c53;
    --krds-border-gray-dark:#8a949e;
    --krds-button-disabled-fill:#33363d;
    --krds-button-primary-fill:#256ef4;
    --krds-button-primary-fill-hover:#0b50d0;
    --krds-button-primary-fill-pressed:#083891;
    --krds-element-disabled-dark:#58616a;
    --krds-element-disabled-light:#33363d;
    --krds-element-gray-dark:#8a949e;
    --krds-element-inverse:#131416;
    --krds-element-primary:#256ef4;
    --krds-icon-disabled-on:#6d7882;
    --krds-icon-gray:#f4f5f6;
    --krds-input-border:#8a949e;
    --krds-input-border-active:#256ef4;
    --krds-input-border-disabled:#464c53;
    --krds-input-border-error:#de3412;
    --krds-input-surface:#1e2124;
    --krds-input-surface-disabled:#131416;
    --krds-surface-white-subtler:#1e2124;
    --krds-text-basic:#f4f5f6;
    --krds-text-bolder:#e6e8ea;
    --krds-text-danger:#f7afa1;
    --krds-text-disabled:#58616a;
    --krds-text-disabled-on:#6d7882;
    --krds-text-inverse-static:#ffffff;
    --krds-text-subtle:#cdd1d5;
    color-scheme:dark;
  }
}
[data-theme="dark"]{
  --ds-color-action-primary-bg:#5784e6;
  --ds-color-bg-canvas:#181b20;
  --ds-color-bg-surface:#2b323a;
  --ds-color-border-default:#3e4855;
  --ds-color-text-primary:#f7f7f8;
  --krds-border-disabled:#464c53;
  --krds-border-gray-dark:#8a949e;
  --krds-button-disabled-fill:#33363d;
  --krds-button-primary-fill:#256ef4;
  --krds-button-primary-fill-hover:#0b50d0;
  --krds-button-primary-fill-pressed:#083891;
  --krds-element-disabled-dark:#58616a;
  --krds-element-disabled-light:#33363d;
  --krds-element-gray-dark:#8a949e;
  --krds-element-inverse:#131416;
  --krds-element-primary:#256ef4;
  --krds-icon-disabled-on:#6d7882;
  --krds-icon-gray:#f4f5f6;
  --krds-input-border:#8a949e;
  --krds-input-border-active:#256ef4;
  --krds-input-border-disabled:#464c53;
  --krds-input-border-error:#de3412;
  --krds-input-surface:#1e2124;
  --krds-input-surface-disabled:#131416;
  --krds-surface-white-subtler:#1e2124;
  --krds-text-basic:#f4f5f6;
  --krds-text-bolder:#e6e8ea;
  --krds-text-danger:#f7afa1;
  --krds-text-disabled:#58616a;
  --krds-text-disabled-on:#6d7882;
  --krds-text-inverse-static:#ffffff;
  --krds-text-subtle:#cdd1d5;
  color-scheme:dark;
}

/* 2. 공통 컴포넌트 */
*,*::before,*::after{box-sizing:border-box}
.ds-root{font-family:var(--ds-font-sans);font-size:var(--ds-font-size-base);line-height:var(--ds-line-body);color:var(--ds-color-text-primary);background:var(--ds-color-bg-canvas);-webkit-font-smoothing:antialiased}
.ds-root h1,.ds-root h2,.ds-root h3,.ds-root p{margin:0}
.ds-card{background:var(--ds-color-bg-surface);border:1px solid var(--ds-color-border-default);border-radius:var(--ds-radius-lg);padding:var(--ds-space-card-padding)}
.ds-divider{border:0;border-top:1px solid var(--ds-color-border-default);margin:0}
.ds-btn{display:inline-flex;align-items:center;justify-content:center;gap:var(--krds-gap-2);height:var(--krds-size-height-8);min-width:var(--krds-button-min-width-lg);padding:0 var(--krds-padding-7);border:var(--krds-border-width-regular) solid transparent;border-radius:var(--krds-radius-medium3);font-family:var(--krds-font-family);font-size:var(--krds-font-size-label-lg);font-weight:var(--krds-font-weight-regular);line-height:var(--krds-line-height-body);cursor:pointer;text-decoration:none;white-space:nowrap}
.ds-btn--lg{height:var(--krds-size-height-8)}
.ds-btn--block{display:flex;width:100%}
.ds-btn--primary{background:var(--krds-button-primary-fill);color:var(--krds-text-inverse-static)}
.ds-btn--primary:hover{background:var(--krds-button-primary-fill-hover)}
.ds-btn--primary:active{background:var(--krds-button-primary-fill-pressed)}
.ds-btn:disabled{background:var(--krds-button-disabled-fill);border-color:transparent;color:var(--krds-text-disabled-on);cursor:not-allowed}
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible{outline:2px solid var(--ds-color-action-primary-bg);outline-offset:var(--krds-focus-ring-offset)}
.ds-btn:disabled{--icon-color:var(--krds-icon-disabled-on)}
.ds-field{display:flex;flex-direction:column;gap:var(--krds-gap-3);min-width:0;font-family:var(--krds-font-family)}
.ds-label{font-size:var(--krds-font-size-label-sm);font-weight:var(--krds-font-weight-regular);line-height:var(--krds-line-height-body);color:var(--krds-text-basic)}
.ds-label .req{color:var(--krds-text-danger);margin-left:2px}
.ds-help{font-size:var(--krds-font-size-label-xs);line-height:var(--krds-line-height-body);color:var(--krds-text-subtle)}
.ds-input{width:100%;height:var(--krds-size-height-8);padding:0 var(--krds-padding-6);border:var(--krds-border-width-regular) solid var(--krds-input-border);border-radius:var(--krds-radius-medium3);background-color:var(--krds-input-surface);color:var(--krds-text-basic);font-family:var(--krds-font-family);font-size:var(--krds-font-size-label-lg);line-height:var(--krds-line-height-body);font-weight:var(--krds-font-weight-regular)}
textarea.ds-input{height:auto;min-height:112px;padding:var(--krds-padding-5) var(--krds-padding-6);resize:vertical}
.ds-input::placeholder{color:var(--krds-text-disabled)}
.ds-input:focus{padding:0 calc(var(--krds-padding-6) - 1px);border:var(--krds-border-width-medium) solid var(--krds-input-border-active);outline:none}
textarea.ds-input:focus{padding:calc(var(--krds-padding-5) - 1px) calc(var(--krds-padding-6) - 1px)}
.ds-input:disabled{background-color:var(--krds-input-surface-disabled);border-color:var(--krds-input-border-disabled);color:var(--krds-text-disabled-on);cursor:not-allowed}
.ds-input:disabled::placeholder{color:var(--krds-text-disabled-on)}
.ds-field.is-error .ds-input{padding:0 calc(var(--krds-padding-6) - 1px);border:var(--krds-border-width-medium) solid var(--krds-input-border-error)}
.ds-select{position:relative;display:block}
.ds-select>select.ds-input{appearance:none;-webkit-appearance:none;padding-right:calc(var(--krds-padding-6) + var(--krds-icon-size-lg) + var(--krds-gap-3));cursor:pointer;text-overflow:ellipsis}
.ds-select>select.ds-input:focus{padding-right:calc(var(--krds-padding-6) + var(--krds-icon-size-lg) + var(--krds-gap-3) - 1px)}
.ds-select>select.ds-input:disabled{cursor:not-allowed}
.ds-select>select.ds-input:invalid{color:var(--krds-text-disabled)}
.ds-select>select.ds-input option{color:var(--krds-text-basic);background:var(--krds-surface-white-subtler)}
.ds-select::after{content:"";position:absolute;top:50%;right:var(--krds-padding-6);width:var(--krds-icon-size-lg);height:var(--krds-icon-size-lg);transform:translateY(-50%);pointer-events:none;background-color:var(--krds-icon-gray);-webkit-mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat;mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat}
.ds-choice-group{display:flex;flex-direction:column;gap:var(--krds-gap-7)}
.ds-choice{position:relative;display:flex;align-items:flex-start;gap:var(--krds-gap-3);font-family:var(--krds-font-family);cursor:pointer}
.ds-choice>input{position:absolute;opacity:0;width:var(--krds-size-height-4);height:var(--krds-size-height-4);margin:0;cursor:inherit}
.ds-choice__box{flex:none;display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:var(--krds-size-height-4);height:var(--krds-size-height-4);margin:var(--krds-choice-item-offset) 0;padding:var(--krds-padding-1);border:var(--krds-border-width-regular) solid var(--krds-border-gray-dark);border-radius:var(--krds-radius-small2);background:var(--krds-element-inverse)}
.ds-choice--radio .ds-choice__box{border-color:var(--krds-element-gray-dark);border-radius:var(--krds-radius-max)}
.ds-choice__label{display:flex;flex-direction:column;gap:var(--krds-gap-2);min-width:0;line-height:var(--krds-line-height-body)}
.ds-choice__text{font-size:var(--krds-font-size-label-lg);color:var(--krds-text-bolder)}
.ds-choice--md .ds-choice__box{width:var(--krds-size-height-3);height:var(--krds-size-height-3);border-radius:var(--krds-radius-small1)}
.ds-choice--radio.ds-choice--md .ds-choice__box{border-radius:var(--krds-radius-max)}
.ds-choice--md .ds-choice__text{font-size:var(--krds-font-size-label-md)}
.ds-choice>input:checked+.ds-choice__box,.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box{background:var(--krds-element-primary);border-color:var(--krds-element-primary)}
.ds-choice>input:checked+.ds-choice__box::after{content:"";width:var(--krds-check-size-lg);height:var(--krds-check-size-lg);background-color:var(--krds-text-inverse-static);-webkit-mask:var(--krds-icon-check-lg) center/100% 100% no-repeat;mask:var(--krds-icon-check-lg) center/100% 100% no-repeat}
.ds-choice--md>input:checked+.ds-choice__box::after{width:var(--krds-check-size-md);height:var(--krds-check-size-md);-webkit-mask-image:var(--krds-icon-check-md);mask-image:var(--krds-icon-check-md)}
.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after{content:"";width:var(--krds-dash-width-lg);height:var(--krds-dash-height-lg);border-radius:var(--krds-dash-height-lg);background:var(--krds-text-inverse-static)}
.ds-choice--md>input[type="checkbox"]:indeterminate+.ds-choice__box::after{width:var(--krds-dash-width-md);height:var(--krds-dash-height-md)}
.ds-choice--radio>input:checked+.ds-choice__box{background:var(--krds-element-inverse);border-color:var(--krds-element-primary);border-width:var(--krds-radio-ring-lg)}
.ds-choice--radio>input:checked+.ds-choice__box::after{content:"";width:var(--krds-radio-dot-lg);height:var(--krds-radio-dot-lg);border-radius:var(--krds-radius-max);background:var(--krds-element-primary);-webkit-mask:none;mask:none}
.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box{border-width:var(--krds-radio-ring-md)}
.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box::after{width:var(--krds-radio-dot-md);height:var(--krds-radio-dot-md)}
.ds-choice:has(>input:disabled){cursor:not-allowed}
.ds-choice>input:disabled+.ds-choice__box{background:var(--krds-element-disabled-light);border-color:var(--krds-border-disabled)}
.ds-choice--radio>input:disabled+.ds-choice__box{border-color:var(--krds-element-disabled-dark)}
.ds-choice>input:disabled:checked+.ds-choice__box::after{background-color:var(--krds-element-disabled-dark)}
.ds-choice--radio>input:disabled:checked+.ds-choice__box::after{background:var(--krds-element-disabled-dark)}
.ds-choice>input[type="checkbox"]:disabled:indeterminate+.ds-choice__box::after{background:var(--krds-element-disabled-dark)}
.ds-choice:has(>input:disabled) .ds-choice__text,.ds-choice:has(>input:disabled) .ds-choice__hint{color:var(--krds-text-disabled)}
.ds-choice>input:focus-visible+.ds-choice__box{outline:2px solid var(--ds-color-action-primary-bg);outline-offset:var(--krds-focus-ring-offset)}
.ds-choice .more{margin-left:auto;color:var(--krds-text-subtle)}

/* 3. Form 템플릿 */
.f-page{min-height:100vh;display:flex;justify-content:center;align-items:flex-start;padding:var(--ds-space-section-gap) var(--ds-space-component-gap-md)}
.f-card{width:100%;max-width:480px;display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
.f-title{font-size:var(--ds-font-size-xl);line-height:var(--ds-line-heading);font-weight:var(--ds-font-weight-bold)}
.f-fields{display:flex;flex-direction:column;gap:var(--ds-space-component-gap-md)}
</style>
</head>
<body class="ds-root">
<main class="f-page">
  <form class="ds-card f-card" novalidate>
    <h1 class="f-title">회원 가입</h1>
    <div class="f-fields">
      <div class="ds-field">
        <label class="ds-label" for="f-name">이름<span class="req" aria-hidden="true">*</span></label>
        <input class="ds-input" id="f-name" name="name" type="text" placeholder="이름을 입력해 주세요." required>
        <p class="ds-help">실명을 입력해 주세요.</p>
      </div>
      <div class="ds-field">
        <label class="ds-label" for="f-email">이메일<span class="req" aria-hidden="true">*</span></label>
        <input class="ds-input" id="f-email" name="email" type="email" placeholder="name@example.com" required>
        <p class="ds-help">로그인에 사용합니다.</p>
      </div>
      <div class="ds-field">
        <label class="ds-label" for="f-phone">연락처<span class="req" aria-hidden="true">*</span></label>
        <input class="ds-input" id="f-phone" name="phone" type="tel" placeholder="010-0000-0000" required>
        <p class="ds-help">하이픈(-)을 포함해 입력해 주세요.</p>
      </div>
      <div class="ds-field">
        <label class="ds-label" for="f-type">가입 유형<span class="req" aria-hidden="true">*</span></label>
        <div class="ds-select"><select class="ds-input" id="f-type" name="type" required>
          <option value="">선택해 주세요.</option>
          <option>개인</option>
          <option>기업</option>
        </select></div>
        <p class="ds-help">나중에 바꿀 수 있습니다.</p>
      </div>
    </div>
    <hr class="ds-divider">
    <div class="ds-choice-group">
      <label class="ds-choice"><input type="checkbox" id="f-all"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">약관 전체 동의</span></span></label>
      <label class="ds-choice"><input type="checkbox" class="f-term"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">서비스 이용약관 (필수)</span></span><span class="more" aria-hidden="true">›</span></label>
      <label class="ds-choice"><input type="checkbox" class="f-term"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">개인정보 수집 및 이용 (필수)</span></span><span class="more" aria-hidden="true">›</span></label>
    </div>
    <button class="ds-btn ds-btn--primary ds-btn--lg ds-btn--block" id="f-submit" type="submit" disabled>가입하기</button>
  </form>
</main>
<script>
(function(){
  var form=document.querySelector('.f-card'),all=document.getElementById('f-all'),terms=[].slice.call(document.querySelectorAll('.f-term')),btn=document.getElementById('f-submit');
  function sync(){btn.disabled=!terms.every(function(t){return t.checked;});all.checked=terms.every(function(t){return t.checked;});}
  all.addEventListener('change',function(){terms.forEach(function(t){t.checked=all.checked;});sync();});
  terms.forEach(function(t){t.addEventListener('change',sync);});
  form.addEventListener('submit',function(e){
    e.preventDefault();var ok=true;
    [].slice.call(form.querySelectorAll('[required]')).forEach(function(el){
      var f=el.closest('.ds-field'),bad=!el.value.trim();f.classList.toggle('is-error',bad);
      var h=f.querySelector('.ds-help'),m=f.querySelector('.ds-msg');
      if(h)h.hidden=bad;
      if(bad&&!m){m=document.createElement('p');m.className='ds-msg ds-msg--danger';m.textContent='필수 항목입니다.';f.appendChild(m);}
      if(!bad&&m)m.remove();
      if(bad)ok=false;});
  });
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
