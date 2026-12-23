# 컴포넌트 — Industrial DS

> 템플릿이 공통으로 쓰는 기본 컴포넌트. 클래스 이름·마크업·토큰을 그대로 쓴다.

토큰 변수는 사이트 루트의 `tokens.css` 에 있다 (`Industrial DS` v0.1.0). 단독 HTML 이면 필요한 변수만 `:root` 에 옮겨 쓴다.

## 규칙 (반드시 지킬 것)

- 아래 클래스 이름과 구조를 그대로 쓴다. 새 클래스나 인라인 스타일로 같은 컴포넌트를 다시 만들지 않는다.
- 색·간격·반경·높이는 토큰(`var(--ds-…)`)으로만 쓴다. hex 색상값과 px 직접값을 새로 만들지 않는다.
- 필요한 CSS 는 각 컴포넌트의 "CSS" 블록이나 `kit.css` 에 있다. 단독 HTML 이면 `tokens.css` 의 변수와 함께 `<style>` 안에 넣는다.
- 라이트/다크 모두에서 보인다. 시맨틱 토큰만 쓰면 `data-theme` 에 따라 자동으로 바뀐다.
- 표에 없는 상태(예: 버튼의 로딩)가 필요하면 임의로 만들지 말고 사용자에게 먼저 알린다.

## 목록

- [Button](#button): KRDS 표준 버튼. 유형 3종(Primary, Secondary, Tertiary) × 크기 5종(XLarge~XSmall) × 상태 4종(기본, 호버, 눌림, 비활성) = 60가지, 아이콘 위치 3종, 텍스트 버튼입니다.
- [Field](#field): 라벨 → 입력 박스 → 메시지를 한 묶음으로 만드는 틀. KRDS 규칙에 따라 묶음 안 간격은 8px 입니다. 메시지는 안내·성공·오류 3종입니다.
- [Select · Input](#input): KRDS 셀렉트 박스. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 6종(기본·포커스·완료·오류·비활성·보기). 한 줄 입력과 여러 줄 입력(textarea)도 같은 박스 스타일을 씁니다.
- [Checkbox · Radio](#choice): KRDS 체크박스와 라디오 버튼. 크기 2종(Large 24 · Medium 20), 선택 상태(체크박스는 중간 상태 포함), 비활성, 도움말 글, 목록, 정렬형이 있습니다.
- [Chip](#chip): KRDS 칩. 하나만 고르는 싱글 칩과 여러 개를 고르는 멀티 칩이 있습니다. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 3종(기본 · 선택 · 비활성). 선택 상태는 `aria-pressed` 로 나타냅니다.
- [Badge](#badge): KRDS 배지. 유형 3종(윤곽 · 채움 · 연한 채움) × 색 8종(primary · secondary · tertiary · point · danger · warning · success · info) × 크기 2종(Large 32 · Medium 24). info 색에는 비활성이 있습니다.
- [Card](#card): 내용을 묶는 면. KRDS 에 Card 컴포넌트가 없어 Color System 의 면·테두리 색과 간격·모서리 숫자로 구성했습니다.
- [Divider](#divider): 내용을 나누는 얇은 선. 가로(기본)와 세로가 있습니다. 색은 Color System 의 divider/gray-light 입니다.

## Button

KRDS 표준 버튼. 유형 3종(Primary, Secondary, Tertiary) × 크기 5종(XLarge~XSmall) × 상태 4종(기본, 호버, 눌림, 비활성) = 60가지, 아이콘 위치 3종, 텍스트 버튼입니다.

클래스: `.ds-btn`, `.ds-btn-text`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md), [List](templates/list.md)

KRDS Figma 원본: [Button 변형 60종](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=305-2236), [Button 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=300-26057), [Button 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=4768-29663)

### 사용 규칙

- 유형 3종: 한 화면의 1차 동작(CTA)에는 Primary 를 하나만 쓴다. 보조 동작은 Secondary, 그 아래 위계는 Tertiary, 가장 약한 동작은 텍스트 버튼(`ds-btn-text`).
- 크기 5종은 클래스로 정한다: `--xl` 64, 기본(lg) 56, `--md` 48, `--sm` 40, `--xs` 32. 높이를 직접 지정하지 않는다. 최소 폭은 크기마다 정해져 있다(98·90·78·64·60).
- 상태 4종: 호버, 눌림은 CSS 가 자동으로 바꾼다. 비활성은 `disabled` 속성으로만 만든다. 비활성은 유형과 관계없이 같은 회색 면(`button-disabled-fill`)이다.
- 아이콘은 `<span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true">` 을 글자 앞(왼쪽), 뒤(오른쪽), 양쪽에 둔다. 크기 24(xl·lg), 20(md), 16(sm·xs). Primary 는 흰색, Secondary 는 파란색, Tertiary·텍스트는 회색, 비활성은 연한 회색.
- 링크로 이동하는 동작은 `<a class="ds-btn …">` 로 같은 클래스를 쓴다.
- 키보드 포커스 링(2px)은 자동으로 나온다. `outline: none` 으로 지우지 않는다. 포커스 링 두께와 간격은 KRDS 파일에 정의가 없어서 임시값이다.
- 글꼴은 KRDS 의 Pretendard GOV 이다. 페이지에 `pretendard-gov-dynamic-subset.min.css` 를 불러온다.

### 마크업 예시

```html
<button class="ds-btn ds-btn--primary" type="button">Primary</button>
<button class="ds-btn ds-btn--secondary" type="button">Secondary</button>
<button class="ds-btn ds-btn--tertiary" type="button">Tertiary</button>

<button class="ds-btn ds-btn--primary ds-btn--xl" type="button">XLarge</button>
<button class="ds-btn ds-btn--primary ds-btn--lg" type="button">Large</button>
<button class="ds-btn ds-btn--primary ds-btn--md" type="button">Medium</button>
<button class="ds-btn ds-btn--primary ds-btn--sm" type="button">Small</button>
<button class="ds-btn ds-btn--primary ds-btn--xs" type="button">XSmall</button>

<button class="ds-btn ds-btn--primary" type="button">기본</button>
<button class="ds-btn ds-btn--primary" type="button" disabled>비활성</button>
<button class="ds-btn ds-btn--secondary" type="button">기본</button>
<button class="ds-btn ds-btn--secondary" type="button" disabled>비활성</button>
<button class="ds-btn ds-btn--tertiary" type="button">기본</button>
<button class="ds-btn ds-btn--tertiary" type="button" disabled>비활성</button>

<div class="demo-matrix">
<button class="ds-btn ds-btn--primary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--primary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--primary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--primary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--primary ds-btn--xs" type="button">XSmall</button>
<button class="ds-btn ds-btn--secondary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--secondary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--secondary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--secondary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--secondary ds-btn--xs" type="button">XSmall</button>
<button class="ds-btn ds-btn--tertiary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--tertiary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--tertiary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--tertiary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--tertiary ds-btn--xs" type="button">XSmall</button>
</div>

<button class="ds-btn ds-btn--primary" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>다운로드</button>
<button class="ds-btn ds-btn--secondary" type="button">다음<span class="ds-btn__icon ds-btn__icon--arrow-right" aria-hidden="true"></span></button>
<button class="ds-btn ds-btn--tertiary" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>저장<span class="ds-btn__icon ds-btn__icon--arrow-right" aria-hidden="true"></span></button>
<button class="ds-btn ds-btn--primary" type="button" disabled><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>비활성</button>

<button class="ds-btn ds-btn--primary ds-btn--lg ds-btn--block" type="button">결제하기</button>

<button class="ds-btn-text" type="button">Large</button>
<button class="ds-btn-text ds-btn-text--md" type="button">Medium</button>
<button class="ds-btn-text ds-btn-text--sm" type="button">Small</button>
<button class="ds-btn-text" type="button" disabled>비활성</button>
<button class="ds-btn-text" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>저장</button>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-btn` | `gap` | `--krds-gap-2` | 4px | `gap/2` |
| `.ds-btn` | `height` | `--krds-size-height-8` | 56px | `size-height/8` |
| `.ds-btn` | `min-width` | `--krds-button-min-width-lg` | 90px | — |
| `.ds-btn` | `padding` | `--krds-padding-7` | 20px | `padding/7` |
| `.ds-btn` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-btn` | `border-radius` | `--krds-radius-medium3` | 8px | `radius/medium3` |
| `.ds-btn` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-btn` | `font-size` | `--krds-font-size-label-lg` | 19px | `font-size/label/large` |
| `.ds-btn` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-btn` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-btn--xl` | `height` | `--krds-size-height-9` | 64px | `size-height/9` |
| `.ds-btn--xl` | `min-width` | `--krds-button-min-width-xl` | 98px | — |
| `.ds-btn--xl` | `padding` | `--krds-padding-8` | 24px | `padding/8` |
| `.ds-btn--xl` | `border-radius` | `--krds-radius-medium4` | 8px | `radius/medium4` |
| `.ds-btn--lg` | `height` | `--krds-size-height-8` | 56px | `size-height/8` |
| `.ds-btn--md` | `height` | `--krds-size-height-7` | 48px | `size-height/7` |
| `.ds-btn--md` | `min-width` | `--krds-button-min-width-md` | 78px | — |
| `.ds-btn--md` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-btn--md` | `border-radius` | `--krds-radius-medium2` | 6px | `radius/medium2` |
| `.ds-btn--md` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-btn--sm` | `height` | `--krds-size-height-6` | 40px | `size-height/6` |
| `.ds-btn--sm` | `min-width` | `--krds-button-min-width-sm` | 64px | — |
| `.ds-btn--sm` | `padding` | `--krds-padding-5` | 12px | `padding/5` |
| `.ds-btn--sm` | `border-radius` | `--krds-radius-medium1` | 6px | `radius/medium1` |
| `.ds-btn--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-btn--xs` | `height` | `--krds-size-height-5` | 32px | `size-height/5` |
| `.ds-btn--xs` | `min-width` | `--krds-button-min-width-xs` | 60px | — |
| `.ds-btn--xs` | `padding` | `--krds-padding-4` | 10px | `padding/4` |
| `.ds-btn--xs` | `gap` | `--krds-gap-1` | 2px | `gap/1` |
| `.ds-btn--xs` | `border-radius` | `--krds-radius-small3` | 4px | `radius/small3` |
| `.ds-btn--xs` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-btn--primary` | `background` | `--krds-button-primary-fill` | #256ef4 | `color/button/primary-fill` |
| `.ds-btn--primary` | `color` | `--krds-text-inverse-static` | #ffffff | `color/text/inverse-static` |
| `.ds-btn--primary:hover` | `background` | `--krds-button-primary-fill-hover` | #0b50d0 | `color/button/primary-fill-hover` |
| `.ds-btn--primary:active` | `background` | `--krds-button-primary-fill-pressed` | #083891 | `color/button/primary-fill-pressed` |
| `.ds-btn--secondary` | `background` | `--krds-button-secondary-fill` | #ecf2fe / #020f27 | `color/button/secondary-fill` |
| `.ds-btn--secondary` | `border-color` | `--krds-button-secondary-border` | #256ef4 | `color/button/secondary-border` |
| `.ds-btn--secondary` | `color` | `--krds-text-primary` | #0b50d0 / #b1cefb | `color/text/primary` |
| `.ds-btn--secondary:hover` | `background` | `--krds-button-secondary-fill-hover` | #d8e5fd / #03163a | `color/button/secondary-fill-hover` |
| `.ds-btn--secondary:active` | `background` | `--krds-button-secondary-fill-pressed` | #b1cefb / #052561 | `color/button/secondary-fill-pressed` |
| `.ds-btn--tertiary` | `background` | `--krds-button-tertiary-fill` | #ffffff00 / #00000000 | `color/button/tertiary-fill` |
| `.ds-btn--tertiary` | `border-color` | `--krds-button-tertiary-border` | #58616a / #8a949e | `color/button/tertiary-border` |
| `.ds-btn--tertiary` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-btn--tertiary:hover` | `background` | `--krds-button-tertiary-fill-hover` | #f4f5f6 / #131416 | `color/button/tertiary-fill-hover` |
| `.ds-btn--tertiary:active` | `background` | `--krds-button-tertiary-fill-pressed` | #e6e8ea / #33363d | `color/button/tertiary-fill-pressed` |
| `.ds-btn:disabled` | `background` | `--krds-button-disabled-fill` | #cdd1d5 / #33363d | `color/button/disabled-fill` |
| `.ds-btn:disabled` | `color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |
| `.ds-btn:focus-visible` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-btn:focus-visible` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |
| `.ds-btn--md .ds-btn__icon` | `width` | `--krds-icon-size-md` | 20px | — |
| `.ds-btn--md .ds-btn__icon` | `height` | `--krds-icon-size-md` | 20px | — |
| `.ds-btn--sm .ds-btn__icon, .ds-btn--xs .ds-btn__icon` | `width` | `--krds-icon-size-sm` | 16px | — |
| `.ds-btn--sm .ds-btn__icon, .ds-btn--xs .ds-btn__icon` | `height` | `--krds-icon-size-sm` | 16px | — |
| `.ds-btn--secondary` | `--icon-color` | `--krds-icon-primary` | #256ef4 / #b1cefb | `color/icon/primary` |
| `.ds-btn--tertiary` | `--icon-color` | `--krds-icon-gray` | #33363d / #f4f5f6 | `color/icon/gray` |
| `.ds-btn:disabled` | `--icon-color` | `--krds-icon-disabled-on` | #6d7882 | `color/icon/disabled-on` |
| `.ds-btn-text` | `--icon-color` | `--krds-icon-gray` | #33363d / #f4f5f6 | `color/icon/gray` |
| `.ds-btn-text:disabled` | `--icon-color` | `--krds-icon-disabled` | #8a949e / #58616a | `color/icon/disabled` |
| `.ds-btn-text` | `gap` | `--krds-gap-2` | 4px | `gap/2` |
| `.ds-btn-text` | `height` | `--krds-size-height-6` | 40px | `size-height/6` |
| `.ds-btn-text` | `padding` | `--krds-padding-1` | 2px | `padding/1` |
| `.ds-btn-text` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-btn-text` | `border` | `--krds-border-transparency` | #00000000 / #ffffff40 | `color/border/transparency` |
| `.ds-btn-text` | `border-radius` | `--krds-radius-medium1` | 6px | `radius/medium1` |
| `.ds-btn-text` | `background` | `--krds-button-text-fill` | #ffffff00 / #00000000 | `color/button/text-fill` |
| `.ds-btn-text` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-btn-text` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-btn-text` | `font-size` | `--krds-font-size-label-lg` | 19px | `font-size/label/large` |
| `.ds-btn-text` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-btn-text` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-btn-text--md` | `height` | `--krds-size-height-5` | 32px | `size-height/5` |
| `.ds-btn-text--md` | `border-radius` | `--krds-radius-small3` | 4px | `radius/small3` |
| `.ds-btn-text--md` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-btn-text--sm` | `height` | `--krds-size-height-4` | 24px | `size-height/4` |
| `.ds-btn-text--sm` | `gap` | `--krds-gap-1` | 2px | `gap/1` |
| `.ds-btn-text--sm` | `border-radius` | `--krds-radius-small2` | 4px | `radius/small2` |
| `.ds-btn-text--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-btn-text:hover` | `background` | `--krds-button-text-fill-hover` | #eef2f7 / #091f25 | `color/button/text-fill-hover` |
| `.ds-btn-text:active` | `background` | `--krds-button-text-fill-pressed` | #d6e0eb / #0e3139 | `color/button/text-fill-pressed` |
| `.ds-btn-text:disabled` | `background` | `--krds-button-text-fill` | #ffffff00 / #00000000 | `color/button/text-fill` |
| `.ds-btn-text:disabled` | `color` | `--krds-text-disabled` | #8a949e / #58616a | `color/text/disabled` |
| `.ds-btn-text:focus-visible` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-btn-text:focus-visible` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |

### CSS

```css
.ds-btn {
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:var(--krds-gap-2);
  height:var(--krds-size-height-8);
  min-width:var(--krds-button-min-width-lg);
  padding:0 var(--krds-padding-7);
  border:var(--krds-border-width-regular) solid transparent;
  border-radius:var(--krds-radius-medium3);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-lg);
  font-weight:var(--krds-font-weight-regular);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
  text-decoration:none;
  white-space:nowrap;
}
.ds-btn--xl {
  height:var(--krds-size-height-9);
  min-width:var(--krds-button-min-width-xl);
  padding:0 var(--krds-padding-8);
  border-radius:var(--krds-radius-medium4);
}
.ds-btn--lg {
  height:var(--krds-size-height-8);
}
.ds-btn--md {
  height:var(--krds-size-height-7);
  min-width:var(--krds-button-min-width-md);
  padding:0 var(--krds-padding-6);
  border-radius:var(--krds-radius-medium2);
  font-size:var(--krds-font-size-label-md);
}
.ds-btn--sm {
  height:var(--krds-size-height-6);
  min-width:var(--krds-button-min-width-sm);
  padding:0 var(--krds-padding-5);
  border-radius:var(--krds-radius-medium1);
  font-size:var(--krds-font-size-label-sm);
}
.ds-btn--xs {
  height:var(--krds-size-height-5);
  min-width:var(--krds-button-min-width-xs);
  padding:0 var(--krds-padding-4);
  gap:var(--krds-gap-1);
  border-radius:var(--krds-radius-small3);
  font-size:var(--krds-font-size-label-sm);
}
.ds-btn--block {
  display:flex;
  width:100%;
}
.ds-btn--primary {
  background:var(--krds-button-primary-fill);
  color:var(--krds-text-inverse-static);
}
.ds-btn--primary:hover {
  background:var(--krds-button-primary-fill-hover);
}
.ds-btn--primary:active {
  background:var(--krds-button-primary-fill-pressed);
}
.ds-btn--secondary {
  background:var(--krds-button-secondary-fill);
  border-color:var(--krds-button-secondary-border);
  color:var(--krds-text-primary);
}
.ds-btn--secondary:hover {
  background:var(--krds-button-secondary-fill-hover);
}
.ds-btn--secondary:active {
  background:var(--krds-button-secondary-fill-pressed);
}
.ds-btn--tertiary {
  background:var(--krds-button-tertiary-fill);
  border-color:var(--krds-button-tertiary-border);
  color:var(--krds-text-basic);
}
.ds-btn--tertiary:hover {
  background:var(--krds-button-tertiary-fill-hover);
}
.ds-btn--tertiary:active {
  background:var(--krds-button-tertiary-fill-pressed);
}
.ds-btn:disabled {
  background:var(--krds-button-disabled-fill);
  border-color:transparent;
  color:var(--krds-text-disabled-on);
  cursor:not-allowed;
}
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
.ds-btn--md .ds-btn__icon {
  width:var(--krds-icon-size-md);
  height:var(--krds-icon-size-md);
}
.ds-btn--sm .ds-btn__icon,.ds-btn--xs .ds-btn__icon {
  width:var(--krds-icon-size-sm);
  height:var(--krds-icon-size-sm);
}
.ds-btn--secondary {
  --icon-color:var(--krds-icon-primary);
}
.ds-btn--tertiary {
  --icon-color:var(--krds-icon-gray);
}
.ds-btn:disabled {
  --icon-color:var(--krds-icon-disabled-on);
}
.ds-btn-text {
  --icon-color:var(--krds-icon-gray);
}
.ds-btn-text:disabled {
  --icon-color:var(--krds-icon-disabled);
}
.ds-btn-text {
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:var(--krds-gap-2);
  height:var(--krds-size-height-6);
  padding:0 var(--krds-padding-1);
  border:var(--krds-border-width-regular) solid var(--krds-border-transparency);
  border-radius:var(--krds-radius-medium1);
  background:var(--krds-button-text-fill);
  color:var(--krds-text-basic);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-lg);
  font-weight:var(--krds-font-weight-regular);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
  text-decoration:none;
  white-space:nowrap;
}
.ds-btn-text--md {
  height:var(--krds-size-height-5);
  border-radius:var(--krds-radius-small3);
  font-size:var(--krds-font-size-label-md);
}
.ds-btn-text--sm {
  height:var(--krds-size-height-4);
  gap:var(--krds-gap-1);
  border-radius:var(--krds-radius-small2);
  font-size:var(--krds-font-size-label-sm);
}
.ds-btn-text:hover {
  background:var(--krds-button-text-fill-hover);
}
.ds-btn-text:active {
  background:var(--krds-button-text-fill-pressed);
}
.ds-btn-text:disabled {
  background:var(--krds-button-text-fill);
  color:var(--krds-text-disabled);
  cursor:not-allowed;
}
.ds-btn-text:focus-visible {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
```

## Field

라벨 → 입력 박스 → 메시지를 한 묶음으로 만드는 틀. KRDS 규칙에 따라 묶음 안 간격은 8px 입니다. 메시지는 안내·성공·오류 3종입니다.

클래스: `.ds-field`, `.ds-label`, `.ds-help`, `.ds-msg`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md), [List](templates/list.md)

KRDS Figma 원본: [Select 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=288-26188), [Select 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=5173-4612)

### 사용 규칙

- 입력창은 항상 라벨과 짝으로 만든다. `<label for>` 와 입력창의 `id` 를 맞춘다.
- 순서는 라벨, (힌트), 입력 박스, 메시지. 묶음 안 간격 8px(`gap/3`)은 `ds-field` 가 만든다.
- 필수 항목의 `*` 에는 `aria-hidden="true"` 를 붙이고, 입력창에는 `required` 를 둔다.
- 메시지는 아이콘이 붙는 `ds-msg--info|success|danger`. 오류일 때는 `ds-field` 에 `is-error` 도 함께 붙여 박스 테두리를 빨간 2px 로 바꾼다. 힌트 글(`ds-help`)은 아이콘 없는 보조 설명이다.
- 묶음 사이 간격은 템플릿(레이아웃)이 정한다. Field 자체는 바깥 여백이 없다.

### 마크업 예시

```html
<div class="ds-field">
  <label class="ds-label" for="cf-name">이름</label>
  <p class="ds-help">입력 시 필요한 정보를 입력해 주세요.</p>
  <input class="ds-input" id="cf-name" type="text" placeholder="이름을 입력해 주세요.">
</div>

<div class="ds-field">
  <label class="ds-label" for="cf-email">이메일<span class="req" aria-hidden="true">*</span></label>
  <input class="ds-input" id="cf-email" type="email" placeholder="name@example.com" required>
</div>

<div class="ds-field">
  <label class="ds-label" for="cf-a">안내</label>
  <input class="ds-input" id="cf-a" type="text" value="홍길동">
  <p class="ds-msg ds-msg--info">메시지를 입력해 주세요</p>
</div>
<div class="ds-field">
  <label class="ds-label" for="cf-b">성공</label>
  <input class="ds-input" id="cf-b" type="text" value="hong@example.com">
  <p class="ds-msg ds-msg--success">사용할 수 있는 이메일이에요</p>
</div>
<div class="ds-field is-error">
  <label class="ds-label" for="cf-c">오류</label>
  <input class="ds-input" id="cf-c" type="tel" value="010-12">
  <p class="ds-msg ds-msg--danger">연락처 형식이 올바르지 않아요</p>
</div>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-field` | `gap` | `--krds-gap-3` | 8px | `gap/3` |
| `.ds-field` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-label` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-label` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-label` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-label` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-label .req` | `color` | `--krds-text-danger` | #bd2c0f / #f7afa1 | `color/text/danger` |
| `.ds-help` | `font-size` | `--krds-font-size-label-xs` | 13px | `font-size/label/xsmall` |
| `.ds-help` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-help` | `color` | `--krds-text-subtle` | #464c53 / #cdd1d5 | `color/text/subtle` |
| `.ds-msg` | `gap` | `--krds-gap-2` | 4px | `gap/2` |
| `.ds-msg` | `font-size` | `--krds-font-size-label-xs` | 13px | `font-size/label/xsmall` |
| `.ds-msg` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-msg::before` | `width` | `--krds-msg-icon-size` | 16px | — |
| `.ds-msg::before` | `height` | `--krds-msg-icon-size` | 16px | — |
| `.ds-msg::before` | `margin-top` | `--krds-padding-1` | 2px | `padding/1` |
| `.ds-msg::before` | `background` | `--krds-msg-icon-glyph` | 13.3333px | — |
| `.ds-msg--info` | `color` | `--krds-text-information` | #096ab3 / #9ed2fa | `color/text/information` |
| `.ds-msg--info` | `--ico` | `--krds-icon-msg-info` | SVG 아이콘 | — |
| `.ds-msg--success` | `color` | `--krds-text-success` | #267337 / #a9dab4 | `color/text/success` |
| `.ds-msg--success` | `--ico` | `--krds-icon-msg-success` | SVG 아이콘 | — |
| `.ds-msg--danger` | `color` | `--krds-text-danger` | #bd2c0f / #f7afa1 | `color/text/danger` |
| `.ds-msg--danger` | `--ico` | `--krds-icon-msg-danger` | SVG 아이콘 | — |
| `.ds-field.is-error .ds-input` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-field.is-error .ds-input` | `border` | `--krds-border-width-medium` | 2px | `border-width/static-medium` |
| `.ds-field.is-error .ds-input` | `border` | `--krds-input-border-error` | #de3412 | `color/input/border-error` |

### CSS

```css
.ds-field {
  display:flex;
  flex-direction:column;
  gap:var(--krds-gap-3);
  min-width:0;
  font-family:var(--krds-font-family);
}
.ds-label {
  font-size:var(--krds-font-size-label-sm);
  font-weight:var(--krds-font-weight-regular);
  line-height:var(--krds-line-height-body);
  color:var(--krds-text-basic);
}
.ds-label .req {
  color:var(--krds-text-danger);
  margin-left:2px;
}
.ds-help {
  font-size:var(--krds-font-size-label-xs);
  line-height:var(--krds-line-height-body);
  color:var(--krds-text-subtle);
}
.ds-msg {
  display:flex;
  align-items:flex-start;
  gap:var(--krds-gap-2);
  font-size:var(--krds-font-size-label-xs);
  line-height:var(--krds-line-height-body);
}
.ds-msg::before {
  content:"";
  flex:none;
  width:var(--krds-msg-icon-size);
  height:var(--krds-msg-icon-size);
  margin-top:var(--krds-padding-1);
  background:var(--ico) center/var(--krds-msg-icon-glyph) no-repeat;
}
.ds-msg--info {
  color:var(--krds-text-information);
  --ico:var(--krds-icon-msg-info);
}
.ds-msg--success {
  color:var(--krds-text-success);
  --ico:var(--krds-icon-msg-success);
}
.ds-msg--danger {
  color:var(--krds-text-danger);
  --ico:var(--krds-icon-msg-danger);
}
.ds-field.is-error .ds-input {
  padding:0 calc(var(--krds-padding-6) - 1px);
  border:var(--krds-border-width-medium) solid var(--krds-input-border-error);
}
```

## Select · Input

KRDS 셀렉트 박스. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 6종(기본·포커스·완료·오류·비활성·보기). 한 줄 입력과 여러 줄 입력(textarea)도 같은 박스 스타일을 씁니다.

클래스: `.ds-input`, `.ds-select`, `.ds-options`, `.ds-option`, `.ds-select-text`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md)

KRDS Figma 원본: [Select 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=288-26188), [Select 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=5173-4612)

### 사용 규칙

- 셀렉트는 `<div class="ds-select"><select class="ds-input">` 로 감싼다. 화살표는 `ds-select` 가 그리고, 글자색을 따라 다크 모드에서도 보인다. 크기는 래퍼와 select 양쪽에 `--md`/`--sm` 을 붙인다.
- 기본 높이 56(Large), `--md` 48, `--sm` 40. 플레이스홀더는 `<option value="" disabled selected>` 로 만들고 `required` 를 두면 회색으로 보인다.
- 포커스는 파란 2px 테두리, 오류는 빨간 2px 테두리(바깥 `ds-field` 에 `is-error`), 비활성은 회색 면. 직접 만들지 않는다.
- `ds-input--view` 는 값을 보여 주기만 하는 읽기 전용 상태. 비활성과 면 색은 같고 글자가 더 진하다.
- 열림 목록(`ds-options`)은 네이티브 `<select>` 의 팝업이 아니라 직접 만드는 목록의 모양이다. 옵션 하나가 `ds-option`, 선택된 항목은 `aria-selected="true"` 로 표시하고 앞에 체크가 붙는다.
- `.ds-select-text` 는 박스 없는 텍스트형. 제목 옆 필터처럼 쓰고, 열림 동작은 직접 구현한다.
- 단독으로 쓸 때는 `aria-label` 을 달고, 가능하면 Field 로 감싸 라벨을 보여 준다.

### 마크업 예시

```html
<div class="ds-select"><select class="ds-input" aria-label="Large" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>
<div class="ds-select ds-select--md"><select class="ds-input ds-input--md" aria-label="Medium" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>
<div class="ds-select ds-select--sm"><select class="ds-input ds-input--sm" aria-label="Small" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>

<div class="ds-field"><label class="ds-label" for="ci-1">기본</label><div class="ds-select"><select class="ds-input" id="ci-1" required><option value="" selected disabled>선택해주세요.</option><option>옵션 1</option></select></div></div>
<div class="ds-field"><label class="ds-label" for="ci-2">완료</label><div class="ds-select"><select class="ds-input" id="ci-2"><option selected>옵션 1</option><option>옵션 2</option></select></div><p class="ds-msg ds-msg--success">선택이 완료되었어요</p></div>
<div class="ds-field is-error"><label class="ds-label" for="ci-3">오류</label><div class="ds-select"><select class="ds-input" id="ci-3" required><option value="" selected disabled>선택해주세요.</option><option>옵션 1</option></select></div><p class="ds-msg ds-msg--danger">필수 항목입니다</p></div>
<div class="ds-field"><label class="ds-label" for="ci-4">비활성</label><div class="ds-select"><select class="ds-input" id="ci-4" disabled><option>선택해주세요.</option></select></div></div>
<div class="ds-field"><label class="ds-label" for="ci-5">보기(view)</label><div class="ds-select"><select class="ds-input ds-input--view" id="ci-5" disabled><option>옵션 1</option></select></div></div>

<ul class="ds-options" role="listbox" aria-label="옵션 목록">
  <li class="ds-option" role="option">옵션</li>
  <li class="ds-option" role="option">옵션 (호버해 보세요)</li>
  <li class="ds-option" role="option" aria-selected="true">옵션 (선택됨)</li>
  <li class="ds-option" role="option">옵션</li>
</ul>

<button class="ds-select-text ds-select-text--xl" type="button" aria-haspopup="listbox">레이블</button>
<button class="ds-select-text" type="button" aria-haspopup="listbox">레이블</button>
<button class="ds-select-text ds-select-text--sm" type="button" aria-haspopup="listbox">레이블</button>

<input class="ds-input" type="text" placeholder="내용을 입력해 주세요." aria-label="텍스트">
<input class="ds-input" type="text" value="수정할 수 없어요." disabled aria-label="비활성 입력">
<textarea class="ds-input" placeholder="내용을 입력해 주세요." aria-label="여러 줄 입력"></textarea>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-input:focus-visible` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-input:focus-visible` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |
| `.ds-input` | `height` | `--krds-size-height-8` | 56px | `size-height/8` |
| `.ds-input` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-input` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-input` | `border` | `--krds-input-border` | #58616a / #8a949e | `color/input/border` |
| `.ds-input` | `border-radius` | `--krds-radius-medium3` | 8px | `radius/medium3` |
| `.ds-input` | `background-color` | `--krds-input-surface` | #ffffff / #1e2124 | `color/input/surface` |
| `.ds-input` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-input` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-input` | `font-size` | `--krds-font-size-label-lg` | 19px | `font-size/label/large` |
| `.ds-input` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-input` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-input--md` | `height` | `--krds-size-height-7` | 48px | `size-height/7` |
| `.ds-input--md` | `border-radius` | `--krds-radius-medium2` | 6px | `radius/medium2` |
| `.ds-input--md` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-input--sm` | `height` | `--krds-size-height-6` | 40px | `size-height/6` |
| `.ds-input--sm` | `border-radius` | `--krds-radius-medium1` | 6px | `radius/medium1` |
| `.ds-input--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `textarea.ds-input` | `padding` | `--krds-padding-5` | 12px | `padding/5` |
| `textarea.ds-input` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-input::placeholder` | `color` | `--krds-text-disabled` | #8a949e / #58616a | `color/text/disabled` |
| `.ds-input:focus` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-input:focus` | `border` | `--krds-border-width-medium` | 2px | `border-width/static-medium` |
| `.ds-input:focus` | `border` | `--krds-input-border-active` | #256ef4 | `color/input/border-active` |
| `textarea.ds-input:focus` | `padding` | `--krds-padding-5` | 12px | `padding/5` |
| `textarea.ds-input:focus` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-input:disabled` | `background-color` | `--krds-input-surface-disabled` | #cdd1d5 / #131416 | `color/input/surface-disabled` |
| `.ds-input:disabled` | `border-color` | `--krds-input-border-disabled` | #b1b8be / #464c53 | `color/input/border-disabled` |
| `.ds-input:disabled` | `color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |
| `.ds-input:disabled::placeholder` | `color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |
| `.ds-field.is-error .ds-input` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-field.is-error .ds-input` | `border` | `--krds-border-width-medium` | 2px | `border-width/static-medium` |
| `.ds-field.is-error .ds-input` | `border` | `--krds-input-border-error` | #de3412 | `color/input/border-error` |
| `.ds-select>select.ds-input` | `padding-right` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-select>select.ds-input` | `padding-right` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select>select.ds-input` | `padding-right` | `--krds-gap-3` | 8px | `gap/3` |
| `.ds-select>select.ds-input:focus` | `padding-right` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-select>select.ds-input:focus` | `padding-right` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select>select.ds-input:focus` | `padding-right` | `--krds-gap-3` | 8px | `gap/3` |
| `.ds-select>select.ds-input:invalid` | `color` | `--krds-text-disabled` | #8a949e / #58616a | `color/text/disabled` |
| `.ds-select>select.ds-input option` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-select>select.ds-input option` | `background` | `--krds-surface-white-subtler` | #ffffff / #1e2124 | `color/surface/white-subtler` |
| `.ds-select::after` | `right` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-select::after` | `width` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select::after` | `height` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select::after` | `background-color` | `--krds-icon-gray` | #33363d / #f4f5f6 | `color/icon/gray` |
| `.ds-select::after` | `-webkit-mask` | `--krds-icon-arrow-down` | SVG 아이콘 | — |
| `.ds-select::after` | `mask` | `--krds-icon-arrow-down` | SVG 아이콘 | — |
| `.ds-select--md::after` | `width` | `--krds-icon-size-md` | 20px | — |
| `.ds-select--md::after` | `height` | `--krds-icon-size-md` | 20px | — |
| `.ds-select--sm::after` | `width` | `--krds-icon-size-sm` | 16px | — |
| `.ds-select--sm::after` | `height` | `--krds-icon-size-sm` | 16px | — |
| `.ds-input--view` | `background-color` | `--krds-input-surface-disabled` | #cdd1d5 / #131416 | `color/input/surface-disabled` |
| `.ds-input--view` | `border-color` | `--krds-input-border-disabled` | #b1b8be / #464c53 | `color/input/border-disabled` |
| `.ds-input--view` | `color` | `--krds-text-subtle` | #464c53 / #cdd1d5 | `color/text/subtle` |
| `.ds-options` | `padding` | `--krds-padding-3` | 8px | `padding/3` |
| `.ds-options` | `background` | `--krds-surface-white-subtler` | #ffffff / #1e2124 | `color/surface/white-subtler` |
| `.ds-options` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-options` | `border` | `--krds-border-gray-light` | #cdd1d5 / #33363d | `color/border/gray-light` |
| `.ds-options` | `border-radius` | `--krds-radius-medium4` | 8px | `radius/medium4` |
| `.ds-options` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-option` | `gap` | `--krds-gap-3` | 8px | `gap/3` |
| `.ds-option` | `padding` | `--krds-padding-4` | 10px | `padding/4` |
| `.ds-option` | `padding` | `--krds-padding-3` | 8px | `padding/3` |
| `.ds-option` | `border-radius` | `--krds-radius-medium2` | 6px | `radius/medium2` |
| `.ds-option` | `background` | `--krds-action-secondary` | #ffffff00 / #00000000 | `color/action/secondary` |
| `.ds-option` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-option` | `font-size` | `--krds-font-size-label-lg` | 19px | `font-size/label/large` |
| `.ds-option` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-option:hover` | `background` | `--krds-action-secondary-hover` | #eef2f7 / #091f25 | `color/action/secondary-hover` |
| `.ds-option:active` | `background` | `--krds-action-secondary-pressed` | #d6e0eb / #0e3139 | `color/action/secondary-pressed` |
| `.ds-option[aria-selected="true"]` | `background` | `--krds-action-secondary-selected` | #eef2f7 / #091f25 | `color/action/secondary-selected` |
| `.ds-option[aria-selected="true"]` | `color` | `--krds-text-secondary` | #052b57 / #abd8e3 | `color/text/secondary` |
| `.ds-option[aria-selected="true"]::before` | `width` | `--krds-option-check-lg` | 20px | — |
| `.ds-option[aria-selected="true"]::before` | `height` | `--krds-option-check-lg` | 20px | — |
| `.ds-option[aria-selected="true"]::before` | `-webkit-mask` | `--krds-icon-option-check` | SVG 아이콘 | — |
| `.ds-option[aria-selected="true"]::before` | `mask` | `--krds-icon-option-check` | SVG 아이콘 | — |
| `.ds-options--md .ds-option` | `padding` | `--krds-padding-4` | 10px | `padding/4` |
| `.ds-options--md .ds-option` | `padding` | `--krds-padding-3` | 8px | `padding/3` |
| `.ds-options--md .ds-option` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-options--md .ds-option[aria-selected="true"]::before` | `width` | `--krds-option-check-md` | 16px | — |
| `.ds-options--md .ds-option[aria-selected="true"]::before` | `height` | `--krds-option-check-md` | 16px | — |
| `.ds-options--sm .ds-option` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-options--sm .ds-option[aria-selected="true"]::before` | `width` | `--krds-option-check-sm` | 12px | — |
| `.ds-options--sm .ds-option[aria-selected="true"]::before` | `height` | `--krds-option-check-sm` | 12px | — |
| `.ds-select-text` | `gap` | `--krds-gap-1` | 2px | `gap/1` |
| `.ds-select-text` | `padding` | `--krds-padding-2` | 4px | `padding/2` |
| `.ds-select-text` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-select-text` | `border` | `--krds-border-transparency` | #00000000 / #ffffff40 | `color/border/transparency` |
| `.ds-select-text` | `border-radius` | `--krds-radius-small2` | 4px | `radius/small2` |
| `.ds-select-text` | `background` | `--krds-action-secondary` | #ffffff00 / #00000000 | `color/action/secondary` |
| `.ds-select-text` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-select-text` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-select-text` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-select-text` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-select-text::after` | `width` | `--krds-icon-size-md` | 20px | — |
| `.ds-select-text::after` | `height` | `--krds-icon-size-md` | 20px | — |
| `.ds-select-text::after` | `background-color` | `--krds-icon-gray` | #33363d / #f4f5f6 | `color/icon/gray` |
| `.ds-select-text::after` | `-webkit-mask` | `--krds-icon-arrow-down` | SVG 아이콘 | — |
| `.ds-select-text::after` | `mask` | `--krds-icon-arrow-down` | SVG 아이콘 | — |
| `.ds-select-text--xl` | `font-size` | `--krds-font-size-heading-md` | 24px | `font-size/heading/medium` |
| `.ds-select-text--xl` | `font-weight` | `--krds-font-weight-bold` | 700 | `typo/font-weight/bold` |
| `.ds-select-text--xl::after` | `width` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select-text--xl::after` | `height` | `--krds-icon-size-lg` | 24px | — |
| `.ds-select-text--sm` | `padding` | `--krds-padding-1` | 2px | `padding/1` |
| `.ds-select-text--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-select-text--sm::after` | `width` | `--krds-icon-size-sm` | 16px | — |
| `.ds-select-text--sm::after` | `height` | `--krds-icon-size-sm` | 16px | — |
| `.ds-select-text:hover` | `background` | `--krds-action-secondary-hover` | #eef2f7 / #091f25 | `color/action/secondary-hover` |
| `.ds-select-text:active` | `background` | `--krds-action-secondary-pressed` | #d6e0eb / #0e3139 | `color/action/secondary-pressed` |

### CSS

```css
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
.ds-input {
  width:100%;
  height:var(--krds-size-height-8);
  padding:0 var(--krds-padding-6);
  border:var(--krds-border-width-regular) solid var(--krds-input-border);
  border-radius:var(--krds-radius-medium3);
  background-color:var(--krds-input-surface);
  color:var(--krds-text-basic);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-lg);
  line-height:var(--krds-line-height-body);
  font-weight:var(--krds-font-weight-regular);
}
.ds-input--md {
  height:var(--krds-size-height-7);
  border-radius:var(--krds-radius-medium2);
  font-size:var(--krds-font-size-label-md);
}
.ds-input--sm {
  height:var(--krds-size-height-6);
  border-radius:var(--krds-radius-medium1);
  font-size:var(--krds-font-size-label-sm);
}
textarea.ds-input {
  height:auto;
  min-height:112px;
  padding:var(--krds-padding-5) var(--krds-padding-6);
  resize:vertical;
}
.ds-input::placeholder {
  color:var(--krds-text-disabled);
}
.ds-input:focus {
  padding:0 calc(var(--krds-padding-6) - 1px);
  border:var(--krds-border-width-medium) solid var(--krds-input-border-active);
  outline:none;
}
textarea.ds-input:focus {
  padding:calc(var(--krds-padding-5) - 1px) calc(var(--krds-padding-6) - 1px);
}
.ds-input:disabled {
  background-color:var(--krds-input-surface-disabled);
  border-color:var(--krds-input-border-disabled);
  color:var(--krds-text-disabled-on);
  cursor:not-allowed;
}
.ds-input:disabled::placeholder {
  color:var(--krds-text-disabled-on);
}
.ds-field.is-error .ds-input {
  padding:0 calc(var(--krds-padding-6) - 1px);
  border:var(--krds-border-width-medium) solid var(--krds-input-border-error);
}
.ds-select {
  position:relative;
  display:block;
}
.ds-select>select.ds-input {
  appearance:none;
  -webkit-appearance:none;
  padding-right:calc(var(--krds-padding-6) + var(--krds-icon-size-lg) + var(--krds-gap-3));
  cursor:pointer;
  text-overflow:ellipsis;
}
.ds-select>select.ds-input:focus {
  padding-right:calc(var(--krds-padding-6) + var(--krds-icon-size-lg) + var(--krds-gap-3) - 1px);
}
.ds-select>select.ds-input:disabled {
  cursor:not-allowed;
}
.ds-select>select.ds-input:invalid {
  color:var(--krds-text-disabled);
}
.ds-select>select.ds-input option {
  color:var(--krds-text-basic);
  background:var(--krds-surface-white-subtler);
}
.ds-select::after {
  content:"";
  position:absolute;
  top:50%;
  right:var(--krds-padding-6);
  width:var(--krds-icon-size-lg);
  height:var(--krds-icon-size-lg);
  transform:translateY(-50%);
  pointer-events:none;
  background-color:var(--krds-icon-gray);
  -webkit-mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat;
  mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat;
}
.ds-select--md::after {
  width:var(--krds-icon-size-md);
  height:var(--krds-icon-size-md);
}
.ds-select--sm::after {
  width:var(--krds-icon-size-sm);
  height:var(--krds-icon-size-sm);
}
.ds-input--view {
  background-color:var(--krds-input-surface-disabled);
  border-color:var(--krds-input-border-disabled);
  color:var(--krds-text-subtle);
  pointer-events:none;
}
.ds-options {
  list-style:none;
  margin:0;
  padding:var(--krds-padding-3);
  display:flex;
  flex-direction:column;
  background:var(--krds-surface-white-subtler);
  border:var(--krds-border-width-regular) solid var(--krds-border-gray-light);
  border-radius:var(--krds-radius-medium4);
  font-family:var(--krds-font-family);
}
.ds-option {
  display:flex;
  align-items:center;
  gap:var(--krds-gap-3);
  padding:var(--krds-padding-4) var(--krds-padding-3);
  border-radius:var(--krds-radius-medium2);
  background:var(--krds-action-secondary);
  color:var(--krds-text-basic);
  font-size:var(--krds-font-size-label-lg);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
}
.ds-option:hover {
  background:var(--krds-action-secondary-hover);
}
.ds-option:active {
  background:var(--krds-action-secondary-pressed);
}
.ds-option[aria-selected="true"] {
  background:var(--krds-action-secondary-selected);
  color:var(--krds-text-secondary);
}
.ds-option[aria-selected="true"]::before {
  content:"";
  flex:none;
  width:var(--krds-option-check-lg);
  height:var(--krds-option-check-lg);
  background-color:currentColor;
  -webkit-mask:var(--krds-icon-option-check) center/100% 100% no-repeat;
  mask:var(--krds-icon-option-check) center/100% 100% no-repeat;
}
.ds-options--md .ds-option {
  padding:var(--krds-padding-4) var(--krds-padding-3);
  font-size:var(--krds-font-size-label-md);
}
.ds-options--md .ds-option[aria-selected="true"]::before {
  width:var(--krds-option-check-md);
  height:var(--krds-option-check-md);
}
.ds-options--sm .ds-option {
  font-size:var(--krds-font-size-label-sm);
}
.ds-options--sm .ds-option[aria-selected="true"]::before {
  width:var(--krds-option-check-sm);
  height:var(--krds-option-check-sm);
}
.ds-select-text {
  display:inline-flex;
  align-items:center;
  gap:var(--krds-gap-1);
  padding:0 var(--krds-padding-2);
  border:var(--krds-border-width-regular) solid var(--krds-border-transparency);
  border-radius:var(--krds-radius-small2);
  background:var(--krds-action-secondary);
  color:var(--krds-text-basic);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-md);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
}
.ds-select-text::after {
  content:"";
  flex:none;
  width:var(--krds-icon-size-md);
  height:var(--krds-icon-size-md);
  background-color:var(--krds-icon-gray);
  -webkit-mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat;
  mask:var(--krds-icon-arrow-down) center/100% 100% no-repeat;
}
.ds-select-text--xl {
  font-size:var(--krds-font-size-heading-md);
  font-weight:var(--krds-font-weight-bold);
}
.ds-select-text--xl::after {
  width:var(--krds-icon-size-lg);
  height:var(--krds-icon-size-lg);
}
.ds-select-text--sm {
  padding:0 var(--krds-padding-1);
  font-size:var(--krds-font-size-label-sm);
}
.ds-select-text--sm::after {
  width:var(--krds-icon-size-sm);
  height:var(--krds-icon-size-sm);
}
.ds-select-text:hover {
  background:var(--krds-action-secondary-hover);
}
.ds-select-text:active {
  background:var(--krds-action-secondary-pressed);
}
```

## Checkbox · Radio

KRDS 체크박스와 라디오 버튼. 크기 2종(Large 24 · Medium 20), 선택 상태(체크박스는 중간 상태 포함), 비활성, 도움말 글, 목록, 정렬형이 있습니다.

클래스: `.ds-choice`, `.ds-choice-group`, `.ds-sorting`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md)

KRDS Figma 원본: [Checkbox 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=4853-4682), [Radio button 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=313-27157), [Radio button 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=4864-161729), [Radio button 구성요소](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=4864-162333)

### 사용 규칙

- 선택지 하나의 구조는 `label.ds-choice` > `input` + `span.ds-choice__box` + `span.ds-choice__label`(안에 `ds-choice__text`, 선택적으로 `ds-choice__hint`). 입력 요소는 시각적으로 숨겨지고 박스가 대신 그려진다. 순서를 바꾸지 않는다.
- 라디오는 `ds-choice--radio` 를 더한다. 선택되면 흰 바탕에 파란 테두리와 가운데 점, 체크박스는 파란 면에 흰 체크.
- 중간 상태는 HTML 속성이 아니라 스크립트로 켠다: `input.indeterminate = true`. 이 페이지는 데모를 위해 불러올 때 켜 둔다.
- 비활성은 `disabled` 속성으로만 만든다. 선택된 비활성도 `checked disabled` 로 만든다.
- 라디오는 같은 `name` 으로 묶고 묶음에 `role="radiogroup"` 과 `aria-label`(또는 `fieldset` + `legend`)을 단다. 약관처럼 더 볼 내용이 있으면 줄 끝에 `<span class="more">›</span>`.
- 도움말 글(`ds-choice__hint`)은 필요할 때만 쓴다. 글이 없으면 박스 위아래 3px 여백이 줄 높이를 맞춘다.
- 정렬형(`ds-sorting`)은 목록을 정렬하는 라디오이다. 일반 폼 선택에는 쓰지 않는다.

### 마크업 예시

```html
<div class="ds-choice-group">
  <label class="ds-choice"><input type="checkbox"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스</span></span></label>
  <label class="ds-choice"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (선택)</span></span></label>
  <label class="ds-choice"><input type="checkbox" class="demo-indet"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (중간)</span></span></label>
  <label class="ds-choice"><input type="checkbox" disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (비활성)</span></span></label>
  <label class="ds-choice"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스</span><span class="ds-choice__hint">부가적인 설명이 들어갑니다.</span></span></label>
</div>

<div class="ds-choice-group" role="radiogroup" aria-label="참여 경로">
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-a"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-a" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (선택)</span><span class="ds-choice__hint">부가적인 설명이 들어갑니다.</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-b" disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (비활성)</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-c" checked disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (비활성, 선택)</span></span></label>
</div>

<div class="ds-choice-group ds-choice-group--md">
  <label class="ds-choice ds-choice--md"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 Medium</span></span></label>
  <label class="ds-choice ds-choice--radio ds-choice--md"><input type="radio" name="cc-d" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 Medium</span></span></label>
</div>

<div class="ds-choice-group ds-choice-group--row" role="radiogroup" aria-label="가로형">
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">전혀</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">가끔</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">자주</span></span></label>
</div>

<label class="ds-sorting"><input type="radio" name="cc-s" checked>최신순</label>
<label class="ds-sorting"><input type="radio" name="cc-s">인기순</label>
<label class="ds-sorting"><input type="radio" name="cc-s">이름순</label>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-choice-group` | `gap` | `--krds-gap-7` | 24px | `gap/7` |
| `.ds-choice-group--md` | `gap` | `--krds-gap-6` | 20px | `gap/6` |
| `.ds-choice-group--row` | `gap` | `--krds-gap-7` | 24px | `gap/7` |
| `.ds-choice` | `gap` | `--krds-gap-3` | 8px | `gap/3` |
| `.ds-choice` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-choice>input` | `width` | `--krds-size-height-4` | 24px | `size-height/4` |
| `.ds-choice>input` | `height` | `--krds-size-height-4` | 24px | `size-height/4` |
| `.ds-choice--radio .ds-choice__box` | `border-color` | `--krds-element-gray-dark` | #58616a / #8a949e | `color/element/gray-dark` |
| `.ds-choice--radio .ds-choice__box` | `border-radius` | `--krds-radius-max` | 1000px | `radius/max` |
| `.ds-choice--md .ds-choice__box` | `width` | `--krds-size-height-3` | 20px | `size-height/3` |
| `.ds-choice--md .ds-choice__box` | `height` | `--krds-size-height-3` | 20px | `size-height/3` |
| `.ds-choice--md .ds-choice__box` | `border-radius` | `--krds-radius-small1` | 4px | `radius/small1` |
| `.ds-choice--radio.ds-choice--md .ds-choice__box` | `border-radius` | `--krds-radius-max` | 1000px | `radius/max` |
| `.ds-choice--md .ds-choice__text` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-choice--md .ds-choice__hint` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-choice>input:checked+.ds-choice__box, .ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box` | `background` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-choice>input:checked+.ds-choice__box, .ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box` | `border-color` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-choice>input:checked+.ds-choice__box::after` | `width` | `--krds-check-size-lg` | 16px | — |
| `.ds-choice>input:checked+.ds-choice__box::after` | `height` | `--krds-check-size-lg` | 16px | — |
| `.ds-choice>input:checked+.ds-choice__box::after` | `background-color` | `--krds-text-inverse-static` | #ffffff | `color/text/inverse-static` |
| `.ds-choice>input:checked+.ds-choice__box::after` | `-webkit-mask` | `--krds-icon-check-lg` | SVG 아이콘 | — |
| `.ds-choice>input:checked+.ds-choice__box::after` | `mask` | `--krds-icon-check-lg` | SVG 아이콘 | — |
| `.ds-choice--md>input:checked+.ds-choice__box::after` | `width` | `--krds-check-size-md` | 12px | — |
| `.ds-choice--md>input:checked+.ds-choice__box::after` | `height` | `--krds-check-size-md` | 12px | — |
| `.ds-choice--md>input:checked+.ds-choice__box::after` | `-webkit-mask-image` | `--krds-icon-check-md` | SVG 아이콘 | — |
| `.ds-choice--md>input:checked+.ds-choice__box::after` | `mask-image` | `--krds-icon-check-md` | SVG 아이콘 | — |
| `.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `width` | `--krds-dash-width-lg` | 14px | — |
| `.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `height` | `--krds-dash-height-lg` | 2px | — |
| `.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `border-radius` | `--krds-dash-height-lg` | 2px | — |
| `.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `background` | `--krds-text-inverse-static` | #ffffff | `color/text/inverse-static` |
| `.ds-choice--md>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `width` | `--krds-dash-width-md` | 11.6px | — |
| `.ds-choice--md>input[type="checkbox"]:indeterminate+.ds-choice__box::after` | `height` | `--krds-dash-height-md` | 1.6px | — |
| `.ds-choice--radio>input:checked+.ds-choice__box` | `background` | `--krds-element-inverse` | #ffffff / #131416 | `color/element/inverse` |
| `.ds-choice--radio>input:checked+.ds-choice__box` | `border-color` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-choice--radio>input:checked+.ds-choice__box` | `border-width` | `--krds-radio-ring-lg` | 1.6px | — |
| `.ds-choice--radio>input:checked+.ds-choice__box::after` | `width` | `--krds-radio-dot-lg` | 12px | — |
| `.ds-choice--radio>input:checked+.ds-choice__box::after` | `height` | `--krds-radio-dot-lg` | 12px | — |
| `.ds-choice--radio>input:checked+.ds-choice__box::after` | `border-radius` | `--krds-radius-max` | 1000px | `radius/max` |
| `.ds-choice--radio>input:checked+.ds-choice__box::after` | `background` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box` | `border-width` | `--krds-radio-ring-md` | 1.4px | — |
| `.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box::after` | `width` | `--krds-radio-dot-md` | 10px | — |
| `.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box::after` | `height` | `--krds-radio-dot-md` | 10px | — |
| `.ds-choice>input:disabled+.ds-choice__box` | `background` | `--krds-element-disabled-light` | #cdd1d5 / #33363d | `color/element/disabled-light` |
| `.ds-choice>input:disabled+.ds-choice__box` | `border-color` | `--krds-border-disabled` | #b1b8be / #464c53 | `color/border/disabled` |
| `.ds-choice--radio>input:disabled+.ds-choice__box` | `border-color` | `--krds-element-disabled-dark` | #8a949e / #58616a | `color/element/disabled-dark` |
| `.ds-choice>input:disabled:checked+.ds-choice__box::after` | `background-color` | `--krds-element-disabled-dark` | #8a949e / #58616a | `color/element/disabled-dark` |
| `.ds-choice--radio>input:disabled:checked+.ds-choice__box::after` | `background` | `--krds-element-disabled-dark` | #8a949e / #58616a | `color/element/disabled-dark` |
| `.ds-choice>input[type="checkbox"]:disabled:indeterminate+.ds-choice__box::after` | `background` | `--krds-element-disabled-dark` | #8a949e / #58616a | `color/element/disabled-dark` |
| `.ds-choice:has(>input:disabled) .ds-choice__text, .ds-choice:has(>input:disabled) .ds-choice__hint` | `color` | `--krds-text-disabled` | #8a949e / #58616a | `color/text/disabled` |
| `.ds-choice>input:focus-visible+.ds-choice__box` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-choice>input:focus-visible+.ds-choice__box` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |
| `.ds-choice .more` | `color` | `--krds-text-subtle` | #464c53 / #cdd1d5 | `color/text/subtle` |
| `.ds-sorting` | `padding` | `--krds-padding-2` | 4px | `padding/2` |
| `.ds-sorting` | `gap` | `--krds-gap-1` | 2px | `gap/1` |
| `.ds-sorting` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-sorting` | `border` | `--krds-border-transparency` | #00000000 / #ffffff40 | `color/border/transparency` |
| `.ds-sorting` | `border-radius` | `--krds-radius-small2` | 4px | `radius/small2` |
| `.ds-sorting` | `background` | `--krds-action-secondary` | #ffffff00 / #00000000 | `color/action/secondary` |
| `.ds-sorting` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-sorting` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-sorting` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-sorting` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-sorting:hover` | `background` | `--krds-action-secondary-hover` | #eef2f7 / #091f25 | `color/action/secondary-hover` |
| `.ds-sorting:active` | `background` | `--krds-action-secondary-pressed` | #d6e0eb / #0e3139 | `color/action/secondary-pressed` |
| `.ds-sorting:has(>input:checked)` | `background` | `--krds-action-secondary-selected` | #eef2f7 / #091f25 | `color/action/secondary-selected` |
| `.ds-sorting--sm` | `padding` | `--krds-padding-1` | 2px | `padding/1` |
| `.ds-sorting--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-sorting:has(>input:focus-visible)` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-sorting:has(>input:focus-visible)` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |

### CSS

```css
.ds-choice-group {
  display:flex;
  flex-direction:column;
  gap:var(--krds-gap-7);
}
.ds-choice-group--md {
  gap:var(--krds-gap-6);
}
.ds-choice-group--row {
  flex-direction:row;
  flex-wrap:wrap;
  gap:var(--krds-gap-7);
}
.ds-choice {
  position:relative;
  display:flex;
  align-items:flex-start;
  gap:var(--krds-gap-3);
  font-family:var(--krds-font-family);
  cursor:pointer;
}
.ds-choice>input {
  position:absolute;
  opacity:0;
  width:var(--krds-size-height-4);
  height:var(--krds-size-height-4);
  margin:0;
  cursor:inherit;
}
.ds-choice--radio .ds-choice__box {
  border-color:var(--krds-element-gray-dark);
  border-radius:var(--krds-radius-max);
}
.ds-choice--md .ds-choice__box {
  width:var(--krds-size-height-3);
  height:var(--krds-size-height-3);
  border-radius:var(--krds-radius-small1);
}
.ds-choice--radio.ds-choice--md .ds-choice__box {
  border-radius:var(--krds-radius-max);
}
.ds-choice--md .ds-choice__text {
  font-size:var(--krds-font-size-label-md);
}
.ds-choice--md .ds-choice__hint {
  font-size:var(--krds-font-size-label-sm);
}
.ds-choice>input:checked+.ds-choice__box,.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box {
  background:var(--krds-element-primary);
  border-color:var(--krds-element-primary);
}
.ds-choice>input:checked+.ds-choice__box::after {
  content:"";
  width:var(--krds-check-size-lg);
  height:var(--krds-check-size-lg);
  background-color:var(--krds-text-inverse-static);
  -webkit-mask:var(--krds-icon-check-lg) center/100% 100% no-repeat;
  mask:var(--krds-icon-check-lg) center/100% 100% no-repeat;
}
.ds-choice--md>input:checked+.ds-choice__box::after {
  width:var(--krds-check-size-md);
  height:var(--krds-check-size-md);
  -webkit-mask-image:var(--krds-icon-check-md);
  mask-image:var(--krds-icon-check-md);
}
.ds-choice>input[type="checkbox"]:indeterminate+.ds-choice__box::after {
  content:"";
  width:var(--krds-dash-width-lg);
  height:var(--krds-dash-height-lg);
  border-radius:var(--krds-dash-height-lg);
  background:var(--krds-text-inverse-static);
}
.ds-choice--md>input[type="checkbox"]:indeterminate+.ds-choice__box::after {
  width:var(--krds-dash-width-md);
  height:var(--krds-dash-height-md);
}
.ds-choice--radio>input:checked+.ds-choice__box {
  background:var(--krds-element-inverse);
  border-color:var(--krds-element-primary);
  border-width:var(--krds-radio-ring-lg);
}
.ds-choice--radio>input:checked+.ds-choice__box::after {
  content:"";
  width:var(--krds-radio-dot-lg);
  height:var(--krds-radio-dot-lg);
  border-radius:var(--krds-radius-max);
  background:var(--krds-element-primary);
  -webkit-mask:none;
  mask:none;
}
.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box {
  border-width:var(--krds-radio-ring-md);
}
.ds-choice--radio.ds-choice--md>input:checked+.ds-choice__box::after {
  width:var(--krds-radio-dot-md);
  height:var(--krds-radio-dot-md);
}
.ds-choice:has(>input:disabled) {
  cursor:not-allowed;
}
.ds-choice>input:disabled+.ds-choice__box {
  background:var(--krds-element-disabled-light);
  border-color:var(--krds-border-disabled);
}
.ds-choice--radio>input:disabled+.ds-choice__box {
  border-color:var(--krds-element-disabled-dark);
}
.ds-choice>input:disabled:checked+.ds-choice__box::after {
  background-color:var(--krds-element-disabled-dark);
}
.ds-choice--radio>input:disabled:checked+.ds-choice__box::after {
  background:var(--krds-element-disabled-dark);
}
.ds-choice>input[type="checkbox"]:disabled:indeterminate+.ds-choice__box::after {
  background:var(--krds-element-disabled-dark);
}
.ds-choice:has(>input:disabled) .ds-choice__text,.ds-choice:has(>input:disabled) .ds-choice__hint {
  color:var(--krds-text-disabled);
}
.ds-choice>input:focus-visible+.ds-choice__box {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
.ds-choice .more {
  margin-left:auto;
  color:var(--krds-text-subtle);
}
.ds-sorting {
  display:inline-flex;
  align-items:center;
  padding:0 var(--krds-padding-2);
  gap:var(--krds-gap-1);
  border:var(--krds-border-width-regular) solid var(--krds-border-transparency);
  border-radius:var(--krds-radius-small2);
  background:var(--krds-action-secondary);
  color:var(--krds-text-basic);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-md);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
  position:relative;
}
.ds-sorting>input {
  position:absolute;
  opacity:0;
  inset:0;
  margin:0;
  cursor:pointer;
}
.ds-sorting:hover {
  background:var(--krds-action-secondary-hover);
}
.ds-sorting:active {
  background:var(--krds-action-secondary-pressed);
}
.ds-sorting:has(>input:checked) {
  background:var(--krds-action-secondary-selected);
  text-decoration:underline;
}
.ds-sorting--sm {
  padding:0 var(--krds-padding-1);
  font-size:var(--krds-font-size-label-sm);
}
.ds-sorting:has(>input:focus-visible) {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
```

## Chip

KRDS 칩. 하나만 고르는 싱글 칩과 여러 개를 고르는 멀티 칩이 있습니다. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 3종(기본 · 선택 · 비활성). 선택 상태는 `aria-pressed` 로 나타냅니다.

클래스: `.ds-chip`

이 컴포넌트를 쓰는 템플릿: [List](templates/list.md)

KRDS Figma 원본: [Chip 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=5117-25700), [Chip 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=5117-25728)

### 사용 규칙

- 선택 상태는 `aria-pressed="true"` / `"false"` 로만 바꾼다. 선택용 클래스를 따로 만들지 않는다.
- 싱글 칩은 한 번에 하나만 고르는 필터에, 멀티 칩은 여러 개를 고르는 조건에 쓴다. 멀티 칩은 `ds-chip--multi` 를 더한다.
- 크기는 기본 Large(56), `--md`(48), `--sm`(40). 높이를 직접 지정하지 않는다.
- 비활성은 `disabled` 속성으로만 만든다.
- 칩 줄이 길어지면 가로 스크롤을 허용하고 칩은 줄어들지 않게 둔다 (List 템플릿 참고).

### 마크업 예시

```html
<button class="ds-chip" type="button" aria-pressed="false">싱글칩</button>
<button class="ds-chip" type="button" aria-pressed="true">싱글칩</button>
<button class="ds-chip" type="button" disabled>싱글칩</button>

<button class="ds-chip ds-chip--multi" type="button" aria-pressed="false">멀티칩</button>
<button class="ds-chip ds-chip--multi" type="button" aria-pressed="true">멀티칩</button>
<button class="ds-chip ds-chip--multi" type="button" disabled>멀티칩</button>

<button class="ds-chip" type="button" aria-pressed="false">Large</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">Medium</button>
<button class="ds-chip ds-chip--sm" type="button" aria-pressed="false">Small</button>

<button class="ds-chip ds-chip--md" type="button" aria-pressed="true">전체</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">디자인</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">개발</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">기획</button>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-chip:focus-visible` | `outline` | `--krds-border-focus` | #256ef4 | `color/element/primary` |
| `.ds-chip:focus-visible` | `outline-offset` | `--krds-focus-ring-offset` | 2px | — |
| `.ds-chip` | `gap` | `--krds-gap-2` | 4px | `gap/2` |
| `.ds-chip` | `height` | `--krds-size-height-8` | 56px | `size-height/8` |
| `.ds-chip` | `padding` | `--krds-padding-6` | 16px | `padding/6` |
| `.ds-chip` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-chip` | `border` | `--krds-border-gray` | #b1b8be / #464c53 | `color/border/gray` |
| `.ds-chip` | `border-radius` | `--krds-radius-medium3` | 8px | `radius/medium3` |
| `.ds-chip` | `background` | `--krds-action-white` | #ffffff / #000000 | `color/action/white` |
| `.ds-chip` | `color` | `--krds-text-basic` | #1e2124 / #f4f5f6 | `color/text/basic` |
| `.ds-chip` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-chip` | `font-size` | `--krds-font-size-label-lg` | 19px | `font-size/label/large` |
| `.ds-chip` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-chip` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-chip--md` | `height` | `--krds-size-height-7` | 48px | `size-height/7` |
| `.ds-chip--md` | `padding` | `--krds-padding-5` | 12px | `padding/5` |
| `.ds-chip--md` | `border-radius` | `--krds-radius-medium2` | 6px | `radius/medium2` |
| `.ds-chip--md` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-chip--sm` | `height` | `--krds-size-height-6` | 40px | `size-height/6` |
| `.ds-chip--sm` | `padding` | `--krds-padding-4` | 10px | `padding/4` |
| `.ds-chip--sm` | `border-radius` | `--krds-radius-medium1` | 6px | `radius/medium1` |
| `.ds-chip--sm` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-chip[aria-pressed="true"]` | `background` | `--krds-action-primary-selected` | #ecf2fe / #020f27 | `color/action/primary-selected` |
| `.ds-chip[aria-pressed="true"]` | `border-color` | `--krds-border-primary` | #256ef4 | `color/border/primary` |
| `.ds-chip[aria-pressed="true"]` | `color` | `--krds-text-primary` | #0b50d0 / #b1cefb | `color/text/primary` |
| `.ds-chip:disabled` | `background` | `--krds-action-disabled` | #cdd1d5 / #33363d | `color/action/disabled` |
| `.ds-chip:disabled` | `border-color` | `--krds-border-disabled` | #b1b8be / #464c53 | `color/border/disabled` |
| `.ds-chip:disabled` | `color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |
| `.ds-chip--multi::before` | `width` | `--krds-chip-check-size` | 20px | — |
| `.ds-chip--multi::before` | `height` | `--krds-chip-check-size` | 20px | — |
| `.ds-chip--multi::before` | `background-color` | `--krds-element-disabled-dark` | #8a949e / #58616a | `color/element/disabled-dark` |
| `.ds-chip--multi::before` | `-webkit-mask` | `--krds-icon-chip-check` | SVG 아이콘 | — |
| `.ds-chip--multi::before` | `mask` | `--krds-icon-chip-check` | SVG 아이콘 | — |
| `.ds-chip--multi[aria-pressed="true"]::before` | `background-color` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-chip--multi:disabled::before` | `background-color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |
| `.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before` | `width` | `--krds-chip-check-size` | 20px | — |
| `.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before` | `height` | `--krds-chip-check-size` | 20px | — |
| `.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before` | `background-color` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before` | `-webkit-mask` | `--krds-icon-chip-check` | SVG 아이콘 | — |
| `.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before` | `mask` | `--krds-icon-chip-check` | SVG 아이콘 | — |

### CSS

```css
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
.ds-chip {
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:var(--krds-gap-2);
  height:var(--krds-size-height-8);
  padding:0 var(--krds-padding-6);
  border:var(--krds-border-width-regular) solid var(--krds-border-gray);
  border-radius:var(--krds-radius-medium3);
  background:var(--krds-action-white);
  color:var(--krds-text-basic);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-lg);
  font-weight:var(--krds-font-weight-regular);
  line-height:var(--krds-line-height-body);
  cursor:pointer;
  white-space:nowrap;
  overflow:clip;
}
.ds-chip--md {
  height:var(--krds-size-height-7);
  padding:0 var(--krds-padding-5);
  border-radius:var(--krds-radius-medium2);
  font-size:var(--krds-font-size-label-md);
}
.ds-chip--sm {
  height:var(--krds-size-height-6);
  padding:0 var(--krds-padding-4);
  border-radius:var(--krds-radius-medium1);
  font-size:var(--krds-font-size-label-sm);
}
.ds-chip[aria-pressed="true"] {
  background:var(--krds-action-primary-selected);
  border-color:var(--krds-border-primary);
  color:var(--krds-text-primary);
}
.ds-chip:disabled {
  background:var(--krds-action-disabled);
  border-color:var(--krds-border-disabled);
  color:var(--krds-text-disabled-on);
  cursor:not-allowed;
}
.ds-chip--multi::before {
  content:"";
  flex:none;
  width:var(--krds-chip-check-size);
  height:var(--krds-chip-check-size);
  background-color:var(--krds-element-disabled-dark);
  -webkit-mask:var(--krds-icon-chip-check) center/100% 100% no-repeat;
  mask:var(--krds-icon-chip-check) center/100% 100% no-repeat;
}
.ds-chip--multi[aria-pressed="true"]::before {
  background-color:var(--krds-element-primary);
}
.ds-chip--multi:disabled::before {
  background-color:var(--krds-text-disabled-on);
}
.ds-chip:not(.ds-chip--multi)[aria-pressed="true"]::before {
  content:"";
  flex:none;
  width:var(--krds-chip-check-size);
  height:var(--krds-chip-check-size);
  background-color:var(--krds-element-primary);
  -webkit-mask:var(--krds-icon-chip-check) center/100% 100% no-repeat;
  mask:var(--krds-icon-chip-check) center/100% 100% no-repeat;
}
.ds-chip:focus-visible {
  outline:2px solid var(--krds-border-focus);
  outline-offset:var(--krds-focus-ring-offset);
}
```

## Badge

KRDS 배지. 유형 3종(윤곽 · 채움 · 연한 채움) × 색 8종(primary · secondary · tertiary · point · danger · warning · success · info) × 크기 2종(Large 32 · Medium 24). info 색에는 비활성이 있습니다.

클래스: `.ds-badge`

이 컴포넌트를 쓰는 템플릿: 아직 없음

KRDS Figma 원본: [Badge 컴포넌트](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=361-47998), [Badge 가이드](https://www.figma.com/design/Qb3UO8uvuJI4KYBYYfdBZE/?node-id=5153-116416)

### 사용 규칙

- 유형은 `ds-badge--outline`, `ds-badge--solid`, `ds-badge--pastel` 중 하나를 반드시 붙인다. 색은 기본(primary)이거나 `--secondary|tertiary|point|danger|warning|success|info`.
- 의미가 같은 상태에는 항상 같은 색을 쓴다. 색만으로 뜻을 전하지 말고 글자도 함께 적는다.
- 노란색(warning) 채움 배지는 밝은 면이라 글자가 어두운 고정색(`text/static`)이다. 다른 채움 배지는 흰 글자이다.
- 클릭되지 않는 표시용이다. 눌러야 하면 Chip 이나 Button 을 쓴다.
- 숫자 배지(Badge__number)와 점 배지(Badge__dot)는 아직 만들지 않았다.

### 마크업 예시

```html
<div class="demo-badges">
<span class="ds-badge ds-badge--outline">Primary</span><span class="ds-badge ds-badge--outline ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--outline ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--outline ds-badge--point">Point</span><span class="ds-badge ds-badge--outline ds-badge--danger">Danger</span><span class="ds-badge ds-badge--outline ds-badge--warning">Warning</span><span class="ds-badge ds-badge--outline ds-badge--success">Success</span><span class="ds-badge ds-badge--outline ds-badge--info">Info</span>
<span class="ds-badge ds-badge--solid">Primary</span><span class="ds-badge ds-badge--solid ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--solid ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--solid ds-badge--point">Point</span><span class="ds-badge ds-badge--solid ds-badge--danger">Danger</span><span class="ds-badge ds-badge--solid ds-badge--warning">Warning</span><span class="ds-badge ds-badge--solid ds-badge--success">Success</span><span class="ds-badge ds-badge--solid ds-badge--info">Info</span>
<span class="ds-badge ds-badge--pastel">Primary</span><span class="ds-badge ds-badge--pastel ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--pastel ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--pastel ds-badge--point">Point</span><span class="ds-badge ds-badge--pastel ds-badge--danger">Danger</span><span class="ds-badge ds-badge--pastel ds-badge--warning">Warning</span><span class="ds-badge ds-badge--pastel ds-badge--success">Success</span><span class="ds-badge ds-badge--pastel ds-badge--info">Info</span>
</div>

<span class="ds-badge ds-badge--solid">Large</span>
<span class="ds-badge ds-badge--solid ds-badge--md">Medium</span>

<span class="ds-badge ds-badge--solid ds-badge--disabled">Disabled</span>
<span class="ds-badge ds-badge--solid ds-badge--md ds-badge--disabled">Disabled</span>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-badge` | `height` | `--krds-badge-height-lg` | 32px | `size-height/5` |
| `.ds-badge` | `padding` | `--krds-badge-padding` | 8px | `padding/3` |
| `.ds-badge` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-badge` | `border-radius` | `--krds-radius-small2` | 4px | `radius/small2` |
| `.ds-badge` | `font-family` | `--krds-font-family` | Pretendard … | `typo/font/type` |
| `.ds-badge` | `font-size` | `--krds-font-size-label-md` | 17px | `font-size/label/medium` |
| `.ds-badge` | `font-weight` | `--krds-font-weight-regular` | 400 | `typo/font-weight/regular` |
| `.ds-badge` | `line-height` | `--krds-line-height-body` | 1.5 | `label/* lineHeight` |
| `.ds-badge` | `--b-fill` | `--krds-element-primary` | #256ef4 | `color/element/primary` |
| `.ds-badge` | `--b-pastel` | `--krds-element-primary-lighter` | #ecf2fe / #020f27 | `color/element/primary-lighter` |
| `.ds-badge` | `--b-text` | `--krds-text-primary` | #0b50d0 / #b1cefb | `color/text/primary` |
| `.ds-badge` | `--b-line` | `--krds-border-primary` | #256ef4 | `color/border/primary` |
| `.ds-badge--md` | `height` | `--krds-badge-height-md` | 24px | `size-height/4` |
| `.ds-badge--md` | `font-size` | `--krds-font-size-label-sm` | 15px | `font-size/label/small` |
| `.ds-badge--secondary` | `--b-fill` | `--krds-element-secondary` | #063a74 / #1f687a | `color/element/secondary` |
| `.ds-badge--secondary` | `--b-pastel` | `--krds-element-secondary-lighter` | #eef2f7 / #091f25 | `color/element/secondary-lighter` |
| `.ds-badge--secondary` | `--b-text` | `--krds-text-secondary` | #052b57 / #abd8e3 | `color/text/secondary` |
| `.ds-badge--secondary` | `--b-line` | `--krds-element-secondary` | #063a74 / #1f687a | `color/element/secondary` |
| `.ds-badge--tertiary` | `--b-fill` | `--krds-element-gray` | #6d7882 | `color/element/gray` |
| `.ds-badge--tertiary` | `--b-pastel` | `--krds-element-gray-light` | #e6e8ea / #1e2124 | `color/element/gray-light` |
| `.ds-badge--tertiary` | `--b-text` | `--krds-text-subtle` | #464c53 / #cdd1d5 | `color/text/subtle` |
| `.ds-badge--tertiary` | `--b-line` | `--krds-element-gray-dark` | #58616a / #8a949e | `color/element/gray-dark` |
| `.ds-badge--point` | `--b-fill` | `--krds-element-point` | #d63d4a | `color/element/point` |
| `.ds-badge--point` | `--b-pastel` | `--krds-element-point-lighter` | #fbeff0 / #21080a | `color/element/point-lighter` |
| `.ds-badge--point` | `--b-text` | `--krds-text-point` | #ab2b36 / #ebadb2 | `color/text/point` |
| `.ds-badge--point` | `--b-line` | `--krds-element-point` | #d63d4a | `color/element/point` |
| `.ds-badge--danger` | `--b-fill` | `--krds-element-danger` | #de3412 | `color/element/danger` |
| `.ds-badge--danger` | `--b-pastel` | `--krds-element-danger-lighter` | #fdefec / #260903 | `color/element/danger-lighter` |
| `.ds-badge--danger` | `--b-text` | `--krds-text-danger` | #bd2c0f / #f7afa1 | `color/text/danger` |
| `.ds-badge--danger` | `--b-line` | `--krds-element-danger` | #de3412 | `color/element/danger` |
| `.ds-badge--warning` | `--b-fill` | `--krds-element-warning` | #ffb114 | `color/element/warning` |
| `.ds-badge--warning` | `--b-pastel` | `--krds-element-warning-lighter` | #fff3db / #241800 | `color/element/warning-lighter` |
| `.ds-badge--warning` | `--b-text` | `--krds-text-warning` | #8a5c00 / #ffc95c | `color/text/warning` |
| `.ds-badge--warning` | `--b-line` | `--krds-border-warning` | #9e6a00 | `color/border/warning` |
| `.ds-badge--success` | `--b-fill` | `--krds-element-success` | #228738 | `color/element/success` |
| `.ds-badge--success` | `--b-pastel` | `--krds-element-success-lighter` | #eaf6ec / #0e2012 | `color/element/success-lighter` |
| `.ds-badge--success` | `--b-text` | `--krds-text-success` | #267337 / #a9dab4 | `color/text/success` |
| `.ds-badge--success` | `--b-line` | `--krds-element-success` | #228738 | `color/element/success` |
| `.ds-badge--info` | `--b-fill` | `--krds-element-information` | #0b78cb | `color/element/information` |
| `.ds-badge--info` | `--b-pastel` | `--krds-element-information-lighter` | #e7f4fe / #021a2c | `color/element/information-lighter` |
| `.ds-badge--info` | `--b-text` | `--krds-text-information` | #096ab3 / #9ed2fa | `color/text/information` |
| `.ds-badge--info` | `--b-line` | `--krds-element-information` | #0b78cb | `color/element/information` |
| `.ds-badge--solid` | `color` | `--krds-text-inverse-static` | #ffffff | `color/text/inverse-static` |
| `.ds-badge--solid.ds-badge--warning` | `color` | `--krds-text-static` | #1e2124 | `color/text/static` |
| `.ds-badge--disabled` | `background` | `--krds-element-disabled-light` | #cdd1d5 / #33363d | `color/element/disabled-light` |
| `.ds-badge--disabled` | `color` | `--krds-text-disabled-on` | #6d7882 | `color/text/disabled-on` |

### CSS

```css
.ds-badge {
  display:inline-flex;
  align-items:center;
  justify-content:center;
  box-sizing:border-box;
  height:var(--krds-badge-height-lg);
  padding:0 var(--krds-badge-padding);
  border:var(--krds-border-width-regular) solid transparent;
  border-radius:var(--krds-radius-small2);
  font-family:var(--krds-font-family);
  font-size:var(--krds-font-size-label-md);
  font-weight:var(--krds-font-weight-regular);
  line-height:var(--krds-line-height-body);
  white-space:nowrap;
  --b-fill:var(--krds-element-primary);
  --b-pastel:var(--krds-element-primary-lighter);
  --b-text:var(--krds-text-primary);
  --b-line:var(--krds-border-primary);
}
.ds-badge--md {
  height:var(--krds-badge-height-md);
  font-size:var(--krds-font-size-label-sm);
}
.ds-badge--secondary {
  --b-fill:var(--krds-element-secondary);
  --b-pastel:var(--krds-element-secondary-lighter);
  --b-text:var(--krds-text-secondary);
  --b-line:var(--krds-element-secondary);
}
.ds-badge--tertiary {
  --b-fill:var(--krds-element-gray);
  --b-pastel:var(--krds-element-gray-light);
  --b-text:var(--krds-text-subtle);
  --b-line:var(--krds-element-gray-dark);
}
.ds-badge--point {
  --b-fill:var(--krds-element-point);
  --b-pastel:var(--krds-element-point-lighter);
  --b-text:var(--krds-text-point);
  --b-line:var(--krds-element-point);
}
.ds-badge--danger {
  --b-fill:var(--krds-element-danger);
  --b-pastel:var(--krds-element-danger-lighter);
  --b-text:var(--krds-text-danger);
  --b-line:var(--krds-element-danger);
}
.ds-badge--warning {
  --b-fill:var(--krds-element-warning);
  --b-pastel:var(--krds-element-warning-lighter);
  --b-text:var(--krds-text-warning);
  --b-line:var(--krds-border-warning);
}
.ds-badge--success {
  --b-fill:var(--krds-element-success);
  --b-pastel:var(--krds-element-success-lighter);
  --b-text:var(--krds-text-success);
  --b-line:var(--krds-element-success);
}
.ds-badge--info {
  --b-fill:var(--krds-element-information);
  --b-pastel:var(--krds-element-information-lighter);
  --b-text:var(--krds-text-information);
  --b-line:var(--krds-element-information);
}
.ds-badge--outline {
  background:transparent;
  color:var(--b-text);
  border-color:var(--b-line);
}
.ds-badge--solid {
  background:var(--b-fill);
  color:var(--krds-text-inverse-static);
}
.ds-badge--solid.ds-badge--warning {
  color:var(--krds-text-static);
}
.ds-badge--pastel {
  background:var(--b-pastel);
  color:var(--b-text);
}
.ds-badge--disabled {
  background:var(--krds-element-disabled-light);
  color:var(--krds-text-disabled-on);
  border-color:transparent;
}
```

## Card

내용을 묶는 면. KRDS 에 Card 컴포넌트가 없어 Color System 의 면·테두리 색과 간격·모서리 숫자로 구성했습니다.

클래스: `.ds-card`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md), [List](templates/list.md)

### 사용 규칙

- 카드 안의 간격은 카드를 쓰는 레이아웃이 정한다.
- 카드 안에 카드를 겹치지 않는다. 나눌 때는 Divider 나 간격을 쓴다.
- 카드 전체가 링크라면 `<a class="ds-card">` 처럼 쓰고 포커스 링을 지우지 않는다 (List 템플릿 참고).
- 이 컴포넌트는 KRDS Figma 에서 읽은 값이 아니다. KRDS 에 Card 가 없어서 직접 정한 구성이다.

### 마크업 예시

```html
<div class="ds-card">
  <p><strong>카드 제목</strong></p>
  <p class="ds-help">카드 안쪽 여백은 24px(padding/8), 모서리는 8px 입니다.</p>
</div>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-card` | `background` | `--krds-surface-white` | #ffffff / #000000 | `color/surface/white` |
| `.ds-card` | `border` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-card` | `border` | `--krds-border-gray-light` | #cdd1d5 / #33363d | `color/border/gray-light` |
| `.ds-card` | `border-radius` | `--krds-radius-medium4` | 8px | `radius/medium4` |
| `.ds-card` | `padding` | `--krds-padding-8` | 24px | `padding/8` |

### CSS

```css
.ds-card {
  background:var(--krds-surface-white);
  border:var(--krds-border-width-regular) solid var(--krds-border-gray-light);
  border-radius:var(--krds-radius-medium4);
  padding:var(--krds-padding-8);
}
```

## Divider

내용을 나누는 얇은 선. 가로(기본)와 세로가 있습니다. 색은 Color System 의 divider/gray-light 입니다.

클래스: `.ds-divider`

이 컴포넌트를 쓰는 템플릿: [Form](templates/form.md), [Form Grid](templates/form-grid.md)

### 사용 규칙

- 선만으로 구분이 필요 없다면 간격으로 나눈다.
- 세로 구분선은 부모가 Flex 일 때만 높이가 맞는다 (`align-self: stretch`).
- `<hr>` 요소를 쓴다. 의미 없는 장식이면 `aria-hidden="true"` 를 붙여도 된다.
- 이 컴포넌트는 KRDS Figma 에서 읽은 값이 아니다. 색은 Color System, 두께는 KRDS 의 border-width 이다.

### 마크업 예시

```html
<p>위 내용</p>
<hr class="ds-divider">
<p>아래 내용</p>

<div style="display:flex">  <!-- 부모는 Flex 여야 한다 -->
  <span>왼쪽</span>
  <hr class="ds-divider ds-divider--v">
  <span>오른쪽</span>
</div>
```

### 디자인 토큰

| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |
| --- | --- | --- | --- | --- |
| `.ds-divider` | `border-top` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-divider` | `border-top` | `--krds-divider-gray-light` | #cdd1d5 / #33363d | `color/divider/gray-light` |
| `.ds-divider--v` | `border-left` | `--krds-border-width-regular` | 1px | `border-width/static-regular` |
| `.ds-divider--v` | `border-left` | `--krds-divider-gray-light` | #cdd1d5 / #33363d | `color/divider/gray-light` |

### CSS

```css
.ds-divider {
  border:0;
  border-top:var(--krds-border-width-regular) solid var(--krds-divider-gray-light);
  margin:0;
}
.ds-divider--v {
  border:0;
  border-left:var(--krds-border-width-regular) solid var(--krds-divider-gray-light);
  align-self:stretch;
}
```
