# docs/ 색인

`docs/`는 플러그인을 고치는 사람을 위한 자료다. 플러그인을 쓰는 법은 저장소 루트의 [README.md](../README.md)(영어)와 [README.ko.md](../README.ko.md)(한국어)에 있다. `docs/`는 어떤 설치 경로로도 플러그인에 실려 가지 않는다. 설치되는 것은 생성물 `plugins/unknowns/`와 그것으로 만든 두 릴리스 zip뿐이다. 다만 공개 저장소에 있고, GitHub Pages가 `main` 브랜치의 `/docs`를 게시하므로 index.html뿐 아니라 `docs/`의 Markdown 파일도 웹에 공개된다. 누구나 읽을 수 있다는 전제로 쓴다.

## 지금 쓰는 파일

| 파일 | 무엇 | 언어 | 언제 고치나 |
|------|------|------|------------|
| [handoff.md](handoff.md) | 다음 세션이 출발하는 곳: 상태, 남은 일(열린 일을 추적하는 유일한 표), 1.0.x에서 본 결함과 지켜볼 것, 판정과 릴리스, 다른 곳에 없는 소유자 결정, 브랜치 규칙 | 한국어 | 릴리스 뒤마다 상태를 git·태그·릴리스와 맞춰 새로 쓴다. 끝난 일은 `CHANGELOG.md`와 `IMPLEMENTATION_NOTES.md`로 보낸다 |
| [skill-authoring-guide.md](skill-authoring-guide.md) | Anthropic 스킬 작성 모범 사례를 이 저장소의 규칙·검사에 하나씩 대응시킨 표, 지원 모델과 effort, 스킬 변경 체크리스트 | 영어 | 공식 문서, 지원 모델, 판정 방법이 바뀔 때 |
| [trigger-matrix.md](trigger-matrix.md) | 스킬마다 무엇에 로드되는지(description의 게이트), 길이, 측정, 경계 | 한국어 | description이 바뀔 때. 문서 안 "갱신 방법"의 `python3` 블록을 저장소 루트에서 돌린다 |
| [talk-source.md](talk-source.md) | 원 강연과 "Know your unknowns" 예시 11개를 플러그인 구성 요소에 대응시킨 표, 예시별 원문 프롬프트와 출처, 설계에서 더한 것 | 영어 | 원문을 다시 대조할 때, 스킬 이름이나 하는 일이 바뀔 때(두 README가 원문과 다른 점을 이 파일로 안내한다). 스킬 본문은 이 파일을 읽지 않는다 |
| [index.html](index.html) | GitHub Pages 소개 페이지: 설치, 시작 질문, 작업 방식 | 영어 | README의 스킬 목록이나 설치 경로가 바뀔 때 |

`tests/test_renamed_skills.py`는 이 색인과 handoff.md, skill-authoring-guide.md, trigger-matrix.md, talk-source.md, index.html을 지금 상태를 말하는 문서로 보고 옛 스킬 이름이 남아 있지 않은지 검사한다.

## 언어

`AGENTS.md`의 "Languages"를 따른다. `docs/`와 기록에서 한국어로 남는 것은 아래뿐이다(README.ko.md는 README.md의 한국어판).

| 범위 | 언어 | 까닭 |
|------|------|------|
| `docs/handoff.md` | 한국어 | 소유자가 읽고 고치는 인계 문서로, `AGENTS.md`가 정한 예외 |
| 이미 한국어인 문서와 기록(이 색인, trigger-matrix.md, 2026-10-26 전 `IMPLEMENTATION_NOTES.md` 항목) | 한국어 그대로 | 번역하지 않는다. 안을 고칠 때도 그 파일의 언어로 써서 파일마다 한 언어를 지킨다. 두 언어가 섞인 문서는 날짜별 기록인 `IMPLEMENTATION_NOTES.md` 하나다(한국어 eval 케이스와 그 자료는 문서가 아니라 시험 자료다) |

스킬 description은 영어로만 쓰고, 한국어 요청에 뜨는지는 eval로 잰다([trigger-matrix.md](trigger-matrix.md)의 "한국어 문구"). 답을 어느 언어로 하는지는 배포 텍스트가 정하지 않는다. 지금 스킬 본문에는 산출물 언어를 정하는 문장이 없고, 답의 언어를 채점하는 eval도 없다.

## 트리에서 지운 파일

아래 파일은 2026-12-09에 트리에서 지웠다(소유자 승인). 모두 지금 플러그인에 없는 기능이나 오래전 description을 잰 동결 기록이었다. 내용은 커밋 `400af13`에 그대로 있고, 경로 앞에 `https://github.com/ajitta/know-your-unknowns/blob/400af13/`를 붙이면 열린다. 날짜가 붙은 기록(`CHANGELOG.md`, `IMPLEMENTATION_NOTES.md`)은 옛 경로를 그대로 인용하며, 그 인용은 이 커밋을 가리키는 것으로 읽는다.

| 지운 경로 | 무엇이었나 | 인용하는 곳 |
|------|------|------|
| `docs/open-questions.md` | 0.9.2까지의 결정 기록과 재검증 대기(2026-11-24 동결) | CHANGELOG, IMPLEMENTATION_NOTES |
| `docs/protocol-alignment.md` | 인간-AI 협업 프로토콜 대조의 격차 G1–G7(0.8.0까지 반영) | CHANGELOG, IMPLEMENTATION_NOTES |
| `docs/value-contract.md` | 이 플러그인 자신의 가치 계약(0.11.0부터 데이터 원천 없음) | 두 README 머리의 측정 상태 줄(커밋 고정 링크), CHANGELOG, IMPLEMENTATION_NOTES |
| `docs/value-scorecard.md` | 가치 계약의 사용 기록(마지막 행 2026-09-20) | CHANGELOG, IMPLEMENTATION_NOTES |
| `docs/trigger-eval-v0.3.0.md`, `-v0.5.1.md`, `-v0.7.1-opus-5-5.md` | 각 버전 description의 트리거 측정 | CHANGELOG, IMPLEMENTATION_NOTES, `evals/README.md`, `evals/run-manual.py` 머리 주석 |
| `docs/trigger-eval-crowd-2026-09-30.md` | 스킬 목록 예산이 넘칠 때의 첫 트리거 측정(영어 11건 중 9건) | 두 README의 문제 해결 절(커밋 고정 링크), `evals/README.md`, CHANGELOG |
| `docs/intent-report-v0.2.0.html`, `-v0.3.0.html` | v0.2.0·v0.3.0 의도 부합성 검증 리포트(약 200 KB) | CHANGELOG, IMPLEMENTATION_NOTES |
| `docs/features/agent-collision/` | 0.9.2 두 에이전트의 가로챔 수정에 대한 라우팅 측정과 하네스 | CHANGELOG, IMPLEMENTATION_NOTES, `tests/test_agent_descriptions.py` 머리 주석, `neg-unnamed-*` 채점기 셋 |
| `docs/features/html-page-template/` | 0.9.0 페이지 템플릿의 출력 토큰 측정(템플릿은 0.10.0에서 제거) | CHANGELOG |
| `docs/features/concise-plugin-text/` | 0.8.3 텍스트 간결화 측정. "목표와 돌려주는 것을 말하는 문장은 중복처럼 보여도 남긴다" 규칙의 근거(06-results.md) | CHANGELOG, IMPLEMENTATION_NOTES, handoff.md "다른 곳에 없는 소유자 결정" |
| `docs/research-know-your-unknowns.md` | 원문 페이지 조사와 대조 분석(2026-07). 7–8절은 v0.1.2·v0.2.0 플러그인을 설명했다. 2026-12-18에 지웠고(소유자 승인) 커밋 `7ad3fef`에 있다 | CHANGELOG, IMPLEMENTATION_NOTES |

## 그 밖에 알아 둘 것

- 저장소 루트의 `IMPLEMENTATION_NOTES.md`는 이 플러그인이 자기 작업에 남긴 deviation 기록이다. 2026-10-26 항목부터 영어, 그 전은 한국어다. 열린 일은 [handoff.md](handoff.md)의 남은 일 표 하나에서만 추적한다.
- 측정 결과를 어디에 어떻게 적는지는 `evals/README.md`의 "Recording results"를 따른다.
