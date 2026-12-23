# Form 템플릿 — Industrial DS

> 단일 컬럼 가입·신청 폼. 필드·약관·CTA의 수직 흐름

이 문서는 AI 코딩 도구(Claude Code 등)가 읽는 템플릿 규칙입니다. 사람이 보는 페이지는 같은 이름의 `.html` 입니다.

## 규칙 (반드시 지킬 것)

- 색·간격·반경·글자 크기는 `var(--ds-…)` 토큰으로만 쓴다. hex 색상값과 px 직접값을 새로 만들지 않는다.
- "사용된 토큰" 표에 없는 토큰이 필요하면 임의로 만들지 말고, 같은 역할의 토큰을 찾아 쓰고 사용자에게 알린다.
- "화면 구조" 표의 골격(카드 개수, 구분 방식, CTA 위치, 컬럼 수)은 요청이 따로 없으면 그대로 지킨다. 바꿔야 하면 먼저 사용자에게 묻는다.
- 입력 필드는 항상 라벨 → 입력 → 도움말 순서의 한 묶음으로 만들고, 필수 표시와 오류 상태를 함께 둔다.
- 버튼·입력창의 높이는 `--ds-control-*` 을 쓴다. 클릭 영역을 임의로 줄이지 않는다.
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

## 사용된 토큰

값은 라이트 / 다크 순서입니다.

| Token | Value | 사용처 |
| --- | --- | --- |
| `--ds-color-action-primary-bg` | #154cc5 / #5784e6 | Semantic/action.primary.bg — 주 버튼 배경 |
| `--ds-color-action-primary-bg-hover` | #123a92 / #84a2e5 | Semantic/action.primary.bg-hover — 주 버튼 hover |
| `--ds-color-action-primary-text` | #ffffff / #181b20 | Semantic/action.primary.text — 주 버튼 글자 |
| `--ds-color-bg-canvas` | #f7f7f8 / #181b20 | Semantic/bg.canvas — 화면 배경 |
| `--ds-color-bg-subtle` | #dbdde1 / #3e4855 | Semantic/bg.subtle — 약한 구분 면 |
| `--ds-color-bg-surface` | #ffffff / #2b323a | Semantic/bg.surface — 카드·패널 |
| `--ds-color-border-default` | #bec3cb / #3e4855 | Semantic/border.default — 기본 구분선 |
| `--ds-color-border-strong` | #64748b / #818ea1 | Semantic/border.strong — 입력창 테두리 |
| `--ds-color-status-danger-fg` | #841919 / #dd8484 | Semantic/status.danger.fg — 글자/아이콘 |
| `--ds-color-status-danger-solid` | #dc2626 / #da5757 | Semantic/status.danger.solid — 점·게이지 |
| `--ds-color-status-info-bg` | #f4f9fa / #052a33 | Semantic/status.info.bg — 배경 |
| `--ds-color-text-disabled` | #818ea1 / #64748b | Semantic/text.disabled — 비활성 |
| `--ds-color-text-primary` | #181b20 / #f7f7f8 | Semantic/text.primary — 본문 |
| `--ds-color-text-secondary` | #515e70 / #bec3cb | Semantic/text.secondary — 보조 글자 |
| `--ds-control-lg` | 48px | Control/lg — 컨트롤 높이 |
| `--ds-control-md` | 40px | Control/md — 컨트롤 높이 |
| `--ds-control-sm` | 32px | Control/sm — 컨트롤 높이 |
| `--ds-font-sans` | Pretendard, … (ds.json type.sans) | Font/Family/Sans |
| `--ds-font-size-base` | 16px | Font/Size/base |
| `--ds-font-size-sm` | 14px | Font/Size/sm |
| `--ds-font-size-xl` | 23px | Font/Size/xl |
| `--ds-font-size-xs` | 12px | Font/Size/xs |
| `--ds-font-weight-bold` | 700 | Font/Weight/bold |
| `--ds-font-weight-medium` | 500 | Font/Weight/medium |
| `--ds-line-body` | 1.5 | Font/Line height/Body |
| `--ds-line-heading` | 1.25 | Font/Line height/Heading |
| `--ds-radius-lg` | 8px | Radius/lg |
| `--ds-radius-md` | 4px | Radius/md |
| `--ds-space-card-padding` | 24px | Layout/Card Padding — 카드 안쪽 여백 |
| `--ds-space-component-gap-md` | 16px | Layout/Gap/Component Gap-md — 컴포넌트 사이, 좌우 여백 |
| `--ds-space-component-gap-sm` | 12px | Layout/Gap/Component Gap-sm — 필드와 필드 사이 |
| `--ds-space-component-gap-xs` | 8px | Layout/Gap/Component Gap-xs — 아주 가까운 요소 사이 |
| `--ds-space-section-gap` | 40px | Layout/Gap/Section Gap — 페이지 단위 구역 사이 |
| `--ds-space-stack-group-gap` | 24px | Layout/Gap/Stack Group Gap — 그룹(카드·섹션) 사이 |
| `--ds-space-text-gap` | 6px | Layout/Gap/Text Gap — 라벨·입력·도움말 사이 |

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
  --ds-control-lg:48px;
  --ds-control-md:40px;
  --ds-control-sm:32px;
  --ds-font-sans:Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', system-ui, sans-serif;
  --ds-font-size-base:16px;
  --ds-font-size-sm:14px;
  --ds-font-size-xl:23px;
  --ds-font-size-xs:12px;
  --ds-font-weight-bold:700;
  --ds-font-weight-medium:500;
  --ds-line-body:1.5;
  --ds-line-heading:1.25;
  --ds-radius-lg:8px;
  --ds-radius-md:4px;
  --ds-space-card-padding:24px;
  --ds-space-component-gap-md:16px;
  --ds-space-component-gap-sm:12px;
  --ds-space-component-gap-xs:8px;
  --ds-space-section-gap:40px;
  --ds-space-stack-group-gap:24px;
  --ds-space-text-gap:6px;
  --ds-color-action-primary-bg:#154cc5;
  --ds-color-action-primary-bg-hover:#123a92;
  --ds-color-action-primary-text:#ffffff;
  --ds-color-bg-canvas:#f7f7f8;
  --ds-color-bg-subtle:#dbdde1;
  --ds-color-bg-surface:#ffffff;
  --ds-color-border-default:#bec3cb;
  --ds-color-border-strong:#64748b;
  --ds-color-status-danger-fg:#841919;
  --ds-color-status-danger-solid:#dc2626;
  --ds-color-status-info-bg:#f4f9fa;
  --ds-color-text-disabled:#818ea1;
  --ds-color-text-primary:#181b20;
  --ds-color-text-secondary:#515e70;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --ds-color-action-primary-bg:#5784e6;
    --ds-color-action-primary-bg-hover:#84a2e5;
    --ds-color-action-primary-text:#181b20;
    --ds-color-bg-canvas:#181b20;
    --ds-color-bg-subtle:#3e4855;
    --ds-color-bg-surface:#2b323a;
    --ds-color-border-default:#3e4855;
    --ds-color-border-strong:#818ea1;
    --ds-color-status-danger-fg:#dd8484;
    --ds-color-status-danger-solid:#da5757;
    --ds-color-status-info-bg:#052a33;
    --ds-color-text-disabled:#64748b;
    --ds-color-text-primary:#f7f7f8;
    --ds-color-text-secondary:#bec3cb;
    color-scheme:dark;
  }
}
[data-theme="dark"]{
  --ds-color-action-primary-bg:#5784e6;
  --ds-color-action-primary-bg-hover:#84a2e5;
  --ds-color-action-primary-text:#181b20;
  --ds-color-bg-canvas:#181b20;
  --ds-color-bg-subtle:#3e4855;
  --ds-color-bg-surface:#2b323a;
  --ds-color-border-default:#3e4855;
  --ds-color-border-strong:#818ea1;
  --ds-color-status-danger-fg:#dd8484;
  --ds-color-status-danger-solid:#da5757;
  --ds-color-status-info-bg:#052a33;
  --ds-color-text-disabled:#64748b;
  --ds-color-text-primary:#f7f7f8;
  --ds-color-text-secondary:#bec3cb;
  color-scheme:dark;
}

/* 2. 공통 컴포넌트 */
*,*::before,*::after{box-sizing:border-box}
.ds-root{font-family:var(--ds-font-sans);font-size:var(--ds-font-size-base);line-height:var(--ds-line-body);color:var(--ds-color-text-primary);background:var(--ds-color-bg-canvas);-webkit-font-smoothing:antialiased}
.ds-root h1,.ds-root h2,.ds-root h3,.ds-root p{margin:0}
.ds-card{background:var(--ds-color-bg-surface);border:1px solid var(--ds-color-border-default);border-radius:var(--ds-radius-lg);padding:var(--ds-space-card-padding)}
.ds-divider{border:0;border-top:1px solid var(--ds-color-border-default);margin:0}
.ds-btn{display:inline-flex;align-items:center;justify-content:center;gap:var(--ds-space-component-gap-xs);height:var(--ds-control-md);padding:0 var(--ds-space-component-gap-md);border:1px solid transparent;border-radius:var(--ds-radius-md);font:inherit;font-weight:var(--ds-font-weight-medium);cursor:pointer;text-decoration:none;transition:background-color .12s}
.ds-btn--lg{height:var(--ds-control-lg)}
.ds-btn--block{display:flex;width:100%}
.ds-btn--primary{background:var(--ds-color-action-primary-bg);color:var(--ds-color-action-primary-text)}
.ds-btn--primary:hover{background:var(--ds-color-action-primary-bg-hover)}
.ds-btn:disabled{background:var(--ds-color-bg-subtle);color:var(--ds-color-text-disabled);border-color:transparent;cursor:not-allowed}
.ds-btn:focus-visible,.ds-input:focus-visible,.ds-chip:focus-visible{outline:2px solid var(--ds-color-action-primary-bg);outline-offset:2px}
.ds-field{display:flex;flex-direction:column;gap:var(--ds-space-text-gap);min-width:0}
.ds-label{font-size:var(--ds-font-size-sm);font-weight:var(--ds-font-weight-medium);color:var(--ds-color-text-primary)}
.ds-label .req{color:var(--ds-color-status-danger-fg);margin-left:2px}
.ds-input{width:100%;height:var(--ds-control-md);padding:0 var(--ds-space-component-gap-sm);border:1px solid var(--ds-color-border-strong);border-radius:var(--ds-radius-md);background:var(--ds-color-bg-surface);color:var(--ds-color-text-primary);font:inherit}
textarea.ds-input{height:auto;min-height:96px;padding:var(--ds-space-component-gap-sm);resize:vertical}
select.ds-input{appearance:none;padding-right:36px;background-image:linear-gradient(45deg,transparent 50%,var(--ds-color-text-secondary) 50%),linear-gradient(135deg,var(--ds-color-text-secondary) 50%,transparent 50%);background-position:calc(100% - 18px) 50%,calc(100% - 13px) 50%;background-size:5px 5px,5px 5px;background-repeat:no-repeat}
.ds-input::placeholder{color:var(--ds-color-text-disabled)}
.ds-input:focus{border-color:var(--ds-color-action-primary-bg);outline:none;box-shadow:0 0 0 3px var(--ds-color-status-info-bg)}
.ds-input:disabled{background:var(--ds-color-bg-subtle);color:var(--ds-color-text-disabled);cursor:not-allowed}
.ds-help{font-size:var(--ds-font-size-xs);color:var(--ds-color-text-secondary)}
.ds-field.is-error .ds-input{border-color:var(--ds-color-status-danger-solid)}
.ds-field.is-error .ds-help{color:var(--ds-color-status-danger-fg)}
.ds-choice{display:flex;align-items:center;gap:var(--ds-space-component-gap-xs);min-height:var(--ds-control-sm);font-size:var(--ds-font-size-sm);color:var(--ds-color-text-primary);cursor:pointer}
.ds-choice input{width:18px;height:18px;margin:0;accent-color:var(--ds-color-action-primary-bg)}
.ds-choice .more{margin-left:auto;color:var(--ds-color-text-secondary)}
.ds-choice-group{display:flex;flex-direction:column}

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
        <select class="ds-input" id="f-type" name="type" required>
          <option value="">선택해 주세요.</option>
          <option>개인</option>
          <option>기업</option>
        </select>
        <p class="ds-help">나중에 바꿀 수 있습니다.</p>
      </div>
    </div>
    <hr class="ds-divider">
    <div class="ds-choice-group">
      <label class="ds-choice"><input type="checkbox" id="f-all"> 약관 전체 동의</label>
      <label class="ds-choice"><input type="checkbox" class="f-term"> 서비스 이용약관 (필수)<span class="more" aria-hidden="true">›</span></label>
      <label class="ds-choice"><input type="checkbox" class="f-term"> 개인정보 수집 및 이용 (필수)<span class="more" aria-hidden="true">›</span></label>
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
      var h=f.querySelector('.ds-help');if(!h.dataset.o)h.dataset.o=h.textContent;h.textContent=bad?'필수 항목입니다.':h.dataset.o;if(bad)ok=false;});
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
