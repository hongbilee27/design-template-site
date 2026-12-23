# Design Template Site

화면 유형별 **규칙·토큰·참고 코드**를 담은 템플릿 사이트입니다.
템플릿 상세 페이지의 **URL 복사**를 Claude Code에 붙여넣으면 HTML 프로토타입이나 Figma 프레임을 만들 수 있습니다.

```
<템플릿 URL> 이 템플릿을 사용해서 이벤트 결제 페이지를 단일 HTML 프로토타입으로 만들어줘.
<템플릿 URL> 이 템플릿으로 이벤트 결제 페이지를 Figma 프레임으로 만들어줘.
```

## 바로 시작하기 (누구나, 어디서나)

필요한 것: Python 3 (외부 패키지 없음).

```sh
git clone <이 저장소 주소>
cd <폴더>
python3 build.py                  # 생성 파일 만들기 (ds.json → 토큰·페이지)
python3 -m http.server 8787       # http://localhost:8787 에서 확인
```

## 구조

| 파일 | 역할 | 직접 수정 |
|---|---|---|
| `ds.json` | 디자인 토큰 원본 (Token Studio 에서 내보낸 파일) | **예** — 값을 바꾸면 전체가 바뀜 |
| `templates_data.py` | 템플릿 내용 (규칙, 구조 표, 코드, Figma 지침) | **예** — 템플릿 추가·수정 |
| `color-system/` | 색 원본. `value-set.tokens.json`(원시 팔레트), `mode/light.tokens.json`(라이트)·`mode/high-contrast.tokens.json`(다크)(시맨틱 187색 + 숫자 8개) | **예** — 색을 바꿀 때 이 파일을 교체 |
| `krds.json` | KRDS(Figma 커뮤니티 파일)에서 읽은 컴포넌트 토큰. 색은 `color-system/` 의 같은 이름 토큰을 가리키고, 간격·크기 같은 숫자는 여기가 원본 | **예** — KRDS 값이 바뀌면 |
| `assets/icons/` | KRDS 아이콘 SVG 9개 (화살표, 체크, 다운로드, 메시지) | 예 |
| `components_data.py` | 공통 컴포넌트 목록 (미리보기, 사용 규칙, 클래스) | **예** — 컴포넌트 추가·수정 |
| `kit.css` | 공통 컴포넌트의 CSS. 컴포넌트 페이지의 토큰 표가 여기서 자동으로 만들어짐 | 예 |
| `site.css`, `site.js` | 사이트 자체 화면과 동작 | 예 |
| `build.py` | 위 파일들로 아래 생성물을 만드는 스크립트 | 필요할 때 |
| `labels.json` | 토큰 한글 설명 | 필요할 때 |
| `tokens.css`, `index.html`, `components.html`, `colors.html`, `components.md`, `start.html`, `templates/*`, `SKILL.md`, `llms.txt` | **생성물** | **아니오** — `build.py` 가 덮어씀 |

## 자주 하는 작업

**토큰 바꾸기** — Token Studio 에서 `ds.json` 을 내보내 이 폴더의 `ds.json` 을 교체하고 `python3 build.py`.
모든 템플릿의 색·간격·반경이 새 값으로 다시 만들어집니다. (스키마가 다른 파일을 넣으면 `build.py` 가 오류로 알려줍니다.)

**템플릿 추가하기** — `templates_data.py` 에 항목 하나를 추가하고 `TEMPLATES` 목록에 넣은 뒤 `python3 build.py`.
항목의 필드: `id`, `name`, `desc`, `intent`, `structure`, `states`, `markup`, `css`, `script`, `figma`.
문장 안의 `{{space-text-gap}}` 은 빌드할 때 현재 토큰 값(예: `6px`)으로 바뀝니다.
색·간격은 `var(--ds-…)` 만 쓰세요. 없는 토큰을 쓰면 빌드가 실패합니다.

**KRDS 컴포넌트 추가하기** — Figma MCP 로 변수와 상태별 값을 읽어 `krds.json` 에 넣고(`figma` 필드에 변수 이름), `kit.css` 에서 `var(--krds-…)` 로 쓴 뒤 `components_data.py` 에 `krds=[(이름, 노드ID)]` 와 함께 항목을 추가합니다.

**컴포넌트 추가하기** — `kit.css` 에 클래스를 만들고 `components_data.py` 에 항목(`classes`, `demos`, `notes`)을 추가한 뒤 `python3 build.py`. 토큰 표는 `kit.css` 에서 자동으로 만들어집니다.

**Claude Code 스킬 설치** — 시작하기 페이지(`start.html`)에서 설치 명령을 복사합니다. 한 번만 하면 됩니다.

## 사이트 공개 (GitHub Pages)

`.github/workflows/pages.yml` 이 `main` 에 push 할 때마다 `build.py` 를 실행해 Pages 에 배포합니다.
저장소 **Settings → Pages → Source: GitHub Actions** 로 한 번 켜 주세요.
공개되면 템플릿 URL(`https://<계정>.github.io/<저장소>/templates/form.html`)을 Claude Code 에 바로 줄 수 있습니다.

> 무료 계정에서 Pages 는 **공개(Public) 저장소**에서만 동작합니다. 비공개로 두려면 로컬 서버를 쓰거나 유료 플랜이 필요합니다.

## 이어서 작업하는 사람에게

Claude Code 로 이어 갈 때는 이 저장소 폴더에서 실행하면 `CLAUDE.md` 가 규칙과 순서를 알려 줍니다.
