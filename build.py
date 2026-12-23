#!/usr/bin/env python3
"""
Template Site 빌드 스크립트.

ds.json (Token Studio 에서 내보낸 파일) + templates_data.py 를 읽어서 아래를 생성합니다.
  tokens.css                     ds.json 의 모든 토큰을 CSS 변수로
  index.html / start.html        갤러리 / 시작하기
  templates/<id>.html            상세 페이지 (정적 HTML, AI 가 읽는 용도)
  templates/<id>.md              같은 내용의 Markdown (AI 가 읽기 가장 좋은 형식)
  templates/<id>.preview.html    단독 실행되는 미리보기 (= Code 탭의 코드 + 테마 스크립트)
  SKILL.md, llms.txt             Claude Code 스킬 / 인덱스

사용:  python3 build.py        (ds.json 을 바꾸면 다시 실행)
"""
import base64
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from templates_data import TEMPLATES, COMING_SOON, COMMON_RULES, SELF_CHECK, FIGMA_COMMON  # noqa: E402
from components_data import COMPONENTS, COMPONENT_RULES  # noqa: E402

ds = json.loads((ROOT / 'ds.json').read_text('utf-8'))
KRDS = json.loads((ROOT / 'krds.json').read_text('utf-8'))
SITE_NAME = ds['meta']['name']
PRETENDARD = 'https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.min.css'
PRETENDARD_GOV = 'https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-gov-dynamic-subset.min.css'

# ---------------------------------------------------------------- 토큰 계산
def load_labels():
    """토큰 한글 설명. 저장소 안의 labels.json 만 읽습니다 (상위 폴더에 의존하지 않음)."""
    p = ROOT / 'labels.json'
    return json.loads(p.read_text('utf-8')) if p.exists() else {}

LABELS = load_labels()
unit = ds['space']['unit']
base = ds['type']['base']
ratio = ds['type']['ratio']

def px(n):
    n = round(n, 2)
    return f'{int(n)}px' if n == int(n) else f'{n}px'

# name -> dict(light, dark, desc, kind)
TOK = {}

for key, light in ds['resolved']['light'].items():
    name = '--ds-color-' + key.replace('.', '-')
    TOK[name] = dict(light=light, dark=ds['resolved']['dark'][key], kind='color',
                     desc=f"Semantic/{key} — {LABELS.get(key, '')}".rstrip(' —'))

LAYOUT = [
    ('text-gap', 1.5, 'Layout/Gap/Text Gap — 라벨·입력·도움말 사이'),
    ('component-gap-xs', 2, 'Layout/Gap/Component Gap-xs — 아주 가까운 요소 사이'),
    ('component-gap-sm', 3, 'Layout/Gap/Component Gap-sm — 필드와 필드 사이'),
    ('component-gap-md', 4, 'Layout/Gap/Component Gap-md — 컴포넌트 사이, 좌우 여백'),
    ('stack-group-gap', 6, 'Layout/Gap/Stack Group Gap — 그룹(카드·섹션) 사이'),
    ('card-padding', 6, 'Layout/Card Padding — 카드 안쪽 여백'),
    ('section-gap', 10, 'Layout/Gap/Section Gap — 페이지 단위 구역 사이'),
]
for k, mult, d in LAYOUT:
    TOK['--ds-space-' + k] = dict(light=px(unit * mult), dark=None, kind='space', desc=d)

TOK['--ds-font-sans'] = dict(light=ds['type']['sans'], dark=None, kind='font', desc='Font/Family/Sans')
TOK['--ds-font-mono'] = dict(light=ds['type']['mono'], dark=None, kind='font', desc='Font/Family/Mono')
for k, v in [('xs', round(base * 0.75)), ('sm', round(base * 0.875)), ('base', base),
             ('lg', round(base * ratio)), ('xl', round(base * ratio ** 2)), ('2xl', round(base * ratio ** 3))]:
    TOK[f'--ds-font-size-{k}'] = dict(light=px(v), dark=None, kind='font', desc=f'Font/Size/{k}')
TOK['--ds-line-body'] = dict(light=str(ds['type']['lhBody']), dark=None, kind='font', desc='Font/Line height/Body')
TOK['--ds-line-heading'] = dict(light=str(ds['type']['lhHeading']), dark=None, kind='font', desc='Font/Line height/Heading')
for k, key in [('regular', 'wRegular'), ('medium', 'wMedium'), ('bold', 'wBold')]:
    TOK[f'--ds-font-weight-{k}'] = dict(light=str(ds['type'][key]), dark=None, kind='font', desc=f'Font/Weight/{k}')
for k, v in ds['radius'].items():
    TOK[f'--ds-radius-{k}'] = dict(light=px(v), dark=None, kind='radius', desc=f'Radius/{k}')
for k, v in ds['control'].items():
    TOK[f'--ds-control-{k}'] = dict(light=px(v), dark=None, kind='control', desc=f'Control/{k} — 컨트롤 높이')
for k, v in ds['shadow'].items():
    TOK[f'--ds-shadow-{k}'] = dict(light=f"0 {v['y']}px {v['blur']}px rgba(0,0,0,{v['a']})", dark=None, kind='shadow', desc=f'Shadow/{k}')

# ---- Color System (color-system/) — 원시 팔레트(value-set) + 모드 2종. 파일 이름은 light / high-contrast 이고,
#      사이트에서는 light = 라이트, high-contrast = 다크 모드로 쓴다 (배경이 검정인 어두운 모드).
CS = ROOT / 'color-system'
MODES = ('light', 'high-contrast')

def _cs_leaves(o, path=()):
    for k, v in o.items():
        if k.startswith('$'):
            continue
        if isinstance(v, dict) and '$value' in v:
            yield '/'.join(path + (k,)), v
        elif isinstance(v, dict):
            yield from _cs_leaves(v, path + (k,))

def _cs_hex(v):
    x = v['$value']
    if not isinstance(x, dict):
        return x
    a = x.get('alpha', 1)
    h = x['hex'].lower()
    return h if a == 1 else h + format(round(a * 255), '02x')

def _cs_alias(v):
    return (v.get('$extensions', {}).get('com.figma.aliasData') or {}).get('targetVariableName')

VALUE_SET = dict(_cs_leaves(json.loads((CS / 'value-set.tokens.json').read_text('utf-8'))))
SEM_MODE = {m: dict(_cs_leaves(json.loads((CS / 'mode' / f'{m}.tokens.json').read_text('utf-8')))) for m in MODES}
assert set(SEM_MODE['light']) == set(SEM_MODE['high-contrast']), 'light 와 high-contrast 의 토큰 목록이 다릅니다'

def cs_name(path):
    """'color/button/primary-fill' → '--cs-color-button-primary-fill'"""
    return '--cs-' + path.replace('/', '-')

# ---- KRDS 토큰 (krds.json) — 색은 Color System 이 원본, 숫자는 krds.json
KRDS_COLOR_MAP = {}   # krds 토큰 이름 -> color-system 경로
for _k, _t in KRDS['tokens'].items():
    if _t['kind'] != 'color':
        continue
    _path = 'color/' + (_t.get('figma') or '').replace('color/', '', 1).split(' ')[0]
    if _path not in SEM_MODE['light']:
        raise SystemExit(f'krds.json 의 색 {_k} ({_t.get("figma")}) 가 Color System 에 없습니다: {_path}')
    KRDS_COLOR_MAP[_k] = _path

for _k, _t in KRDS['tokens'].items():
    if _t['kind'] == 'color':
        _p = KRDS_COLOR_MAP[_k]
        # 이전 호환: --krds-* 는 --cs-* 와 같은 값. light 값과 high-contrast 값을 모두 가진다.
        TOK['--krds-' + _k] = dict(light=_cs_hex(SEM_MODE['light'][_p]), dark=None, hc=_cs_hex(SEM_MODE['high-contrast'][_p]),
                                   kind='color', desc=_t['desc'], figma=_t.get('figma'), src='krds', cs=_p)
    else:
        TOK['--krds-' + _k] = dict(light=_t['value'], dark=None, kind='dimension', desc=_t['desc'], figma=_t.get('figma'), src='krds')

for _p in sorted((ROOT / 'assets' / 'icons').glob('*.svg')):
    _b64 = base64.b64encode(_p.read_bytes()).decode()
    TOK['--krds-icon-' + _p.stem] = dict(light=f'url("data:image/svg+xml;base64,{_b64}")', dark=None, kind='icon',
                                         desc=f'아이콘 assets/icons/{_p.name}', figma=None, src='krds')

def fmt_val(name, tk):
    """표에 보여 줄 값. 라이트/다크가 같으면 하나만."""
    if tk['kind'] == 'icon':
        return 'SVG 아이콘'
    if name in ('--ds-font-sans', '--krds-font-family'):
        return 'Pretendard …'
    if tk.get('hc') is not None:
        return tk['light'] if tk['hc'] == tk['light'] else f"{tk['light']} / {tk['hc']}"
    if tk['dark'] and tk['dark'] != tk['light']:
        return f"{tk['light']} / {tk['dark']}"
    return tk['light']

def fill(s):
    """문장 안의 {{space-text-gap}} 같은 자리를 ds.json 의 현재 값(예: 6px)으로 바꿉니다."""
    def sub(m):
        key = '--ds-' + m.group(1)
        if key not in TOK:
            raise SystemExit(f'템플릿 문장에 알 수 없는 토큰: {{{{{m.group(1)}}}}}')
        return TOK[key]['light']
    return re.sub(r'\{\{([a-z0-9-]+)\}\}', sub, s)

for _t in TEMPLATES:
    _t['intent'] = fill(_t['intent'])
    _t['structure'] = [(a, fill(b)) for a, b in _t['structure']]
    _t['figma'] = [fill(x) for x in _t['figma']]

def cs_semantic_lines(mode):
    """Color System 시맨틱 토큰 전체(195개 중 색 토큰)를 모드별 CSS 변수로."""
    return [f'  {cs_name(k)}:{_cs_hex(v)};' for k, v in SEM_MODE[mode].items() if v.get('$type') == 'color']

def cs_primitive_lines():
    """원시 팔레트. light·high-contrast 두 벌이 모두 이름에 모드가 들어 있어 한 번에 낸다."""
    return [f'  --cs-primitive-{k.replace("/", "-")}:{_cs_hex(v)};' for k, v in VALUE_SET.items() if k.startswith('color/')]

def cs_number_lines(mode):
    out = []
    for k, v in SEM_MODE[mode].items():
        if k.startswith('border-width/') or k.startswith('shadow/'):
            out.append(f'  {cs_name(k)}:{v["$value"]}px;')
    return out

def tokens_css():
    light = [f'  {n}:{t["light"]};' for n, t in TOK.items() if t['kind'] == 'color']
    dark = [f'  {n}:{t["dark"]};' for n, t in TOK.items() if t['kind'] == 'color' and t.get('dark')]
    static = [f'  {n}:{t["light"]};' for n, t in TOK.items() if t['kind'] != 'color']
    hc = [f'  {n}:{t["hc"]};' for n, t in TOK.items() if t['kind'] == 'color' and t.get('hc')]
    dark_all = dark + hc + cs_semantic_lines('high-contrast') + cs_number_lines('high-contrast')
    out = [f'/* 자동 생성 — build.py 가 ds.json ({SITE_NAME} v{ds["meta"]["version"]}) 과 color-system/ 에서 만듭니다. 직접 수정하지 마세요.',
           '   모드는 라이트 / 다크 두 가지. Color System 의 light 가 라이트, high-contrast 가 다크이다.',
           '   --ds-*   : ds.json 기반 토큰 (사이트 화면과 Chip·Badge·Card·Divider). 다크 값은 ds.json 의 dark.',
           '   --krds-* : KRDS 컴포넌트 토큰. 색은 Color System 과 같은 값 (라이트 = light, 다크 = high-contrast).',
           '   --cs-*   : Color System 전체. 시맨틱 색(--cs-color-…)과 원시 팔레트(--cs-primitive-…) */',
           ':root{'] + static + cs_number_lines('light') + cs_primitive_lines() + ['}',
           ':root,[data-theme="light"]{', '  color-scheme:light;'] + light + cs_semantic_lines('light') + ['}',
           '@media (prefers-color-scheme:dark){', '  :root:not([data-theme="light"]){', '    color-scheme:dark;']
    out += ['  ' + l for l in dark_all] + ['  }', '}', '[data-theme="dark"]{', '  color-scheme:dark;'] + dark_all + ['}', '']
    return '\n'.join(out)

# ---------------------------------------------------------------- kit.css 분석
KIT = re.sub(r'/\*.*?\*/', '', (ROOT / 'kit.css').read_text('utf-8'), flags=re.S)
KIT_RULES = [(m.group(1).strip(), m.group(2).strip()) for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', KIT)]

def classes_in(markup):
    out = set()
    for m in re.finditer(r'class="([^"]+)"', markup):
        out.update(m.group(1).split())
    return out

def used_kit_rules(markup):
    used = classes_in(markup) | {'ds-root'}  # body 의 기본 스타일은 항상 포함
    rules = []
    for sel, body in KIT_RULES:
        sel_classes = set(re.findall(r'\.([A-Za-z0-9_-]+)', sel))
        if not sel_classes or sel_classes & used:  # 클래스 없는 규칙(* {box-sizing})도 항상 포함
            rules.append(f'{sel}{{{body}}}')
    return rules

def vars_in(css):
    return sorted(set(re.findall(r'var\((--(?:ds|krds)-[a-z0-9-]+)\)', css)))

# ---------------------------------------------------------------- 템플릿 ↔ 컴포넌트 연결
def comp_of_class(cls):
    """클래스 하나가 어느 컴포넌트 것인지. 'ds-btn--primary' 는 'ds-btn' 의 변형으로 본다."""
    for c in COMPONENTS:
        for k in c['classes']:
            if cls == k or cls.startswith(k + '--') or cls.startswith(k + '__'):
                return c
    return None

def comps_used(t):
    """템플릿 마크업에서 실제로 쓴 컴포넌트와, 그 컴포넌트의 어떤 클래스를 몇 번 썼는지."""
    found = {}
    for m in re.finditer(r'class="([^"]+)"', t['markup']):
        for cls in m.group(1).split():
            c = comp_of_class(cls)
            if c:
                found.setdefault(c['id'], {}).setdefault(cls, 0)
                found[c['id']][cls] += 1
    by_id = {c['id']: c for c in COMPONENTS}
    return [(by_id[i], found[i]) for i in [c['id'] for c in COMPONENTS] if i in found]

def templates_using(c):
    return [t for t in TEMPLATES if any(x['id'] == c['id'] for x, _ in comps_used(t))]

def template_assets(t):
    kit_rules = used_kit_rules(t['markup'])
    css_all = '\n'.join(kit_rules) + '\n' + t['css']
    used = vars_in(css_all)
    unknown = [v for v in used if v not in TOK]
    if unknown:
        raise SystemExit(f"[{t['id']}] 알 수 없는 토큰: {unknown}")
    return kit_rules, used

def root_block(used):
    static = [f'  {n}:{TOK[n]["light"]};' for n in used if TOK[n]['kind'] != 'color']
    light = [f'  {n}:{TOK[n]["light"]};' for n in used if TOK[n]['kind'] == 'color']
    dark = [f'  {n}:{TOK[n]["dark"]};' for n in used if TOK[n]['kind'] == 'color' and TOK[n].get('dark')]
    hc = [f'  {n}:{TOK[n]["hc"]};' for n in used if TOK[n]['kind'] == 'color' and TOK[n].get('hc')]
    out = [':root{'] + static + light + ['  color-scheme:light;', '}',
           '@media (prefers-color-scheme:dark){', '  :root:not([data-theme="light"]){'] + ['  ' + d for d in dark + hc] + \
          ['    color-scheme:dark;', '  }', '}', '[data-theme="dark"]{'] + dark + hc + ['  color-scheme:dark;', '}']
    return '\n'.join(out)

THEME_SCRIPT = ('<script>(function(){var m=location.search.match(/theme=(light|dark)/);'
                'if(m)document.documentElement.setAttribute("data-theme",m[1]);})();</script>')

def standalone(t, preview=False):
    kit_rules, used = template_assets(t)
    head = ['<!doctype html>', '<html lang="ko">', '<head>', '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width,initial-scale=1">',
            f'<title>{html.escape(t["name"])} — {html.escape(SITE_NAME)}</title>']
    if preview:
        head += [f'<link rel="stylesheet" href="{PRETENDARD}">', f'<link rel="stylesheet" href="{PRETENDARD_GOV}">', THEME_SCRIPT]
    head += ['<style>', '/* 1. 토큰 — ds.json 에서 가져온 값 */', root_block(used), '',
             '/* 2. 공통 컴포넌트 */'] + kit_rules + ['', f'/* 3. {t["name"]} 템플릿 */', t['css'].strip(), '</style>', '</head>',
            '<body class="ds-root">', t['markup'].strip()]
    if t.get('script'):
        head += ['<script>', t['script'].strip(), '</script>']
    head += ['</body>', '</html>', '']
    return '\n'.join(head)

# ---------------------------------------------------------------- 표 생성
def token_rows(t):
    _, used = template_assets(t)
    rows = []
    for n in used:
        tk = TOK[n]
        rows.append((n, fmt_val(n, tk), tk['desc']))
    return rows

def esc(s):
    return html.escape(s, quote=False)

def md_cell(s):
    return s.replace('|', '/').replace('\n', ' ')

# ---------------------------------------------------------------- 공통 HTML
def nav(depth, current):
    pre = '../' if depth else ''
    def a(href, label, key):
        cur = ' aria-current="page"' if key == current else ''
        return f'<a class="link" href="{pre}{href}"{cur}>{label}</a>'
    return ('<header class="nav"><a class="brand" href="%sindex.html">%s Templates</a>' % (pre, esc(SITE_NAME)) +
            a('index.html', '템플릿', 'gallery') + a('components.html', '컴포넌트', 'components') + a('colors.html', '색상', 'colors') + a('start.html', '시작하기', 'start') +
            '<span class="spacer"></span><button class="ds-btn-text ds-btn-text--md" id="themeBtn" type="button">테마</button></header>')

def page(title, body, depth, desc='', extra_head='', body_attrs=''):
    pre = '../' if depth else ''
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{extra_head}<link rel="stylesheet" href="{PRETENDARD}">
<link rel="stylesheet" href="{PRETENDARD_GOV}">
<link rel="stylesheet" href="{pre}tokens.css">
<link rel="stylesheet" href="{pre}kit.css">
<link rel="stylesheet" href="{pre}site.css">
<script>try{{var t=localStorage.getItem("ds-site-theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
</head>
<body class="ds-root site" {body_attrs}>
{body}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{pre}site.js"></script>
</body>
</html>
'''

def gallery():
    cards = []
    for t in TEMPLATES:
        cards.append(f'''<a class="tcard" href="templates/{t['id']}.html">
  <div class="thumb"><iframe src="templates/{t['id']}.preview.html" loading="lazy" tabindex="-1" aria-hidden="true" title=""></iframe></div>
  <div class="tmeta"><h2>{esc(t['name'])}</h2><p>{esc(t['desc'])}</p><p class="tcomps">{', '.join(esc(c['name']) for c, _ in comps_used(t))}</p></div>
</a>''')
    for c in COMING_SOON:
        cards.append(f'''<div class="tcard tcard--soon" aria-disabled="true">
  <div class="thumb thumb--soon"><span class="ds-badge">준비 중</span></div>
  <div class="tmeta"><h2>{esc(c[0])}</h2><p>{esc(c[1])}</p></div>
</div>''')
    body = nav(0, 'gallery') + f'''
<main class="wrap">
  <h1 class="page-title">Templates</h1>
  <p class="lead">화면 유형별 규칙과 토큰을 담은 템플릿입니다. 템플릿을 열어 <strong>URL 복사</strong>를 누르고, Claude Code에 붙여넣어 프로토타입 HTML이나 Figma 프레임을 만드세요.</p>
  <div class="tgrid">
{chr(10).join(cards)}
  </div>
  <p class="foot">토큰: {esc(SITE_NAME)} v{esc(ds['meta']['version'])} · 템플릿 {len(TEMPLATES)}개 · <a href="llms.txt">llms.txt</a></p>
</main>'''
    return page(f'Templates — {SITE_NAME}', body, 0, '디자인 템플릿 갤러리')

def start_page():
    items = ''.join(f'<li><a href="templates/{t["id"]}.html">{esc(t["name"])}</a> — {esc(t["desc"])}</li>' for t in TEMPLATES)
    body = nav(0, 'start') + f'''
<main class="wrap wrap--narrow">
  <h1 class="page-title">시작하기</h1>
  <p class="lead">3단계면 됩니다. 스킬은 한 번만 설치하고, 템플릿은 URL로 전달합니다.</p>

  <section class="step">
    <h2><span class="num">1</span>사이트 열기</h2>
    <p>이 폴더에서 로컬 서버를 실행합니다. AI가 URL로 읽으려면 서버 주소가 필요합니다.</p>
    <pre class="cmd"><code>cd DesignSystem/TemplateSite
python3 -m http.server 8787</code></pre>
    <p class="ds-help">그다음 <code>http://localhost:8787</code> 을 엽니다. localhost 는 Claude Code 의 WebFetch 가 막혀 있어서, 프롬프트에 자동으로 "curl 로 읽어줘" 안내가 붙습니다. 팀에 공유하려면 정적 호스팅(GitHub Pages 등)에 이 폴더를 올리세요.</p>
  </section>

  <section class="step">
    <h2><span class="num">2</span>스킬 설치 (한 번만)</h2>
    <p>공통 규칙(토큰만 쓰기, 자체 검수 등)이 담긴 <code>ds-template</code> 스킬을 Claude Code 에 설치합니다. 같은 명령을 다시 실행하면 최신본으로 갱신됩니다. 새 세션부터 적용됩니다.</p>
    <div class="cmdbox"><pre class="cmd" id="installCmd"><code>…</code></pre><button class="ds-btn ds-btn--tertiary ds-btn--xs" data-copy="install" type="button">명령 복사</button></div>
    <p><a class="ds-btn-text ds-btn-text--md" href="SKILL.md" download>SKILL.md 내려받기</a></p>
  </section>

  <section class="step">
    <h2><span class="num">3</span>템플릿 URL로 요청</h2>
    <p>템플릿 상세 페이지에서 <strong>URL 복사</strong>(또는 프롬프트 복사)를 누르고 Claude Code 에 붙여넣습니다.</p>
    <pre class="cmd"><code>&lt;템플릿 URL&gt; 이 템플릿을 사용해서 이벤트 결제 페이지를 단일 HTML 프로토타입으로 만들어줘.</code></pre>
    <pre class="cmd"><code>&lt;템플릿 URL&gt; 이 템플릿으로 이벤트 결제 페이지를 Figma 프레임으로 만들어줘. (Figma MCP, 데스크톱+모바일)</code></pre>
  </section>

  <section class="step">
    <h2>템플릿 목록</h2>
    <ul class="plain">{items}</ul>
  </section>

  <section class="step">
    <h2>토큰이 바뀌면</h2>
    <p>Token Studio 에서 <code>ds.json</code> 을 내보내 이 폴더의 <code>ds.json</code> 을 교체하고 <code>python3 build.py</code> 를 실행하세요. 모든 템플릿의 색·간격·반경이 새 값으로 다시 만들어집니다.</p>
  </section>
</main>'''
    return page(f'시작하기 — {SITE_NAME} Templates', body, 0, '스킬 설치와 사용 순서')

def detail(t):
    kit_rules, used = template_assets(t)
    code = standalone(t)
    struct_rows = ''.join(f'<tr><th scope="row"><span class="chipcell">{esc(a)}</span></th><td>{esc(b)}</td></tr>' for a, b in t['structure'])
    tok_rows = ''.join(f'<tr><th scope="row"><code>{esc(n)}</code></th><td>{esc(v)}</td><td>{esc(d)}</td></tr>' for n, v, d in token_rows(t))
    states = ''.join(f'<li>{esc(s)}</li>' for s in t['states'])
    rules = ''.join(f'<li>{esc(r)}</li>' for r in COMMON_RULES)
    check = ''.join(f'<li>{esc(r)}</li>' for r in SELF_CHECK)
    figma = '\n'.join(t['figma'])
    used_html = ''.join(
        f'<a class="usedcard" href="../components.html#{c["id"]}"><strong>{esc(c["name"])}</strong>'
        f'<span>{"".join("<code>." + k + "</code>" for k in sorted(cl))}</span></a>'
        for c, cl in comps_used(t))
    body = nav(1, 'gallery') + f'''
<main class="wrap detail">
  <div class="detail-bar">
    <nav class="crumbs" aria-label="경로"><a href="../index.html">Templates</a><span aria-hidden="true">/</span><span>{esc(t['name'])}</span></nav>
    <div class="detail-actions">
      <a class="ds-btn ds-btn--tertiary ds-btn--xs" href="{t['id']}.preview.html" target="_blank" rel="noopener">전체화면</a>
      <button class="ds-btn ds-btn--primary ds-btn--xs" data-copy="url" type="button">URL 복사</button>
    </div>
  </div>

  <h1 class="page-title">{esc(t['name'])}</h1>
  <p class="lead"><strong>이 페이지 URL을 AI 코딩 도구에 붙여넣으세요.</strong> 디자인 의도·화면 구조·토큰·참고 코드가 함께 제공되어 규칙대로 구현됩니다. 같은 내용의 Markdown: <a href="{t['id']}.md">{t['id']}.md</a></p>

  <div class="promptbar">
    <div class="ds-field promptbar-field"><label class="ds-label" for="target">만들 화면</label><input class="ds-input" id="target" type="text" placeholder="예: 이벤트 결제 페이지" autocomplete="off"></div>
    <div class="promptbar-actions">
      <button class="ds-btn ds-btn--tertiary ds-btn--md" data-copy="prompt-html" type="button">HTML 프로토타입 프롬프트 복사</button>
      <button class="ds-btn ds-btn--tertiary ds-btn--md" data-copy="prompt-figma" type="button">Figma 프레임 프롬프트 복사</button>
    </div>
  </div>

  <div class="detail-grid">
    <section class="viewer" aria-label="미리보기">
      <div class="viewer-head">
        <div class="tabs" role="tablist">
          <button role="tab" aria-selected="true" data-tab="preview" type="button">Preview</button>
          <button role="tab" aria-selected="false" data-tab="usage" type="button">Usage</button>
          <button role="tab" aria-selected="false" data-tab="code" type="button">Code</button>
        </div>
        <div class="viewer-tools" data-for="preview">
          <button class="ds-chip" data-vp="desktop" aria-pressed="true" type="button">데스크톱</button>
          <button class="ds-chip" data-vp="mobile" aria-pressed="false" type="button">모바일 390</button>
          <button class="ds-chip" data-pvtheme="light" aria-pressed="true" type="button">라이트</button>
          <button class="ds-chip" data-pvtheme="dark" aria-pressed="false" type="button">다크</button>
        </div>
      </div>
      <div class="panel" data-panel="preview"><div class="stage" id="stage"><iframe id="pv" src="{t['id']}.preview.html" title="{esc(t['name'])} 미리보기"></iframe></div></div>
      <div class="panel" data-panel="usage" hidden>
        <div class="usage">
          <h2>프롬프트</h2>
          <p class="ds-help">위의 "만들 화면"을 바꾸면 아래 문장이 함께 바뀝니다.</p>
          <h3>HTML 프로토타입</h3>
          <pre class="prompt" id="viewHtml"></pre>
          <h3>Figma 프레임</h3>
          <pre class="prompt" id="viewFigma"></pre>
          <h2>AI가 지킬 규칙</h2>
          <ul class="plain">{rules}</ul>
          <h2>끝나기 전 자체 검수</h2>
          <ul class="plain">{check}</ul>
        </div>
      </div>
      <div class="panel" data-panel="code" hidden>
        <div class="codebar"><span class="ds-help">단독 실행되는 HTML 한 파일입니다. 토큰 값은 ds.json 에서 가져왔습니다.</span><button class="ds-btn ds-btn--tertiary ds-btn--xs" data-copy="code" type="button">코드 복사</button></div>
        <pre class="code"><code id="codeSrc">{html.escape(code)}</code></pre>
      </div>
    </section>

    <section class="spec" aria-label="규칙">
      <h2>디자인 의도</h2>
      <p>{esc(t['intent'])}</p>

      <h2>화면 구조</h2>
      <p class="ds-help">토큰을 적용하기 전에 먼저 맞춰야 하는 골격 {len(t['structure'])}요소입니다. 시안과 다르면 사용자에게 먼저 확인합니다.</p>
      <div class="tablewrap"><table class="spec-table"><thead><tr><th>Element</th><th>Value</th></tr></thead><tbody>{struct_rows}</tbody></table></div>

      <h2>사용한 컴포넌트</h2>
      <p class="ds-help">이 템플릿은 아래 공통 컴포넌트를 조합해 만들었습니다. 이름을 누르면 컴포넌트의 모양, 규칙, 토큰으로 이동합니다.</p>
      <div class="usedlist">{used_html}</div>

      <h2>사용된 토큰</h2>
      <p class="ds-help">값은 라이트 / 다크 순서입니다. 직접 값(hex, px)을 쓰지 말고 변수로 씁니다.</p>
      <div class="tablewrap"><table class="spec-table"><thead><tr><th>Token</th><th>Value</th><th>사용처</th></tr></thead><tbody>{tok_rows}</tbody></table></div>

      <h2>상태</h2>
      <ul class="plain">{states}</ul>

      <h2>Figma 제작 지침</h2>
      <pre class="prompt">{html.escape(figma)}</pre>
    </section>
  </div>
</main>'''
    return page(f'{t["name"]} — {SITE_NAME} Templates', body, 1, t['desc'],
                extra_head=f'<link rel="alternate" type="text/markdown" href="{t["id"]}.md">\n',
                body_attrs=f'data-page="detail" data-id="{t["id"]}"')

# ---------------------------------------------------------------- Markdown
def figma_text(t):
    return '\n'.join(FIGMA_COMMON + [''] + t['figma'])

def build_md(t):
    code = standalone(t)
    L = [f'# {t["name"]} 템플릿 — {SITE_NAME}', '', f'> {t["desc"]}', '',
         '이 문서는 AI 코딩 도구(Claude Code 등)가 읽는 템플릿 규칙입니다. 사람이 보는 페이지는 같은 이름의 `.html` 입니다.', '',
         '## 규칙 (반드시 지킬 것)', ''] + [f'- {r}' for r in COMMON_RULES] + ['',
         '## 디자인 의도', '', t['intent'], '',
         '## 화면 구조', '', '토큰을 적용하기 전에 먼저 맞춰야 하는 골격입니다. 시안·요청과 다르면 사용자에게 먼저 확인하세요.', '',
         '| Element | Value |', '| --- | --- |'] + [f'| {md_cell(a)} | {md_cell(b)} |' for a, b in t['structure']] + ['',
         '## 사용한 컴포넌트', '', '이 템플릿은 공통 컴포넌트를 조합해 만든다. 클래스와 마크업은 사이트 루트의 `components.md` 에서 해당 컴포넌트 절을 그대로 따른다.', '',
         '| 컴포넌트 | 쓴 클래스 | 규칙 |', '| --- | --- | --- |'] + [f'| {c["name"]} | ' + ', '.join(f'`.{k}`' for k in sorted(cl)) + f' | `components.md` 의 "{c["name"]}" 절 (`components.html#{c["id"]}`) |' for c, cl in comps_used(t)] + ['',
         '## 사용된 토큰', '', '값은 라이트 / 다크 순서입니다.', '',
         '| Token | Value | 사용처 |', '| --- | --- | --- |'] + [f'| `{n}` | {md_cell(v)} | {md_cell(d)} |' for n, v, d in token_rows(t)] + ['',
         '## 상태', ''] + [f'- {s}' for s in t['states']] + ['',
         '## Figma 제작 지침', '', '```text', figma_text(t), '```', '',
         '## 참고 코드', '', '단독 실행되는 HTML 한 파일입니다. HTML 프로토타입을 만들 때는 이 구조·클래스·토큰을 그대로 가져다 쓰고, 요청한 화면에 맞게 내용만 바꿉니다.', '',
         '```html', code.rstrip(), '```', '',
         '## 끝나기 전 자체 검수', ''] + [f'- [ ] {r}' for r in SELF_CHECK] + ['',
         '## 프롬프트 예시', '',
         '- HTML: `<이 문서의 URL> 이 템플릿을 사용해서 이벤트 결제 페이지를 단일 HTML 프로토타입으로 만들어줘.`',
         '- Figma: `<이 문서의 URL> 이 템플릿으로 이벤트 결제 페이지를 Figma 프레임으로 만들어줘.`', '']
    return '\n'.join(L)

# ---------------------------------------------------------------- 컴포넌트
def comp_rules(c):
    """kit.css 에서 이 컴포넌트의 클래스(와 --변형)를 쓰는 규칙만 골라 (전체 선택자, 내 선택자들, 본문) 로 돌려줍니다."""
    out = []
    for sel, body in KIT_RULES:
        parts = [p.strip() for p in sel.split(',')]
        mine = [p for p in parts
                if any(cls == k or cls.startswith(k + '--')
                       for cls in re.findall(r'\.([A-Za-z0-9_-]+)', p) for k in c['classes'])]
        if mine:
            out.append((sel, mine, body))
    return out

def comp_css(c):
    blocks = []
    for sel, mine, body in comp_rules(c):
        decls = [d.strip() for d in body.split(';') if d.strip()]
        blocks.append(sel + ' {\n  ' + ';\n  '.join(decls) + ';\n}')
    return '\n'.join(blocks)

def comp_token_rows(c):
    """(적용 대상, 속성, 토큰, 값, 견본 색) — kit.css 에서 자동 추출."""
    rows, seen = [], set()
    for sel, mine, body in comp_rules(c):
        target = ', '.join(mine)
        for decl in body.split(';'):
            if ':' not in decl:
                continue
            prop, val = decl.split(':', 1)
            for tname in re.findall(r'var\((--(?:ds|krds)-[a-z0-9-]+)\)', val):
                if tname not in TOK:
                    raise SystemExit(f'[{c["id"]}] kit.css 의 알 수 없는 토큰: {tname}')
                key = (target, prop.strip(), tname)
                if key in seen:
                    continue
                seen.add(key)
                tk = TOK[tname]
                rows.append((target, prop.strip(), tname, fmt_val(tname, tk), tk['light'] if tk['kind'] == 'color' else None, tk.get('figma') or ''))
    return rows

def comp_tokens_used(c):
    return sorted({r[2] for r in comp_token_rows(c)})

def comp_snippet(c):
    markup = '\n\n'.join(d.get('code', d['markup']) for d in c['demos'])
    return markup, comp_css(c)

# ---------------------------------------------------------------- 색상 페이지 (Color System)
def cs_swatch(hexv):
    return f'<span class="sw" style="background:{hexv}"></span>'

def colors_page():
    # 원시 팔레트: 라이트 / 다크 두 벌 (파일 이름은 light / high-contrast)
    fams = []
    for k in VALUE_SET:
        if k.startswith('color/light/'):
            fam = k.split('/')[2]
            if fam not in fams:
                fams.append(fam)
    prim_rows = []
    for fam in fams:
        steps = [k.split('/')[3] for k in VALUE_SET if k.startswith(f'color/light/{fam}/')]
        cells = ''.join(
            f'<div class="chipbox" title="{fam}/{st}"><span class="chipbox-sw" style="background:{_cs_hex(VALUE_SET[f"color/light/{fam}/{st}"])}"></span>'
            f'<span class="chipbox-n">{st}</span></div>' for st in steps)
        cells_hc = ''.join(
            f'<div class="chipbox" title="{fam}/{st}"><span class="chipbox-sw" style="background:{_cs_hex(VALUE_SET[f"color/high-contrast/{fam}/{st}"])}"></span>'
            f'<span class="chipbox-n">{st}</span></div>' for st in steps)
        changed = any(_cs_hex(VALUE_SET[f'color/light/{fam}/{st}']) != _cs_hex(VALUE_SET[f'color/high-contrast/{fam}/{st}']) for st in steps)
        prim_rows.append(f'<tr><th scope="row"><code>{fam}</code></th><td><div class="chiprow">{cells}</div></td>'
                         f'<td>{"<div class=chiprow>" + cells_hc + "</div>" if changed else "<span class=muted>라이트와 같음</span>"}</td></tr>')

    # 시맨틱: 그룹별, light / high-contrast 값과 원시 별칭
    groups = {}
    for k, v in SEM_MODE['light'].items():
        if v.get('$type') != 'color':
            continue
        groups.setdefault(k.split('/')[1], []).append(k)
    sem_sections = []
    for g, keys in groups.items():
        rows = ''
        for k in keys:
            lv, hv = SEM_MODE['light'][k], SEM_MODE['high-contrast'][k]
            la, ha = _cs_alias(lv), _cs_alias(hv)
            same = _cs_hex(lv) == _cs_hex(hv)
            rows += (f'<tr><th scope="row"><code>{k.split("/", 2)[2]}</code></th>'
                     f'<td>{cs_swatch(_cs_hex(lv))}{_cs_hex(lv)}<br><span class="muted">{esc((la or "직접 값").replace("color/", ""))}</span></td>'
                     f'<td>{cs_swatch(_cs_hex(hv))}{_cs_hex(hv)}{"" if not same else " <span class=muted>(같음)</span>"}<br><span class="muted">{esc((ha or "직접 값").replace("color/", ""))}</span></td></tr>')
        sem_sections.append(f'<details class="codebox" {"open" if g in ("button", "text") else ""}><summary>{g} ({len(keys)})</summary>'
                            f'<div class="tablewrap"><table class="spec-table"><thead><tr><th>토큰</th><th>라이트 (light)</th><th>다크 (high-contrast)</th></tr></thead><tbody>{rows}</tbody></table></div></details>')
    n_sem = sum(1 for v in SEM_MODE['light'].values() if v.get('$type') == 'color')
    n_diff = sum(1 for k, v in SEM_MODE['light'].items() if _cs_hex(v) != _cs_hex(SEM_MODE['high-contrast'][k]))
    body = nav(0, 'colors') + f'''
<main class="wrap">
  <h1 class="page-title">Colors</h1>
  <p class="lead">원시 팔레트와, 그 위에 만든 시맨틱 색 {n_sem}개입니다. 모드는 <strong>라이트</strong>(light)와 <strong>다크</strong>(high-contrast) 두 가지이고, 시맨틱 {n_diff}개가 모드마다 다릅니다. 상단의 <strong>테마</strong> 버튼으로 사이트 전체를 바꿔 볼 수 있습니다.</p>
  <p class="lead">이 색들은 CSS 변수 <code>--cs-color-…</code>(시맨틱)와 <code>--cs-primitive-…</code>(원시)로 <code>tokens.css</code>에 들어 있습니다. 컴포넌트는 지금 <code>--krds-…</code> 이름으로 같은 값을 씁니다.</p>

  <h2 class="sec">원시 컬러 (value-set)</h2>
  <p class="ds-help">이름은 <code>--cs-primitive-color-light-gray-50</code> 형식입니다. 숫자는 단계(0이 가장 밝고 100이 가장 어둡습니다).</p>
  <div class="tablewrap"><table class="spec-table"><thead><tr><th>계열</th><th>라이트 (light)</th><th>다크 (high-contrast)</th></tr></thead><tbody>{''.join(prim_rows)}</tbody></table></div>

  <h2 class="sec">시맨틱 컬러 (mode)</h2>
  <p class="ds-help">회색 글자는 이 색이 가리키는 원시 팔레트 항목(별칭)입니다. 같은 이름의 토큰이 모드에 따라 다른 원시 색을 가리킵니다.</p>
  {''.join(sem_sections)}
  <p class="foot">원본: color-system/value-set.tokens.json · mode/light.tokens.json · mode/high-contrast.tokens.json</p>
</main>'''
    return page(f'Colors — {SITE_NAME}', body, 0, '원시 컬러와 라이트·다크 모드')

def components_page():
    toc = ''.join(f'<li><a href="#{c["id"]}">{esc(c["name"])}</a></li>' for c in COMPONENTS)
    sections = []
    for c in COMPONENTS:
        demos = ''.join(
            f'<div class="demo-row"><span class="demo-label">{esc(d["label"])}</span>'
            f'<div class="demo-items{" demo-items--col" if d.get("layout") == "col" else ""}">{d["markup"]}</div></div>'
            for d in c['demos'])
        classes = ''.join(f'<code>.{k}</code>' for k in c['classes'])
        trows = ''.join(
            f'<tr><td><code>{esc(t)}</code></td><td><code>{esc(p)}</code></td><td><code>{esc(n)}</code></td>'
            f'<td>{"<span class=sw style=background:" + sw + "></span>" if sw else ""}{esc(v)}</td>'
            f'<td>{"<code>" + esc(fg) + "</code>" if fg else "<span class=muted>—</span>"}</td></tr>'
            for t, p, n, v, sw, fg in comp_token_rows(c))
        notes = ''.join(f'<li>{md_inline_html(n)}</li>' for n in c['notes'])
        markup, css = comp_snippet(c)
        sections.append(f'''<section class="comp" id="{c['id']}">
  <div class="comp-head"><h2>{esc(c['name'])}</h2><p>{md_inline_html(c['desc'])}</p><div class="classes">{classes}</div>{krds_src_html(c)}{used_by_html(c)}</div>
  <div class="demo">{demos}</div>
  <h3>사용 규칙</h3>
  <ul class="plain">{notes}</ul>
  <h3>디자인 토큰</h3>
  <div class="tablewrap"><table class="spec-table"><thead><tr><th>적용 대상</th><th>속성</th><th>토큰</th><th>값 (라이트 / 다크)</th><th>KRDS Figma 변수</th></tr></thead><tbody>{trows}</tbody></table></div>
  <details class="codebox"><summary>코드 보기</summary>
    <div class="codebar"><span class="ds-help">마크업과 CSS 입니다. 토큰 변수는 tokens.css 에 있습니다.</span><button class="ds-btn ds-btn--tertiary ds-btn--xs" data-copy="snippet" data-target="snip-{c['id']}" type="button">코드 복사</button></div>
    <pre class="code snippet"><code id="snip-{c['id']}">{html.escape(markup + chr(10) + chr(10) + '/* CSS */' + chr(10) + css)}</code></pre>
  </details>
</section>''')
    body = nav(0, 'components') + f'''
<main class="wrap">
  <h1 class="page-title">Components</h1>
  <p class="lead">템플릿이 공통으로 쓰는 기본 컴포넌트 {len(COMPONENTS)}개입니다. 모양과 사용 규칙, <strong>토큰 값</strong>을 확인하세요. 같은 내용의 Markdown: <a href="components.md">components.md</a></p>
  <div class="promptbar">
    <p class="lead promptbar-text">AI에게 컴포넌트 규칙을 알려 주려면 <strong>AI용 문서 주소</strong>를 복사해 붙여넣으세요.</p>
    <div class="promptbar-actions"><button class="ds-btn ds-btn--primary ds-btn--md" data-copy="mdurl" type="button">AI용 문서 주소 복사</button></div>
  </div>
  <div class="comp-layout">
    <nav class="toc" aria-label="컴포넌트 목록"><ul>{toc}</ul></nav>
    <div class="comp-list">
{chr(10).join(sections)}
    </div>
  </div>
  <p class="foot">토큰: {esc(SITE_NAME)} v{esc(ds['meta']['version'])}</p>
</main>'''
    return page(f'Components — {SITE_NAME}', body, 0, '기본 컴포넌트와 토큰 값')

def krds_src_html(c):
    nodes = c.get('krds')
    if not nodes:
        return ''
    links = ' · '.join(f'<a href="https://www.figma.com/design/{KRDS["source"]["fileKey"]}/?node-id={n.replace(":", "-")}" target="_blank" rel="noopener">{esc(label)}</a>' for label, n in nodes)
    return f'<p class="usedby">KRDS Figma 원본: {links}</p>'

def used_by_html(c):
    ts = templates_using(c)
    if not ts:
        return '<p class="usedby">이 컴포넌트를 쓰는 템플릿: 아직 없음</p>'
    links = ' · '.join(f'<a href="templates/{t["id"]}.html">{esc(t["name"])}</a>' for t in ts)
    return f'<p class="usedby">이 컴포넌트를 쓰는 템플릿: {links}</p>'

def md_inline_html(s):
    # 먼저 한 번만 이스케이프하고, 백틱 부분은 이미 이스케이프된 글자를 그대로 <code> 로 감싼다.
    return re.sub(r'`([^`]+)`', lambda m: f'<code>{m.group(1)}</code>', html.escape(s, quote=False))

def components_md():
    L = [f'# 컴포넌트 — {SITE_NAME}', '',
         '> 템플릿이 공통으로 쓰는 기본 컴포넌트. 클래스 이름·마크업·토큰을 그대로 쓴다.', '',
         f'토큰 변수는 사이트 루트의 `tokens.css` 에 있다 (`{SITE_NAME}` v{ds["meta"]["version"]}). 단독 HTML 이면 필요한 변수만 `:root` 에 옮겨 쓴다.', '',
         '## 규칙 (반드시 지킬 것)', ''] + [f'- {r}' for r in COMPONENT_RULES] + ['', '## 목록', '']
    L += [f'- [{c["name"]}](#{c["id"]}): {c["desc"]}' for c in COMPONENTS] + ['']
    for c in COMPONENTS:
        markup, css = comp_snippet(c)
        L += [f'## {c["name"]}', '', c['desc'], '', '클래스: ' + ', '.join(f'`.{k}`' for k in c['classes']), '',
              '이 컴포넌트를 쓰는 템플릿: ' + (', '.join(f'[{t["name"]}](templates/{t["id"]}.md)' for t in templates_using(c)) or '아직 없음'), '',
              *(['KRDS Figma 원본: ' + ', '.join(f'[{label}](https://www.figma.com/design/{KRDS["source"]["fileKey"]}/?node-id={n.replace(":", "-")})' for label, n in c['krds']), ''] if c.get('krds') else []),
              '### 사용 규칙', ''] + [f'- {n}' for n in c['notes']] + ['',
              '### 마크업 예시', '', '```html', markup, '```', '',
              '### 디자인 토큰', '', '| 적용 대상 | 속성 | 토큰 | 값 (라이트 / 다크) | KRDS Figma 변수 |', '| --- | --- | --- | --- | --- |']
        L += [f'| `{md_cell(t)}` | `{p}` | `{n}` | {md_cell(v)} | {"`" + fg + "`" if fg else "—"} |' for t, p, n, v, _, fg in comp_token_rows(c)]
        L += ['', '### CSS', '', '```css', css, '```', '']
    return '\n'.join(L)

# ---------------------------------------------------------------- SKILL.md / llms.txt
def build_skill():
    lines = ['---', 'name: ds-template',
             f'description: {SITE_NAME} 디자인 템플릿 사이트의 URL(또는 .md)이 주어지면 그 템플릿의 화면 구조·토큰 규칙을 읽고 HTML 프로토타입이나 Figma 프레임을 만든다. "템플릿", "디자인 시스템", "토큰", "프로토타입 HTML", "Figma 프레임" 요청에 사용.',
             '---', '', f'# {SITE_NAME} 템플릿 사용 스킬', '',
             '사용자가 템플릿 사이트 URL(`.../templates/<id>.html`)과 함께 화면 제작을 요청하면 이 순서로 합니다.', '',
             '## 순서', '',
             '1. URL 의 페이지를 읽는다. 같은 내용의 Markdown 은 `.html` 을 `.md` 로 바꾼 주소다. `localhost` 주소는 WebFetch 가 막혀 있으니 Bash 의 `curl -s <url>.md` 로 읽는다. 로컬 파일 경로면 Read 로 읽는다.',
             '2. "화면 구조" 표를 먼저 확인한다. 사용자 요청이 표와 다르면 만들기 전에 한 줄로 확인한다.',
             '3. 결과물 종류를 정한다. "HTML 프로토타입"이면 문서의 "참고 코드"를 뼈대로 쓴다. "Figma"면 "Figma 제작 지침"을 따른다.',
             '4. 요청한 화면의 내용(문구, 필드, 항목 수)만 바꾼다. 구조와 토큰은 바꾸지 않는다.',
             '5. 끝나기 전에 "자체 검수" 목록을 하나씩 확인하고, 결과와 함께 확인한 항목을 알린다.', '',
             '## 규칙', ''] + [f'- {r}' for r in COMMON_RULES] + ['',
             '## 자체 검수', ''] + [f'- [ ] {r}' for r in SELF_CHECK] + ['',
             '## Figma 로 만들 때', ''] + [f'- {r}' for r in FIGMA_COMMON] + ['',
             '## 템플릿 목록', '', '주소의 기준(origin 과 경로)은 사용자가 준 URL 과 같다.', '']
    lines += [f'- `{t["id"]}` — {t["name"]}: {t["desc"]} (`templates/{t["id"]}.html`, `templates/{t["id"]}.md`)' for t in TEMPLATES]
    lines += ['', '## 공통 컴포넌트', '',
              '버튼, 입력창, 칩, 배지, 카드 등은 `components.md`(사이트 루트)에 마크업·클래스·토큰이 있다. 새로 만들지 말고 그대로 쓴다.',
              '목록: ' + ', '.join(f'{c["name"]}' for c in COMPONENTS) + '.']
    lines += ['', f'토큰 출처: {SITE_NAME} v{ds["meta"]["version"]} (`tokens.css`).', '']
    return '\n'.join(lines)

def build_llms():
    L = [f'# {SITE_NAME} Templates', '', f'> 화면 유형별 규칙·토큰·참고 코드. AI 는 각 `.md` 를 읽으면 된다.', '', '## 템플릿', '']
    L += [f'- [{t["name"]}](templates/{t["id"]}.md): {t["desc"]}' for t in TEMPLATES]
    L += ['', '## 컴포넌트', '', f'- [Components](components.md): {", ".join(c["name"] for c in COMPONENTS)} — 마크업, 사용 규칙, 토큰 값',
          '', '## 기타', '', '- [SKILL.md](SKILL.md): Claude Code 스킬', '- [tokens.css](tokens.css): 전체 토큰', '']
    return '\n'.join(L)

# ---------------------------------------------------------------- 쓰기
def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, 'utf-8')

def main():
    write('tokens.css', tokens_css())
    write('index.html', gallery())
    write('start.html', start_page())
    write('components.html', components_page())
    write('colors.html', colors_page())
    write('components.md', components_md())
    write('SKILL.md', build_skill())
    write('llms.txt', build_llms())
    for t in TEMPLATES:
        write(f'templates/{t["id"]}.html', detail(t))
        write(f'templates/{t["id"]}.md', build_md(t))
        write(f'templates/{t["id"]}.preview.html', standalone(t, preview=True))
    print(f'built {len(TEMPLATES)} templates, {len(TOK)} tokens ({SITE_NAME} v{ds["meta"]["version"]})')

if __name__ == '__main__':
    main()
