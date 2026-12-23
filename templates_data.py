"""
템플릿 데이터. 새 템플릿은 TEMPLATES 에 항목을 추가하고 `python3 build.py` 를 실행하면 됩니다.

문장 안의 {{space-text-gap}} 처럼 쓰면 build.py 가 ds.json 의 현재 값(예: 6px)으로 바꿉니다.
사용할 수 있는 이름: space-* , control-* , radius-* , font-size-*
"""

COMMON_RULES = [
    '색·간격·반경·글자 크기는 `var(--ds-…)` 토큰으로만 쓴다. hex 색상값과 px 직접값을 새로 만들지 않는다.',
    '"사용된 토큰" 표에 없는 토큰이 필요하면 임의로 만들지 말고, 같은 역할의 토큰을 찾아 쓰고 사용자에게 알린다.',
    '"화면 구조" 표의 골격(카드 개수, 구분 방식, CTA 위치, 컬럼 수)은 요청이 따로 없으면 그대로 지킨다. 바꿔야 하면 먼저 사용자에게 묻는다.',
    '입력 필드는 항상 라벨 → 입력 → 도움말 순서의 한 묶음으로 만들고, 필수 표시와 오류 상태를 함께 둔다.',
    '버튼·입력창의 높이는 `--ds-control-*` 을 쓴다. 클릭 영역을 임의로 줄이지 않는다.',
    '버튼·입력창·칩·배지 같은 공통 컴포넌트는 사이트 루트의 `components.md` 에 있는 마크업과 클래스를 그대로 쓰고, 새로 만들지 않는다.',
    '라이트/다크 모두에서 보여야 한다. 색은 시맨틱 토큰만 쓰면 자동으로 따라온다.',
    '화면에 쓰는 문구는 요청한 화면에 맞게 바꾸되, 구조와 클래스 이름은 유지한다.',
]

SELF_CHECK = [
    '코드에 hex 색상값(`#`로 시작하는 값)이 없다.',
    '코드의 모든 `var(--ds-…)` 가 "사용된 토큰" 표나 tokens.css 에 있다.',
    '"화면 구조" 표의 항목을 하나씩 대조했고, 다른 부분은 사용자에게 알렸다.',
    '모든 입력창에 라벨이 있고, 필수 항목에 표시가 있다.',
    '키보드 포커스가 보이고, 버튼·입력창 높이가 토큰 값이다.',
    '다크 테마(`data-theme="dark"`)에서도 글자가 읽힌다.',
]

FIGMA_COMMON = [
    'Figma MCP 의 use_figma 로 새 프레임을 만든다. 만들기 전에 /figma-use 지침을 먼저 읽는다.',
    '프레임은 데스크톱 1440 폭과 모바일 390 폭 두 개를 만든다. 요청에 없으면 둘 다 만든다.',
    '모든 프레임·그룹은 Auto Layout 으로 만든다. 간격과 안쪽 여백은 아래 값을 그대로 쓴다.',
    '가능하면 색·간격·반경을 Figma 변수로 연결한다. 변수가 없으면 값을 직접 넣되, 레이어 이름에 토큰 이름을 적는다.',
    '글꼴은 Pretendard 를 쓴다. 없으면 Inter 로 대체하고 사용자에게 알린다.',
    '만든 뒤 스크린샷으로 확인하고, "화면 구조" 표와 다른 부분이 있으면 고친다.',
]

COMING_SOON = [
    ('Dashboard', '사이드 메뉴 + 탭 + 테이블의 관리 화면'),
    ('Wizard', '진행 바와 단계별 질문 화면'),
    ('Chat', '말풍선과 메시지 입력창'),
]

# ---------------------------------------------------------------------------- Form
FORM = dict(
    id='form',
    name='Form',
    desc='단일 컬럼 가입·신청 폼. 필드·약관·CTA의 수직 흐름',
    intent=('한 줄로 읽히는 한 컬럼 폼. 각 필드는 "라벨 → 입력 → 도움말"의 짧은 텍스트 묶음이고, 묶음 안은 Text Gap({{space-text-gap}})으로 붙인다. '
            '필드끼리는 Component Gap-sm({{space-component-gap-sm}})으로 좁게, 약관과 CTA 같은 그룹은 Stack Group Gap({{space-stack-group-gap}})으로 떨어뜨린다. '
            '시선이 위에서 아래로만 흐르도록 CTA는 폼의 맨 아래에 하나만 둔다.'),
    structure=[
        ('카드 개수', 'single-card — 폼 전체를 카드 1개에 담는다. 카드 폭 최대 480px, 가운데 정렬.'),
        ('페이지 제목', 'card-header — 카드 맨 위에 h1 하나. 카드 밖에 따로 제목을 두지 않는다.'),
        ('필드 묶음', 'label → input → help 순서. 묶음 안 간격 {{space-text-gap}}(Text Gap), 필드 사이 {{space-component-gap-md}}(Component Gap-md).'),
        ('섹션 구분', '그룹(필드 영역 / 약관 영역 / CTA) 사이는 Stack Group Gap {{space-stack-group-gap}}. 약관 영역 위에는 가로 구분선 1개.'),
        ('1차 CTA', 'bottom-block — 카드 맨 아래 폭 100% 버튼 1개(높이 {{control-lg}}). 보조 버튼은 두지 않는다.'),
        ('컬럼 수', '1-column — 모바일에서도 같은 구조. 카드 좌우 여백만 줄어든다.'),
    ],
    states=['기본 — 비어 있는 입력', '포커스 — 입력창 테두리 강조', '오류 — 필수값이 비었을 때 입력창과 도움말이 위험색', '비활성 — 약관에 동의하기 전에는 CTA 사용 불가 (스크립트 예시 포함)'],
    markup='''<main class="f-page">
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
</main>''',
    css='''.f-page{min-height:100vh;display:flex;justify-content:center;align-items:flex-start;padding:var(--ds-space-section-gap) var(--ds-space-component-gap-md)}
.f-card{width:100%;max-width:480px;display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
.f-title{font-size:var(--ds-font-size-xl);line-height:var(--ds-line-heading);font-weight:var(--ds-font-weight-bold)}
.f-fields{display:flex;flex-direction:column;gap:var(--ds-space-component-gap-md)}''',
    script='''(function(){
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
})();''',
    figma=[
        '프레임 이름: "Form / Desktop 1440", "Form / Mobile 390". 배경은 bg.canvas, 카드는 bg.surface + 테두리 border.default.',
        '카드: 최대 폭 480, 안쪽 여백 {{space-card-padding}}, 모서리 {{radius-lg}}, 세로 Auto Layout, 자식 사이 간격 {{space-stack-group-gap}}. 프레임 가운데 정렬, 위 여백 {{space-section-gap}}.',
        '필드 묶음: 세로 Auto Layout, 간격 {{space-text-gap}}. 라벨(14, Medium) → 입력창(높이 {{control-md}}, 모서리 {{radius-md}}, 테두리 border.strong) → 도움말(12, text.secondary).',
        '필드 묶음끼리 간격 {{space-component-gap-md}}. 필수 표시(*)는 status.danger.fg.',
        '구분선 1개(border.default) → 체크박스 3줄(높이 {{control-sm}}) → CTA 버튼(폭 100%, 높이 {{control-lg}}, action.primary.bg, 글자 action.primary.text).',
        '모바일 프레임은 카드 좌우 여백만 {{space-component-gap-md}}로 줄이고 구조는 같게 둔다.',
    ],
)

# ---------------------------------------------------------------------------- Form Grid
FORM_GRID = dict(
    id='form-grid',
    name='Form Grid',
    desc='라벨·입력·도움말이 흐르는 입력 폼 화면. 좌측 폼 카드 + 우측 요약·결제 카드',
    intent=('각 폼 필드는 "라벨 → 입력 → 도움말"의 짧은 텍스트 그룹. 필드끼리는 Component Gap-sm({{space-component-gap-sm}})으로 좁게, 그룹 묶음은 Stack Group Gap({{space-stack-group-gap}})으로 분리. '
            '필드 안의 라벨/입력/도움말은 Text Gap({{space-text-gap}}). 입력은 왼쪽에서 끝내고, 요약과 CTA는 오른쪽 카드에 고정해서 스크롤 중에도 항상 보이게 한다.'),
    structure=[
        ('카드 개수', 'multi-card — 좌측 2개 FormCard(신청자 정보 · 사전 설문) + 우측 sidebar 요약 카드 1개.'),
        ('페이지 제목', 'none — 카드 바깥에 페이지 제목/설명 heading을 두지 않는다. 섹션 제목은 각 FormCard 내부 헤더로만 표현.'),
        ('섹션 구분', 'card-boundary + hr — FormCard끼리는 Stack Group Gap {{space-stack-group-gap}}. 요약 카드 안은 블록(항목/금액/약관) 사이를 가로 hr(border.default)로 구분, 블록 간격 Stack Group Gap.'),
        ('1차 CTA', 'sticky-bottom (sidebar) — 우측 요약 카드 하단의 "결제하기" Button, position:sticky.'),
        ('사이드바', 'right-sidebar (sticky) — 항목 정보 · 총 금액 · 약관 · CTA가 모두 우측 aside에 있다. 폭 320px 고정.'),
        ('컬럼 수', '2-column — minmax(0,1fr) 320px (좌 fluid / 우 320px 고정). 760px 이하에서는 1컬럼, 요약 카드가 아래로.'),
    ],
    states=['기본', '포커스 — 입력창 테두리 강조', '오류 — 필수값이 비었을 때 입력창과 도움말이 위험색', '금액 갱신 — 수량이 바뀌면 총 금액이 즉시 바뀐다 (스크립트 예시 포함)'],
    markup='''<main class="g-page">
  <div class="g-forms">
    <section class="ds-card g-card">
      <h2 class="g-card-title">신청자 정보</h2>
      <div class="g-fields">
        <div class="ds-field"><label class="ds-label" for="g-name">이름<span class="req" aria-hidden="true">*</span></label><input class="ds-input" id="g-name" type="text" placeholder="이름을 입력해 주세요."><p class="ds-help">실명을 입력해 주세요.</p></div>
        <div class="ds-field"><label class="ds-label" for="g-email">이메일<span class="req" aria-hidden="true">*</span></label><input class="ds-input" id="g-email" type="email" placeholder="name@example.com"><p class="ds-help">영수증을 보내 드립니다.</p></div>
        <div class="ds-field"><label class="ds-label" for="g-phone">연락처<span class="req" aria-hidden="true">*</span></label><input class="ds-input" id="g-phone" type="tel" placeholder="010-0000-0000"><p class="ds-help">하이픈(-)을 포함해 입력해 주세요.</p></div>
        <div class="ds-field"><label class="ds-label" for="g-org">소속<span class="req" aria-hidden="true">*</span></label>
          <div class="ds-select"><select class="ds-input" id="g-org"><option value="">선택해 주세요.</option><option>개인</option><option>회사</option></select></div><p class="ds-help">선택 후 변경할 수 있습니다.</p></div>
      </div>
    </section>
    <section class="ds-card g-card">
      <h2 class="g-card-title">사전 설문</h2>
      <div class="g-fields">
        <div class="ds-field"><label class="ds-label" for="g-q1">기대하는 점<span class="req" aria-hidden="true">*</span></label><textarea class="ds-input" id="g-q1" placeholder="내용을 입력해 주세요."></textarea><p class="ds-help">자유롭게 적어 주세요.</p></div>
        <fieldset class="ds-field g-fieldset"><legend class="ds-label">참여 경로<span class="req" aria-hidden="true">*</span></legend>
          <div class="ds-choice-group">
            <label class="ds-choice ds-choice--radio"><input type="radio" name="g-path"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">검색</span></span></label>
            <label class="ds-choice ds-choice--radio"><input type="radio" name="g-path"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">지인 추천</span></span></label>
            <label class="ds-choice ds-choice--radio"><input type="radio" name="g-path"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">소셜 미디어</span></span></label>
            <label class="ds-choice ds-choice--radio"><input type="radio" name="g-path"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">기타</span></span></label>
          </div>
        </fieldset>
      </div>
    </section>
  </div>
  <aside class="ds-card g-summary" aria-label="결제 요약">
    <div class="g-item"><div class="g-thumb" aria-hidden="true"></div><div><p class="g-item-title">콘텐츠 타이틀</p><p class="ds-help">설명</p></div></div>
    <hr class="ds-divider">
    <div class="g-options">
      <div class="g-row"><span class="ds-help">옵션</span><span></span></div>
      <div class="g-row"><span>일반 참가권</span><span class="g-qty"><button class="ds-btn ds-btn--tertiary ds-btn--xs" type="button" data-d="-1" aria-label="수량 감소">−</button><b id="g-n">1</b><button class="ds-btn ds-btn--tertiary ds-btn--xs" type="button" data-d="1" aria-label="수량 증가">+</button></span></div>
    </div>
    <hr class="ds-divider">
    <div class="g-row g-total"><span>총 금액</span><span id="g-total">30,000원</span></div>
    <hr class="ds-divider">
    <div class="ds-choice-group">
      <label class="ds-choice"><input type="checkbox"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">약관 전체 동의</span></span></label>
      <label class="ds-choice"><input type="checkbox"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">이용약관 (필수)</span></span><span class="more" aria-hidden="true">›</span></label>
    </div>
    <button class="ds-btn ds-btn--primary ds-btn--lg ds-btn--block g-cta" type="button">결제하기</button>
  </aside>
</main>''',
    css='''.g-page{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:var(--ds-space-stack-group-gap);max-width:1040px;margin:0 auto;padding:var(--ds-space-section-gap) var(--ds-space-component-gap-md);align-items:start}
.g-forms{display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap);min-width:0}
.g-card{display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
.g-card-title{font-size:var(--ds-font-size-lg);line-height:var(--ds-line-heading);font-weight:var(--ds-font-weight-bold)}
.g-fields{display:flex;flex-direction:column;gap:var(--ds-space-component-gap-sm)}
.g-fieldset{border:0;margin:0;padding:0}
.g-fieldset legend{padding:0;margin-bottom:var(--ds-space-text-gap)}
.g-summary{position:sticky;top:var(--ds-space-component-gap-md);display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
.g-item{display:flex;gap:var(--ds-space-component-gap-sm);align-items:center}
.g-thumb{width:48px;height:48px;border-radius:var(--ds-radius-md);background:var(--ds-color-bg-subtle);flex:none}
.g-item-title{font-weight:var(--ds-font-weight-bold)}
.g-options{display:flex;flex-direction:column;gap:var(--ds-space-component-gap-xs)}
.g-row{display:flex;align-items:center;justify-content:space-between;gap:var(--ds-space-component-gap-sm)}
.g-qty{display:inline-flex;align-items:center;gap:var(--ds-space-component-gap-xs)}
.g-qty b{min-width:24px;text-align:center}
.g-total{font-size:var(--ds-font-size-lg);font-weight:var(--ds-font-weight-bold)}
@media (max-width:760px){.g-page{grid-template-columns:minmax(0,1fr)}.g-summary{position:static}}''',
    script='''(function(){
  var n=1,price=30000,out=document.getElementById('g-n'),tot=document.getElementById('g-total');
  document.querySelectorAll('.g-qty button').forEach(function(b){b.addEventListener('click',function(){
    n=Math.max(0,n+Number(b.dataset.d));out.textContent=n;tot.textContent=(n*price).toLocaleString('ko-KR')+'원';});});
})();''',
    figma=[
        '프레임 이름: "Form Grid / Desktop 1440", "Form Grid / Mobile 390". 배경 bg.canvas. 본문 최대 폭 1040, 가운데 정렬, 위 여백 {{space-section-gap}}.',
        '본문은 가로 Auto Layout: 왼쪽 컬럼(fill) + 오른쪽 컬럼(폭 320 고정), 컬럼 사이 {{space-stack-group-gap}}.',
        '왼쪽 컬럼은 세로 Auto Layout, 카드 2개(신청자 정보 / 사전 설문) 사이 {{space-stack-group-gap}}. 카드 안쪽 여백 {{space-card-padding}}, 모서리 {{radius-lg}}, bg.surface + 테두리 border.default.',
        '카드 안: 제목(18, Bold) 다음에 필드 묶음. 필드 묶음끼리 {{space-component-gap-sm}}, 묶음 안(라벨/입력/도움말) {{space-text-gap}}. 입력창 높이 {{control-md}}.',
        '오른쪽 요약 카드는 sticky 의 의미로 위쪽에 붙여 둔다. 블록(항목 / 옵션 / 총 금액 / 약관 / CTA) 사이는 가로선(border.default) + 간격 {{space-stack-group-gap}}.',
        'CTA 버튼: 요약 카드 맨 아래, 폭 100%, 높이 {{control-lg}}. 페이지 제목은 만들지 않는다.',
        '모바일 프레임은 1컬럼: 폼 카드 2개 아래에 요약 카드를 쌓는다.',
    ],
)

# ---------------------------------------------------------------------------- List
LIST = dict(
    id='list',
    name='List',
    desc='필터·정렬 + 카드 그리드의 콘텐츠 탐색 화면',
    intent=('탐색 화면은 "고르는 일"이 먼저다. 맨 위에 카테고리 필터 칩을 한 줄로 두고, 아래에 같은 크기의 카드를 격자로 나열한다. '
            '카드끼리는 Stack Group Gap({{space-stack-group-gap}})으로 충분히 띄우고, 카드 안의 이미지·제목·보조 글은 Component Gap-xs({{space-component-gap-xs}})로 붙인다. 카드 전체가 하나의 링크다.'),
    structure=[
        ('페이지 제목', 'top-left — h1 하나, 필터 위. 제목 아래 간격 {{space-component-gap-md}}.'),
        ('필터', 'chip-row — 카테고리 칩 한 줄(가로 스크롤 허용), 선택된 칩은 action.primary.bg. 칩 사이 {{space-component-gap-xs}}.'),
        ('카드 구성', 'thumb + title + meta — 이미지(비율 4:3) → 제목(1줄) → 보조 글(1줄). 카드 전체가 링크.'),
        ('카드 그리드', '3-column — repeat(3,1fr), 카드 사이 {{space-stack-group-gap}}. 760px 이하 2컬럼.'),
        ('섹션 구분', 'none — 구분선 없이 간격으로만 나눈다. 필터와 그리드 사이 {{space-stack-group-gap}}.'),
        ('빈 상태', 'empty-block — 결과가 없으면 그리드 자리에 안내 문구 1개와 "필터 초기화" 버튼.'),
    ],
    states=['기본', '선택 — 선택된 칩은 채워진 파란 칩', '호버 — 카드 테두리가 강조', '빈 상태 — 결과 없음 안내 (스크립트 예시 포함)'],
    markup='''<main class="l-page">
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
</main>''',
    css='''.l-page{max-width:1040px;margin:0 auto;padding:var(--ds-space-section-gap) var(--ds-space-component-gap-md);display:flex;flex-direction:column;gap:var(--ds-space-stack-group-gap)}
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
@media (max-width:760px){.l-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}''',
    script='''(function(){
  var chips=[].slice.call(document.querySelectorAll('.l-chips .ds-chip')),items=[].slice.call(document.querySelectorAll('.l-item')),empty=document.getElementById('l-empty');
  function apply(cat){chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.dataset.cat===cat));});
    var n=0;items.forEach(function(i){var show=cat==='all'||i.dataset.cat===cat;i.hidden=!show;if(show)n++;});empty.hidden=n>0;}
  chips.forEach(function(c){c.addEventListener('click',function(){apply(c.dataset.cat);});});
  document.getElementById('l-reset').addEventListener('click',function(){apply('all');});
  items.forEach(function(i){i.addEventListener('click',function(e){e.preventDefault();});});
})();''',
    figma=[
        '프레임 이름: "List / Desktop 1440", "List / Mobile 390". 배경 bg.canvas. 본문 최대 폭 1040, 가운데 정렬, 위 여백 {{space-section-gap}}.',
        '본문은 세로 Auto Layout, 자식 사이 {{space-stack-group-gap}}: 제목 → 칩 줄 → 카드 그리드.',
        '칩 줄은 가로 Auto Layout, 간격 {{space-component-gap-xs}}, 칩 높이 {{control-sm}}, 완전한 둥근 모서리. 선택 칩은 action.primary.bg + action.primary.text, 나머지는 bg.subtle + text.secondary.',
        '카드 그리드는 데스크톱 3열, 모바일 2열. 카드 사이 {{space-stack-group-gap}}(행과 열 모두). 카드는 폭 fill, 안쪽 여백 {{space-component-gap-md}}, 모서리 {{radius-lg}}, bg.surface + 테두리 border.default.',
        '카드 안은 세로 Auto Layout, 간격 {{space-component-gap-xs}}: 이미지(4:3, 모서리 {{radius-md}}, bg.subtle) → 제목(16, Medium, 1줄) → 보조 글(12, text.secondary).',
        '카드는 6개를 둔다. 빈 상태는 별도 프레임 "List / Empty" 로 만든다 (안내 문구 + 보조 버튼, 높이 {{control-md}}).',
    ],
)

TEMPLATES = [FORM, FORM_GRID, LIST]
