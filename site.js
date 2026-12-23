/* 사이트 동작: 복사 버튼, 탭, 미리보기 전환, 테마, 썸네일 크기. 외부 라이브러리 없음. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  // ---- 토스트 / 복사
  var toastTimer;
  function toast(msg) {
    var t = $('#toast'); if (!t) return;
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { t.classList.remove('show'); }, 1800);
  }
  function copy(text, okMsg) {
    function done() { toast(okMsg || '복사했어요.'); }
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) { toast('복사하지 못했어요. 직접 선택해 복사해 주세요.'); }
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
  }

  // ---- 주소 계산
  var isLocal = /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
  var isFile = location.protocol === 'file:';
  function pageUrl() { return location.href.split('#')[0].split('?')[0]; }
  function mdUrl() { return pageUrl().replace(/\.html$/, '.md'); }
  function siteBase() { return pageUrl().replace(/(templates\/[^/]*)?[^/]*$/, ''); }
  var curlNote = (isLocal || isFile) ? ' (이 주소는 WebFetch 가 막혀 있을 수 있어요. 안 열리면 Bash 의 curl -s 로 읽어줘.)' : '';

  function target() {
    var el = $('#target'); var v = el && el.value.trim();
    return v || '이벤트 결제 페이지';
  }
  function promptHtml() { return mdUrl() + ' 이 템플릿을 사용해서 ' + target() + '를(을) 단일 HTML 프로토타입 파일로 만들어줘.' + curlNote; }
  function promptFigma() { return mdUrl() + ' 이 템플릿으로 ' + target() + '를(을) Figma 프레임으로 만들어줘. (Figma MCP로 데스크톱 1440 + 모바일 390 두 프레임)' + curlNote; }
  function installCmd() {
    var b = siteBase().replace(/\/$/, '');
    return 'mkdir -p ~/.claude/skills/ds-template && curl -fsSL "' + b + '/SKILL.md" -o ~/.claude/skills/ds-template/SKILL.md && echo "ds-template 스킬 설치 완료. 새 세션부터 적용됩니다."';
  }

  function refreshPrompts() {
    var a = $('#viewHtml'), b = $('#viewFigma');
    if (a) a.textContent = promptHtml();
    if (b) b.textContent = promptFigma();
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-copy]'); if (!btn) return;
    var k = btn.getAttribute('data-copy');
    if (k === 'url') copy(pageUrl(), 'URL을 복사했어요. Claude Code에 붙여넣으세요.');
    else if (k === 'prompt-html') copy(promptHtml(), 'HTML 프로토타입 프롬프트를 복사했어요.');
    else if (k === 'prompt-figma') copy(promptFigma(), 'Figma 프레임 프롬프트를 복사했어요.');
    else if (k === 'code') copy($('#codeSrc').textContent, '코드를 복사했어요.');
    else if (k === 'install') copy(installCmd(), '설치 명령을 복사했어요. 터미널에 붙여넣으세요.');
    else if (k === 'snippet') copy($('#' + btn.getAttribute('data-target')).textContent, '코드를 복사했어요.');
    else if (k === 'mdurl') copy(mdUrl(), 'AI용 문서 주소를 복사했어요. Claude Code에 붙여넣으세요.');
  });

  // ---- 시작하기: 설치 명령 표시
  var ic = $('#installCmd code'); if (ic) ic.textContent = installCmd();

  // ---- 사이트 테마
  var root = document.documentElement;
  function siteTheme() {
    var t = root.getAttribute('data-theme');
    if (t) return t;
    return window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  var THEMES = ['light', 'dark'];
  var THEME_LABEL = { 'light': '라이트', 'dark': '다크' };
  var themeBtn = $('#themeBtn');
  function paintThemeBtn() { if (themeBtn) themeBtn.textContent = '테마: ' + THEME_LABEL[siteTheme()]; }
  paintThemeBtn();
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = THEMES[(THEMES.indexOf(siteTheme()) + 1) % THEMES.length];
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('ds-site-theme', next); } catch (e) {}
    paintThemeBtn();
  });

  // ---- 갤러리 썸네일 크기 (iframe 1200px 를 카드 폭에 맞춰 축소)
  function fitThumbs() {
    $$('.tcard .thumb').forEach(function (th) { th.style.setProperty('--s', (th.clientWidth / 1200).toFixed(4)); });
  }
  if ($('.tgrid')) { fitThumbs(); window.addEventListener('resize', fitThumbs); window.addEventListener('load', fitThumbs); }

  // ---- 컴포넌트 페이지: 중간(indeterminate) 체크박스는 HTML 속성이 없어서 스크립트로 켠다
  $$('.demo-indet').forEach(function (el) { el.indeterminate = true; });

  // ---- 컴포넌트 페이지: 칩 미리보기를 눌러 선택 상태 바꿔 보기
  document.addEventListener('click', function (e) {
    var chip = e.target.closest('.demo-items .ds-chip'); if (!chip) return;
    chip.setAttribute('aria-pressed', String(chip.getAttribute('aria-pressed') !== 'true'));
  });

  // ---- 상세 화면
  if (document.body.getAttribute('data-page') === 'detail') {
    var id = document.body.getAttribute('data-id');
    var pv = $('#pv'), stage = $('#stage');
    var tabs = $$('.tabs [role="tab"]');
    function showTab(name) {
      tabs.forEach(function (t) { t.setAttribute('aria-selected', String(t.getAttribute('data-tab') === name)); });
      $$('.panel').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== name; });
      var tools = $('.viewer-tools'); if (tools) tools.style.visibility = name === 'preview' ? 'visible' : 'hidden';
    }
    tabs.forEach(function (t) { t.addEventListener('click', function () { showTab(t.getAttribute('data-tab')); }); });

    $$('[data-vp]').forEach(function (c) {
      c.addEventListener('click', function () {
        $$('[data-vp]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === c)); });
        stage.classList.toggle('is-mobile', c.getAttribute('data-vp') === 'mobile');
      });
    });
    var pvThemes = $$('[data-pvtheme]');
    pvThemes.forEach(function (b) {
      b.addEventListener('click', function () {
        pvThemes.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        pv.src = id + '.preview.html?theme=' + b.getAttribute('data-pvtheme');
      });
    });

    var tgt = $('#target'); if (tgt) tgt.addEventListener('input', refreshPrompts);
    refreshPrompts(); showTab('preview');
  }
})();
