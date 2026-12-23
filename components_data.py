"""
공통 컴포넌트 목록. 컴포넌트 페이지(components.html)와 AI용 문서(components.md)가 이 파일에서 만들어집니다.

- classes : 이 컴포넌트에 속한 kit.css 클래스. 'ds-btn' 이면 'ds-btn--primary' 같은 변형도 함께 속합니다.
            build.py 가 kit.css 에서 이 클래스의 규칙을 찾아 토큰 표(토큰 값, 적용 부분)를 자동으로 만듭니다.
- demos   : 미리보기 줄. label, markup(실제로 화면에 그려짐), code(코드 보기에 보일 내용, 없으면 markup), layout('row' 또는 'col')
- notes   : 사용 규칙

새 컴포넌트는 kit.css 에 클래스를 만들고 여기에 항목을 추가한 뒤 `python3 build.py` 를 실행하면 됩니다.
마크업 안의 id 와 name 은 페이지 안에서 겹치지 않게 씁니다.
"""

COMPONENT_RULES = [
    '아래 클래스 이름과 구조를 그대로 쓴다. 새 클래스나 인라인 스타일로 같은 컴포넌트를 다시 만들지 않는다.',
    '색·간격·반경·높이는 토큰(`var(--ds-…)`)으로만 쓴다. hex 색상값과 px 직접값을 새로 만들지 않는다.',
    '필요한 CSS 는 각 컴포넌트의 "CSS" 블록이나 `kit.css` 에 있다. 단독 HTML 이면 `tokens.css` 의 변수와 함께 `<style>` 안에 넣는다.',
    '라이트/다크 모두에서 보인다. 시맨틱 토큰만 쓰면 `data-theme` 에 따라 자동으로 바뀐다.',
    '표에 없는 상태(예: 버튼의 로딩)가 필요하면 임의로 만들지 말고 사용자에게 먼저 알린다.',
]

COMPONENTS = [
    dict(
        id='button',
        name='Button',
        desc='KRDS 표준 버튼. 유형 3종(Primary, Secondary, Tertiary) × 크기 5종(XLarge~XSmall) × 상태 4종(기본, 호버, 눌림, 비활성) = 60가지, 아이콘 위치 3종, 텍스트 버튼입니다.',
        classes=['ds-btn', 'ds-btn-text'],
        krds=[('Button 변형 60종', '305:2236'), ('Button 컴포넌트', '300:26057'), ('Button 가이드', '4768:29663')],
        demos=[
            dict(label='유형 (Type) — 사용자 과업, 플로우의 중요도에 따라 위계를 나눕니다', markup='''<button class="ds-btn ds-btn--primary" type="button">Primary</button>
<button class="ds-btn ds-btn--secondary" type="button">Secondary</button>
<button class="ds-btn ds-btn--tertiary" type="button">Tertiary</button>'''),
            dict(label='크기 (Size) — 콘텐츠 안에서 위계에 맞는 크기. xl 64 · lg 56(기본) · md 48 · sm 40 · xs 32', markup='''<button class="ds-btn ds-btn--primary ds-btn--xl" type="button">XLarge</button>
<button class="ds-btn ds-btn--primary ds-btn--lg" type="button">Large</button>
<button class="ds-btn ds-btn--primary ds-btn--md" type="button">Medium</button>
<button class="ds-btn ds-btn--primary ds-btn--sm" type="button">Small</button>
<button class="ds-btn ds-btn--primary ds-btn--xs" type="button">XSmall</button>'''),
            dict(label='상태 (State) — 기본 · 호버 · 눌림은 마우스로 확인 · 비활성은 disabled 속성', markup='''<button class="ds-btn ds-btn--primary" type="button">기본</button>
<button class="ds-btn ds-btn--primary" type="button" disabled>비활성</button>
<button class="ds-btn ds-btn--secondary" type="button">기본</button>
<button class="ds-btn ds-btn--secondary" type="button" disabled>비활성</button>
<button class="ds-btn ds-btn--tertiary" type="button">기본</button>
<button class="ds-btn ds-btn--tertiary" type="button" disabled>비활성</button>'''),
            dict(label='유형 × 크기 — 3종 × 5종 전체', markup='''<div class="demo-matrix">
<button class="ds-btn ds-btn--primary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--primary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--primary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--primary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--primary ds-btn--xs" type="button">XSmall</button>
<button class="ds-btn ds-btn--secondary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--secondary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--secondary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--secondary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--secondary ds-btn--xs" type="button">XSmall</button>
<button class="ds-btn ds-btn--tertiary ds-btn--xl" type="button">XLarge</button><button class="ds-btn ds-btn--tertiary ds-btn--lg" type="button">Large</button><button class="ds-btn ds-btn--tertiary ds-btn--md" type="button">Medium</button><button class="ds-btn ds-btn--tertiary ds-btn--sm" type="button">Small</button><button class="ds-btn ds-btn--tertiary ds-btn--xs" type="button">XSmall</button>
</div>'''),
            dict(label='아이콘 (Icon) — 왼쪽 · 오른쪽 · 양쪽. 아이콘 색은 유형과 상태를 따릅니다', markup='''<button class="ds-btn ds-btn--primary" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>다운로드</button>
<button class="ds-btn ds-btn--secondary" type="button">다음<span class="ds-btn__icon ds-btn__icon--arrow-right" aria-hidden="true"></span></button>
<button class="ds-btn ds-btn--tertiary" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>저장<span class="ds-btn__icon ds-btn__icon--arrow-right" aria-hidden="true"></span></button>
<button class="ds-btn ds-btn--primary" type="button" disabled><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>비활성</button>'''),
            dict(label='가로 꽉 채움 (block)', layout='col',
                 markup='<button class="ds-btn ds-btn--primary ds-btn--lg ds-btn--block" type="button">결제하기</button>'),
            dict(label='텍스트 버튼 (Button_text) — lg 40 · md 32 · sm 24. 배경과 테두리가 없습니다', markup='''<button class="ds-btn-text" type="button">Large</button>
<button class="ds-btn-text ds-btn-text--md" type="button">Medium</button>
<button class="ds-btn-text ds-btn-text--sm" type="button">Small</button>
<button class="ds-btn-text" type="button" disabled>비활성</button>
<button class="ds-btn-text" type="button"><span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true"></span>저장</button>'''),
        ],
        notes=[
            '유형 3종: 한 화면의 1차 동작(CTA)에는 Primary 를 하나만 쓴다. 보조 동작은 Secondary, 그 아래 위계는 Tertiary, 가장 약한 동작은 텍스트 버튼(`ds-btn-text`).',
            '크기 5종은 클래스로 정한다: `--xl` 64, 기본(lg) 56, `--md` 48, `--sm` 40, `--xs` 32. 높이를 직접 지정하지 않는다. 최소 폭은 크기마다 정해져 있다(98·90·78·64·60).',
            '상태 4종: 호버, 눌림은 CSS 가 자동으로 바꾼다. 비활성은 `disabled` 속성으로만 만든다. 비활성은 유형과 관계없이 같은 회색 면(`button-disabled-fill`)이다.',
            '아이콘은 `<span class="ds-btn__icon ds-btn__icon--download" aria-hidden="true">` 을 글자 앞(왼쪽), 뒤(오른쪽), 양쪽에 둔다. 크기 24(xl·lg), 20(md), 16(sm·xs). Primary 는 흰색, Secondary 는 파란색, Tertiary·텍스트는 회색, 비활성은 연한 회색.',
            '링크로 이동하는 동작은 `<a class="ds-btn …">` 로 같은 클래스를 쓴다.',
            '키보드 포커스 링(2px)은 자동으로 나온다. `outline: none` 으로 지우지 않는다. 포커스 링 두께와 간격은 KRDS 파일에 정의가 없어서 임시값이다.',
            '글꼴은 KRDS 의 Pretendard GOV 이다. 페이지에 `pretendard-gov-dynamic-subset.min.css` 를 불러온다.',
        ],
    ),
    dict(
        id='field',
        name='Field',
        desc='라벨 → 입력 박스 → 메시지를 한 묶음으로 만드는 틀. KRDS 규칙에 따라 묶음 안 간격은 8px 입니다. 메시지는 안내·성공·오류 3종입니다.',
        classes=['ds-field', 'ds-label', 'ds-help', 'ds-msg'],
        krds=[('Select 컴포넌트', '288:26188'), ('Select 가이드', '5173:4612')],
        demos=[
            dict(label='기본 + 힌트(ds-help)', layout='col', markup='''<div class="ds-field">
  <label class="ds-label" for="cf-name">이름</label>
  <p class="ds-help">입력 시 필요한 정보를 입력해 주세요.</p>
  <input class="ds-input" id="cf-name" type="text" placeholder="이름을 입력해 주세요.">
</div>'''),
            dict(label='필수 표시', layout='col', markup='''<div class="ds-field">
  <label class="ds-label" for="cf-email">이메일<span class="req" aria-hidden="true">*</span></label>
  <input class="ds-input" id="cf-email" type="email" placeholder="name@example.com" required>
</div>'''),
            dict(label='메시지 3종 — 안내(info) · 성공(success) · 오류(danger, 입력창이 빨간 2px 테두리)', layout='col', markup='''<div class="ds-field">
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
</div>'''),
        ],
        notes=[
            '입력창은 항상 라벨과 짝으로 만든다. `<label for>` 와 입력창의 `id` 를 맞춘다.',
            '순서는 라벨, (힌트), 입력 박스, 메시지. 묶음 안 간격 8px(`gap/3`)은 `ds-field` 가 만든다.',
            '필수 항목의 `*` 에는 `aria-hidden="true"` 를 붙이고, 입력창에는 `required` 를 둔다.',
            '메시지는 아이콘이 붙는 `ds-msg--info|success|danger`. 오류일 때는 `ds-field` 에 `is-error` 도 함께 붙여 박스 테두리를 빨간 2px 로 바꾼다. 힌트 글(`ds-help`)은 아이콘 없는 보조 설명이다.',
            '묶음 사이 간격은 템플릿(레이아웃)이 정한다. Field 자체는 바깥 여백이 없다.',
        ],
    ),
    dict(
        id='input',
        name='Select · Input',
        desc='KRDS 셀렉트 박스. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 6종(기본·포커스·완료·오류·비활성·보기). 한 줄 입력과 여러 줄 입력(textarea)도 같은 박스 스타일을 씁니다.',
        classes=['ds-input', 'ds-select', 'ds-options', 'ds-option', 'ds-select-text'],
        krds=[('Select 컴포넌트', '288:26188'), ('Select 가이드', '5173:4612')],
        demos=[
            dict(label='크기 — Large · Medium · Small', layout='col', markup='''<div class="ds-select"><select class="ds-input" aria-label="Large" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>
<div class="ds-select ds-select--md"><select class="ds-input ds-input--md" aria-label="Medium" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>
<div class="ds-select ds-select--sm"><select class="ds-input ds-input--sm" aria-label="Small" required>
  <option value="" selected disabled>선택해주세요.</option><option>옵션 1</option><option>옵션 2</option>
</select></div>'''),
            dict(label='상태 — 기본 · 포커스(눌러 보세요) · 완료 · 오류 · 비활성 · 보기', layout='col', markup='''<div class="ds-field"><label class="ds-label" for="ci-1">기본</label><div class="ds-select"><select class="ds-input" id="ci-1" required><option value="" selected disabled>선택해주세요.</option><option>옵션 1</option></select></div></div>
<div class="ds-field"><label class="ds-label" for="ci-2">완료</label><div class="ds-select"><select class="ds-input" id="ci-2"><option selected>옵션 1</option><option>옵션 2</option></select></div><p class="ds-msg ds-msg--success">선택이 완료되었어요</p></div>
<div class="ds-field is-error"><label class="ds-label" for="ci-3">오류</label><div class="ds-select"><select class="ds-input" id="ci-3" required><option value="" selected disabled>선택해주세요.</option><option>옵션 1</option></select></div><p class="ds-msg ds-msg--danger">필수 항목입니다</p></div>
<div class="ds-field"><label class="ds-label" for="ci-4">비활성</label><div class="ds-select"><select class="ds-input" id="ci-4" disabled><option>선택해주세요.</option></select></div></div>
<div class="ds-field"><label class="ds-label" for="ci-5">보기(view)</label><div class="ds-select"><select class="ds-input ds-input--view" id="ci-5" disabled><option>옵션 1</option></select></div></div>'''),
            dict(label='열림 (Open) — 옵션 상태: 기본 · 호버 · 눌림 · 선택됨 (마우스를 올려 보세요)', layout='col', markup='''<ul class="ds-options" role="listbox" aria-label="옵션 목록">
  <li class="ds-option" role="option">옵션</li>
  <li class="ds-option" role="option">옵션 (호버해 보세요)</li>
  <li class="ds-option" role="option" aria-selected="true">옵션 (선택됨)</li>
  <li class="ds-option" role="option">옵션</li>
</ul>'''),
            dict(label='텍스트형 (Select_text) — xl 24 굵게 · md 17 · sm 15', markup='''<button class="ds-select-text ds-select-text--xl" type="button" aria-haspopup="listbox">레이블</button>
<button class="ds-select-text" type="button" aria-haspopup="listbox">레이블</button>
<button class="ds-select-text ds-select-text--sm" type="button" aria-haspopup="listbox">레이블</button>'''),
            dict(label='한 줄 입력 · 여러 줄 입력 (같은 박스 스타일, 포커스는 파란 2px)', layout='col', markup='''<input class="ds-input" type="text" placeholder="내용을 입력해 주세요." aria-label="텍스트">
<input class="ds-input" type="text" value="수정할 수 없어요." disabled aria-label="비활성 입력">
<textarea class="ds-input" placeholder="내용을 입력해 주세요." aria-label="여러 줄 입력"></textarea>'''),
        ],
        notes=[
            '셀렉트는 `<div class="ds-select"><select class="ds-input">` 로 감싼다. 화살표는 `ds-select` 가 그리고, 글자색을 따라 다크 모드에서도 보인다. 크기는 래퍼와 select 양쪽에 `--md`/`--sm` 을 붙인다.',
            '기본 높이 56(Large), `--md` 48, `--sm` 40. 플레이스홀더는 `<option value="" disabled selected>` 로 만들고 `required` 를 두면 회색으로 보인다.',
            '포커스는 파란 2px 테두리, 오류는 빨간 2px 테두리(바깥 `ds-field` 에 `is-error`), 비활성은 회색 면. 직접 만들지 않는다.',
            '`ds-input--view` 는 값을 보여 주기만 하는 읽기 전용 상태. 비활성과 면 색은 같고 글자가 더 진하다.',
            '열림 목록(`ds-options`)은 네이티브 `<select>` 의 팝업이 아니라 직접 만드는 목록의 모양이다. 옵션 하나가 `ds-option`, 선택된 항목은 `aria-selected="true"` 로 표시하고 앞에 체크가 붙는다.',
            '`.ds-select-text` 는 박스 없는 텍스트형. 제목 옆 필터처럼 쓰고, 열림 동작은 직접 구현한다.',
            '단독으로 쓸 때는 `aria-label` 을 달고, 가능하면 Field 로 감싸 라벨을 보여 준다.',
        ],
    ),
    dict(
        id='choice',
        name='Checkbox · Radio',
        desc='KRDS 체크박스와 라디오 버튼. 크기 2종(Large 24 · Medium 20), 선택 상태(체크박스는 중간 상태 포함), 비활성, 도움말 글, 목록, 정렬형이 있습니다.',
        classes=['ds-choice', 'ds-choice-group', 'ds-sorting'],
        krds=[('Checkbox 가이드', '4853:4682'), ('Radio button 컴포넌트', '313:27157'), ('Radio button 가이드', '4864:161729'), ('Radio button 구성요소', '4864:162333')],
        demos=[
            dict(label='체크박스 — 기본 · 선택 · 중간(indeterminate) · 비활성. 마지막 둘은 도움말 글 포함', layout='col', markup='''<div class="ds-choice-group">
  <label class="ds-choice"><input type="checkbox"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스</span></span></label>
  <label class="ds-choice"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (선택)</span></span></label>
  <label class="ds-choice"><input type="checkbox" class="demo-indet"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (중간)</span></span></label>
  <label class="ds-choice"><input type="checkbox" disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 (비활성)</span></span></label>
  <label class="ds-choice"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스</span><span class="ds-choice__hint">부가적인 설명이 들어갑니다.</span></span></label>
</div>'''),
            dict(label='라디오 버튼 — 기본 · 선택 · 비활성(선택/미선택)', layout='col', markup='''<div class="ds-choice-group" role="radiogroup" aria-label="참여 경로">
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-a"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-a" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (선택)</span><span class="ds-choice__hint">부가적인 설명이 들어갑니다.</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-b" disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (비활성)</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-c" checked disabled><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 (비활성, 선택)</span></span></label>
</div>'''),
            dict(label='크기 Medium (--md) — 20px, 글자 17/15', layout='col', markup='''<div class="ds-choice-group ds-choice-group--md">
  <label class="ds-choice ds-choice--md"><input type="checkbox" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">체크박스 Medium</span></span></label>
  <label class="ds-choice ds-choice--radio ds-choice--md"><input type="radio" name="cc-d" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">라디오버튼 Medium</span></span></label>
</div>'''),
            dict(label='가로형 라디오 그룹 (ds-choice-group--row)', markup='''<div class="ds-choice-group ds-choice-group--row" role="radiogroup" aria-label="가로형">
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e" checked><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">전혀</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">가끔</span></span></label>
  <label class="ds-choice ds-choice--radio"><input type="radio" name="cc-e"><span class="ds-choice__box"></span><span class="ds-choice__label"><span class="ds-choice__text">자주</span></span></label>
</div>'''),
            dict(label='정렬형 라디오 (Radio_button sorting) — 텍스트 토글, 선택되면 밑줄 (눌러 보세요)', markup='''<label class="ds-sorting"><input type="radio" name="cc-s" checked>최신순</label>
<label class="ds-sorting"><input type="radio" name="cc-s">인기순</label>
<label class="ds-sorting"><input type="radio" name="cc-s">이름순</label>'''),
        ],
        notes=[
            '선택지 하나의 구조는 `label.ds-choice` > `input` + `span.ds-choice__box` + `span.ds-choice__label`(안에 `ds-choice__text`, 선택적으로 `ds-choice__hint`). 입력 요소는 시각적으로 숨겨지고 박스가 대신 그려진다. 순서를 바꾸지 않는다.',
            '라디오는 `ds-choice--radio` 를 더한다. 선택되면 흰 바탕에 파란 테두리와 가운데 점, 체크박스는 파란 면에 흰 체크.',
            '중간 상태는 HTML 속성이 아니라 스크립트로 켠다: `input.indeterminate = true`. 이 페이지는 데모를 위해 불러올 때 켜 둔다.',
            '비활성은 `disabled` 속성으로만 만든다. 선택된 비활성도 `checked disabled` 로 만든다.',
            '라디오는 같은 `name` 으로 묶고 묶음에 `role="radiogroup"` 과 `aria-label`(또는 `fieldset` + `legend`)을 단다. 약관처럼 더 볼 내용이 있으면 줄 끝에 `<span class="more">›</span>`.',
            '도움말 글(`ds-choice__hint`)은 필요할 때만 쓴다. 글이 없으면 박스 위아래 3px 여백이 줄 높이를 맞춘다.',
            '정렬형(`ds-sorting`)은 목록을 정렬하는 라디오이다. 일반 폼 선택에는 쓰지 않는다.',
        ],
    ),
    dict(
        id='chip',
        name='Chip',
        desc='KRDS 칩. 하나만 고르는 싱글 칩과 여러 개를 고르는 멀티 칩이 있습니다. 크기 3종(Large 56 · Medium 48 · Small 40), 상태 3종(기본 · 선택 · 비활성). 선택 상태는 `aria-pressed` 로 나타냅니다.',
        classes=['ds-chip'],
        krds=[('Chip 컴포넌트', '5117:25700'), ('Chip 가이드', '5117:25728')],
        demos=[
            dict(label='싱글 칩 — 기본 · 선택(체크 표시가 앞에 나타남) · 비활성. 눌러서 바꿔 보세요', markup='''<button class="ds-chip" type="button" aria-pressed="false">싱글칩</button>
<button class="ds-chip" type="button" aria-pressed="true">싱글칩</button>
<button class="ds-chip" type="button" disabled>싱글칩</button>'''),
            dict(label='멀티 칩 — 체크 표시가 항상 앞에 있고, 선택되면 파란색', markup='''<button class="ds-chip ds-chip--multi" type="button" aria-pressed="false">멀티칩</button>
<button class="ds-chip ds-chip--multi" type="button" aria-pressed="true">멀티칩</button>
<button class="ds-chip ds-chip--multi" type="button" disabled>멀티칩</button>'''),
            dict(label='크기 — Large 56 · Medium 48 · Small 40', markup='''<button class="ds-chip" type="button" aria-pressed="false">Large</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">Medium</button>
<button class="ds-chip ds-chip--sm" type="button" aria-pressed="false">Small</button>'''),
            dict(label='필터 칩 줄 (List 템플릿에서 쓰는 형태)', markup='''<button class="ds-chip ds-chip--md" type="button" aria-pressed="true">전체</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">디자인</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">개발</button>
<button class="ds-chip ds-chip--md" type="button" aria-pressed="false">기획</button>'''),
        ],
        notes=[
            '선택 상태는 `aria-pressed="true"` / `"false"` 로만 바꾼다. 선택용 클래스를 따로 만들지 않는다.',
            '싱글 칩은 한 번에 하나만 고르는 필터에, 멀티 칩은 여러 개를 고르는 조건에 쓴다. 멀티 칩은 `ds-chip--multi` 를 더한다.',
            '크기는 기본 Large(56), `--md`(48), `--sm`(40). 높이를 직접 지정하지 않는다.',
            '비활성은 `disabled` 속성으로만 만든다.',
            '칩 줄이 길어지면 가로 스크롤을 허용하고 칩은 줄어들지 않게 둔다 (List 템플릿 참고).',
        ],
    ),
    dict(
        id='badge',
        name='Badge',
        desc='KRDS 배지. 유형 3종(윤곽 · 채움 · 연한 채움) × 색 8종(primary · secondary · tertiary · point · danger · warning · success · info) × 크기 2종(Large 32 · Medium 24). info 색에는 비활성이 있습니다.',
        classes=['ds-badge'],
        krds=[('Badge 컴포넌트', '361:47998'), ('Badge 가이드', '5153:116416')],
        demos=[
            dict(label='유형 × 색 — 윤곽(outline) · 채움(solid) · 연한 채움(pastel)', layout='col', markup='''<div class="demo-badges">
<span class="ds-badge ds-badge--outline">Primary</span><span class="ds-badge ds-badge--outline ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--outline ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--outline ds-badge--point">Point</span><span class="ds-badge ds-badge--outline ds-badge--danger">Danger</span><span class="ds-badge ds-badge--outline ds-badge--warning">Warning</span><span class="ds-badge ds-badge--outline ds-badge--success">Success</span><span class="ds-badge ds-badge--outline ds-badge--info">Info</span>
<span class="ds-badge ds-badge--solid">Primary</span><span class="ds-badge ds-badge--solid ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--solid ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--solid ds-badge--point">Point</span><span class="ds-badge ds-badge--solid ds-badge--danger">Danger</span><span class="ds-badge ds-badge--solid ds-badge--warning">Warning</span><span class="ds-badge ds-badge--solid ds-badge--success">Success</span><span class="ds-badge ds-badge--solid ds-badge--info">Info</span>
<span class="ds-badge ds-badge--pastel">Primary</span><span class="ds-badge ds-badge--pastel ds-badge--secondary">Secondary</span><span class="ds-badge ds-badge--pastel ds-badge--tertiary">Tertiary</span><span class="ds-badge ds-badge--pastel ds-badge--point">Point</span><span class="ds-badge ds-badge--pastel ds-badge--danger">Danger</span><span class="ds-badge ds-badge--pastel ds-badge--warning">Warning</span><span class="ds-badge ds-badge--pastel ds-badge--success">Success</span><span class="ds-badge ds-badge--pastel ds-badge--info">Info</span>
</div>'''),
            dict(label='크기 — Large 32 · Medium 24', markup='''<span class="ds-badge ds-badge--solid">Large</span>
<span class="ds-badge ds-badge--solid ds-badge--md">Medium</span>'''),
            dict(label='비활성 (info 색에만 있음)', markup='''<span class="ds-badge ds-badge--solid ds-badge--disabled">Disabled</span>
<span class="ds-badge ds-badge--solid ds-badge--md ds-badge--disabled">Disabled</span>'''),
        ],
        notes=[
            '유형은 `ds-badge--outline`, `ds-badge--solid`, `ds-badge--pastel` 중 하나를 반드시 붙인다. 색은 기본(primary)이거나 `--secondary|tertiary|point|danger|warning|success|info`.',
            '의미가 같은 상태에는 항상 같은 색을 쓴다. 색만으로 뜻을 전하지 말고 글자도 함께 적는다.',
            '노란색(warning) 채움 배지는 밝은 면이라 글자가 어두운 고정색(`text/static`)이다. 다른 채움 배지는 흰 글자이다.',
            '클릭되지 않는 표시용이다. 눌러야 하면 Chip 이나 Button 을 쓴다.',
            '숫자 배지(Badge__number)와 점 배지(Badge__dot)는 아직 만들지 않았다.',
        ],
    ),
    dict(
        id='card',
        name='Card',
        desc='내용을 묶는 면. KRDS 에 Card 컴포넌트가 없어 Color System 의 면·테두리 색과 간격·모서리 숫자로 구성했습니다.',
        classes=['ds-card'],
        demos=[
            dict(label='기본', layout='col', markup='''<div class="ds-card">
  <p><strong>카드 제목</strong></p>
  <p class="ds-help">카드 안쪽 여백은 24px(padding/8), 모서리는 8px 입니다.</p>
</div>'''),
        ],
        notes=[
            '카드 안의 간격은 카드를 쓰는 레이아웃이 정한다.',
            '카드 안에 카드를 겹치지 않는다. 나눌 때는 Divider 나 간격을 쓴다.',
            '카드 전체가 링크라면 `<a class="ds-card">` 처럼 쓰고 포커스 링을 지우지 않는다 (List 템플릿 참고).',
            '이 컴포넌트는 KRDS Figma 에서 읽은 값이 아니다. KRDS 에 Card 가 없어서 직접 정한 구성이다.',
        ],
    ),
    dict(
        id='divider',
        name='Divider',
        desc='내용을 나누는 얇은 선. 가로(기본)와 세로가 있습니다. 색은 Color System 의 divider/gray-light 입니다.',
        classes=['ds-divider'],
        demos=[
            dict(label='가로', layout='col', markup='''<p>위 내용</p>
<hr class="ds-divider">
<p>아래 내용</p>'''),
            dict(label='세로 (Flex 안에서)', markup='''<div class="demo-vrow">
  <span>왼쪽</span>
  <hr class="ds-divider ds-divider--v">
  <span>오른쪽</span>
</div>''', code='''<div style="display:flex">  <!-- 부모는 Flex 여야 한다 -->
  <span>왼쪽</span>
  <hr class="ds-divider ds-divider--v">
  <span>오른쪽</span>
</div>'''),
        ],
        notes=[
            '선만으로 구분이 필요 없다면 간격으로 나눈다.',
            '세로 구분선은 부모가 Flex 일 때만 높이가 맞는다 (`align-self: stretch`).',
            '`<hr>` 요소를 쓴다. 의미 없는 장식이면 `aria-hidden="true"` 를 붙여도 된다.',
            '이 컴포넌트는 KRDS Figma 에서 읽은 값이 아니다. 색은 Color System, 두께는 KRDS 의 border-width 이다.',
        ],
    ),
]
