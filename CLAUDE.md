# Design Template Site — 작업 안내 (Claude Code용)

URL로 AI에게 전달하는 디자인 템플릿 사이트. 정적 파일만 있고 서버·외부 패키지가 없다. 빌드는 `python3 build.py` (Python 3, 표준 라이브러리만 사용).

## 반드시 지킬 것

- **생성물은 직접 고치지 않는다.** `tokens.css`, `index.html`, `components.html`, `components.md`, `start.html`, `templates/*`, `SKILL.md`, `llms.txt` 는 `build.py` 가 덮어쓴다. 고칠 곳은 `ds.json`, `templates_data.py`, `components_data.py`, `kit.css`, `site.css`, `site.js`, `build.py`.
- 변경 후에는 항상 `python3 build.py` 를 실행하고, 생성물까지 함께 커밋한다. (GitHub Pages 가 빌드하지만 저장소만 받아 쓰는 사람도 있다.)
- 템플릿과 `kit.css` 에서 색·간격·반경·글자 크기는 `var(--ds-…)` 토큰만 쓴다. hex 값과 px 직접값 금지. `build.py` 는 없는 토큰을 쓰면 실패하도록 되어 있다.
- 토큰 값을 바꾸는 방법은 `ds.json` 교체뿐이다. `ds.json` 은 같은 팀의 Token Studio 가 내보내는 형식이다. 키를 추가·삭제하지 않는다.
- KRDS 컴포넌트의 색·간격·크기는 `var(--krds-*)` 만 쓴다(값은 `krds.json`). 아이콘은 `assets/icons/*.svg` 를 CSS mask 로 칠한다.
- 컴포넌트는 `kit.css` 의 클래스와 `components_data.py` 의 항목이 짝이다. `kit.css` 를 고치면 컴포넌트 페이지의 토큰 표도 같이 바뀐다. 클래스를 추가하면 `components_data.py` 의 `classes` 에도 넣는다.
- 템플릿마다 구조 표(`structure`)의 6요소, 사용 토큰 표, 상태, Figma 지침을 빠뜨리지 않는다.

## 구조

`ds.json` → `build.py` → `tokens.css` / 페이지 / `.md` / `SKILL.md`. 자세한 표는 `README.md`.

## 검증 방법

브라우저에서 `python3 -m http.server 8787` 로 열어 갤러리, 상세(Preview/Usage/Code 탭), 라이트·다크, 모바일 390 전환을 확인한다. 템플릿 코드에 hex 값이 없는지 `grep -n "#[0-9a-fA-F]\{3,6\}" templates_data.py` 로 확인한다.

## 아직 안 된 것

- KRDS 값으로 바꾼 컴포넌트는 Button, Field, Select·Input, Checkbox·Radio 4종뿐이다. Chip, Badge, Card, Divider 는 아직 이전 `--ds-*` 토큰을 쓴다. Table, Tabs, Modal, Toast 등은 없다.
- KRDS 파일에는 다크 값이 없어서 `krds.json` 의 `dark` 는 ds.json 에서 파생했다(사람이 정한 값이 아니다). 포커스 링 두께·간격도 KRDS 에 정의가 없어 임시값이다.
- 셀렉트 열림 목록은 모양만 있고 열고 닫는 동작은 없다. 날짜·검색 등 다른 입력 컴포넌트는 없다.
- 템플릿 3종(Form, Form Grid, List)만 있다. 갤러리의 "준비 중" 카드(Dashboard, Wizard, Chat)는 `COMING_SOON`.
- 일부 값(최대 폭 480/1040, 사이드바 320, 760 브레이크포인트)은 템플릿에 직접 적혀 있고 토큰이 아니다.
- Figma 프레임 생성은 지침 문서만 있고 실제로 돌려 확인하지 않았다.
