# Design Template Site — 작업 안내 (Claude Code용)

URL로 AI에게 전달하는 디자인 템플릿 사이트. 정적 파일만 있고 서버·외부 패키지가 없다. 빌드는 `python3 build.py` (Python 3, 표준 라이브러리만 사용).

## 반드시 지킬 것

- **생성물은 직접 고치지 않는다.** `tokens.css`, `index.html`, `components.html`, `components.md`, `colors.html`, `start.html`, `templates/*`, `SKILL.md`, `llms.txt` 는 `build.py` 가 덮어쓴다. 고칠 곳은 `ds.json`, `templates_data.py`, `components_data.py`, `kit.css`, `site.css`, `site.js`, `build.py`.
- 변경 후에는 항상 `python3 build.py` 를 실행하고, 생성물까지 함께 커밋한다. (GitHub Pages 가 빌드하지만 저장소만 받아 쓰는 사람도 있다.)
- 템플릿과 `kit.css` 에서 색·간격·반경·글자 크기는 `var(--ds-…)` 토큰만 쓴다. hex 값과 px 직접값 금지. `build.py` 는 없는 토큰을 쓰면 실패하도록 되어 있다.
- 토큰 값을 바꾸는 방법은 `ds.json` 교체뿐이다. `ds.json` 은 같은 팀의 Token Studio 가 내보내는 형식이다. 키를 추가·삭제하지 않는다.
- 색의 원본은 `color-system/`(원시 팔레트 + 모드 JSON. `light` 가 라이트, `high-contrast` 가 다크 모드)이다. 파일을 고치지 말고 교체한다. `tokens.css` 에서 `--cs-color-…`(시맨틱 187개), `--cs-primitive-…`(원시)로 나온다.
- KRDS 컴포넌트의 색·간격·크기는 `var(--krds-*)` 만 쓴다. `--krds-*` 색은 `color-system/` 의 같은 이름 토큰과 같은 값이다(`krds.json` 의 `figma` 이름으로 연결). 아이콘은 `assets/icons/*.svg` 를 CSS mask 로 칠한다.
- 컴포넌트는 `kit.css` 의 클래스와 `components_data.py` 의 항목이 짝이다. `kit.css` 를 고치면 컴포넌트 페이지의 토큰 표도 같이 바뀐다. 클래스를 추가하면 `components_data.py` 의 `classes` 에도 넣는다.
- 템플릿마다 구조 표(`structure`)의 6요소, 사용 토큰 표, 상태, Figma 지침을 빠뜨리지 않는다.

## 구조

`ds.json` → `build.py` → `tokens.css` / 페이지 / `.md` / `SKILL.md`. 자세한 표는 `README.md`.

## 검증 방법

브라우저에서 `python3 -m http.server 8787` 로 열어 갤러리, 상세(Preview/Usage/Code 탭), 라이트·다크, 모바일 390 전환을 확인한다. 템플릿 코드에 hex 값이 없는지 `grep -n "#[0-9a-fA-F]\{3,6\}" templates_data.py` 로 확인한다.

## 아직 안 된 것

- Chip, Badge 는 KRDS Figma 값. **Card, Divider 는 KRDS 에 없어서** Color System 의 면·테두리 색과 숫자로 직접 구성했다. 숫자 배지(Badge__number)·점 배지(Badge__dot)·태그(Tag)는 아직 없다. Table, Tabs, Modal, Toast 등도 없다.
- 모드는 라이트와 다크 두 가지다. Color System 의 `light` 가 라이트, `high-contrast`(배경이 검정)가 다크이다. **컴포넌트 8종은 모두 `--krds-*`(= Color System 값)만 쓴다.** `kit.css` 에 `--ds-*` 는 없다. 템플릿 안의 레이아웃 CSS(간격, 제목 크기)와 사이트 화면(`site.css`)은 아직 ds.json 의 `--ds-*` 를 쓴다. 포커스 링 두께·간격은 KRDS 에 정의가 없어 임시값이다.
- 컴포넌트 CSS 는 `--krds-*` 를 쓰고 `--cs-*` 로 직접 옮기지 않았다. 나중에 매핑할 때 `--krds-*` 이름을 `--cs-color-*` 로 바꾸면 된다.
- 셀렉트 열림 목록은 모양만 있고 열고 닫는 동작은 없다. 날짜·검색 등 다른 입력 컴포넌트는 없다.
- 템플릿 3종(Form, Form Grid, List)만 있다. 갤러리의 "준비 중" 카드(Dashboard, Wizard, Chat)는 `COMING_SOON`.
- 일부 값(최대 폭 480/1040, 사이드바 320, 760 브레이크포인트)은 템플릿에 직접 적혀 있고 토큰이 아니다.
- Figma 프레임 생성은 지침 문서만 있고 실제로 돌려 확인하지 않았다.
