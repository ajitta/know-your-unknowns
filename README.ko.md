# know-your-unknowns

**Language**: [English](README.md) | 한국어

> 지도는 영토가 아니다 — 그 간극이 당신의 unknowns다.

**강한 모델의 병목은 모델이 아니라, 지도(계획)와 영토(실제 상황: 규칙·사람·자료·제약)를 일치시키는 일이다.** 그 간극의 일부는 당신이 모르는 것, 일부는 AI가 당신의 상황에 대해 모르는 것이고, 가장 넓은 부분은 둘 다 아직 모르는 것입니다. 이 플러그인은 그 간극을 찾는 비용이 쌀 때, 작업 전·중·후에 걸쳐 찾기 위한 것입니다. 분야는 가리지 않습니다 — 지원사업, 규정, 행사, 연구, 채용, 코드베이스. 스킬 하나 `unknowns`와 그것이 실행하는 함수 열 개로 되어 있습니다: 스킬 11종과 Claude Code 에이전트 2종.

구체적으로 얻는 것:

- 당신과 AI가 몰랐던 것을 넘긴 뒤가 아니라 **작업을 시작하기 전에** 발견합니다.
- 산출물만이 아니라 당신이 원하던 성과로 작업을 판단합니다: 작업을 주고 부르면 `unknowns`는 결과가 성과를 이뤘는지 당신에게 묻는 것으로 끝납니다.
- 부르지 않으면 어떤 스킬도 시작되지 않도록 했습니다(측정한 것은 FAQ에 있습니다). 자기 종류의 빈틈이 없는 요청에 불린 함수는 요청을 그냥 합니다. 결과가 무게를 가지는 요청 전에 짧은 되읽기를 받으려면 시나리오 A를 보세요.
- 산출물은 **대화의 마크다운**으로, 또는 필요한 형태가 파일이면 파일로 나옵니다. 모르고 따르면 일이 잘못될 만한 곳에서는 당신이 말한 것, AI가 가정한 것, 기억에서 나와 확인하지 않은 것, 자료에 나오지 않는 것을 보통 말로 밝힙니다.
- 작업이 계획에서 벗어나면 deviation-log 함수가 이탈마다 나중에 열어 볼 수 있는 파일에 기록합니다. 부를 때 실행되고, 저절로 시작되지는 않습니다.

> **측정 상태: 미측정(unmeasured).** 가치 계약([`docs/value-contract.md`](https://github.com/ajitta/know-your-unknowns/blob/400af13/docs/value-contract.md), 0.11.0부터 기록, 1.1.0 뒤 트리에서 지움)은
> 이 플러그인이 "사용자가 몰랐던 것을 드러내고 **그것이 결정을 바꿀 때**"만 제 값을 한다고
> 못 박았습니다. 플러그인은 이를 세션 안에서 측정하는 장치를 싣지 않으므로, 위 항목들은
> 측정된 결과가 아니라 설계 의도입니다.

Thariq Shihipar(Anthropic, Claude Code 팀)의 방법론을 패키징했습니다. 두 자료가 원 출처입니다: 강연 **"Field Guide to Fable"**(AI Engineer World's Fair 2026 키노트)과 예시 모음 **"Know your unknowns"**(11개 인터랙티브 예시) — https://thariqs.github.io/html-effectiveness/unknowns/. 함수 열 개가 원문 11개 예시를 모두 커버합니다(prototypes가 2개를 커버, `unknowns`는 원문 대응이 없는 호출자). 사실검증 상세는 [`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md) 참조.

1.2.0부터 스킬 텍스트는 당신이 무엇을 바라는지, AI가 스스로는 들여다보지 않는 어디를 봐야 하는지, 당신이 무엇을 받는지를 말하고, claude-opus-5-6이 시키지 않아도 하는 것은 뺐습니다. 그래서 스킬 열한 개 가운데 여덟 개가 약 12,400단어에서 약 5,800단어로, 에이전트 둘은 약 3,300단어에서 약 1,100단어로 줄었습니다. 여덟 개는 저마다 1.1.4 텍스트, 그리고 플러그인 없이 한 같은 요청과 나란히, 텍스트를 쓸 때 보지 않은 대화에서 판단했습니다. blindspot, buy-in, interview는 더 짧은 텍스트가 통과하지 못해 1.1.4 텍스트를 그대로 씁니다. 1.0.0부터 1.1.4까지 각 스킬 텍스트는 함수로 쓰여 있었습니다: 무엇을 위한 것인지, 무엇을 가지고 일하는지, 순서가 중요한 곳의 단계, 무엇을 돌려주는지, 그리고 모델이 방법을 스스로 판단하는 데 필요한 근거. 텍스트는 2026-12-08에 Anthropic의 스킬 작성 모범 사례에 맞춰 다시 썼고(1.1.0), 2026-12-09에 새 문장으로 다시 말했으며(1.1.1), 1.1.2에서 buy-in과 `unknowns`가 확인을 independent-reviewer에 넘기는 조건이 바뀌었습니다. 다시 쓴 뒤로 릴리스한 텍스트를 돌린 것은 모두 claude-opus-5-5입니다: 1.1.0에서는 바뀐 설명들의 라우팅 케이스, 그리고 buy-in과 quiz를 1.0.3 텍스트와 짝지은 실행. 1.1.1에서는 릴리스 뒤에 열세 텍스트를 각각 그 텍스트의 기준을 적어 둔 과제로 한 번씩, tweakable-plan, scout, buy-in, quiz를 1.1.0과 짝지은 실행, 그리고 eval 스위트의 `trigger-*` 케이스 22개를 사본으로 돌린 실행. 1.1.2에서는 buy-in을 1.1.1과 짝지은 실행. 텍스트를 한 번 돌린 것은 눈에 띄는 고장만 보여 줄 뿐 그 이상을 재지 않습니다. 실행마다의 수치와 한계는 `CHANGELOG.md`에 있습니다. 2026-12-25에는 1.1.2 텍스트를 claude-opus-5-6에서 돌렸고(스킬마다 medium effort로 두 번 이상, 일부는 high로도), 1.1.3은 interview의 한 문장을 high에서 1.1.2와 짝지어 판단해 바꾼 판이고, 1.1.4는 blindspot과 tweakable-plan에 한 문장씩을 high에서 1.1.3과 짝지어 판단해 더한 판입니다. 텍스트는 claude-fable-5-2, high effort를 전제로 썼고, 그날부터는 claude-opus-5-6, high effort를 대상으로 합니다.

---

## 목적: 당신과 AI가 아는 것의 세 칸

모든 작업에는 아는 쪽이 둘 있습니다. 당신과 AI입니다. 이 플러그인은 조하리의 창(Johari window)의 네 칸(열린 칸, 보이지 않는 칸, 숨겨진 칸, 미지의 칸)을 빌려 옵니다. 변형해서 "나"는 당신, "타인"은 AI, 아는 대상은 그 작업입니다. 그중 세 칸을 다룹니다. 분야는 가리지 않습니다. 연구, 정책, 행사, 채용, 개인적 결정, 그리고 코드도 그중 하나입니다.

| 당신 : AI | 플러그인 없이 | 함수가 하는 일 | 함수 |
|---|---|---|---|
| 앎 : 앎 — 둘 다 앎 | 요청이 자명하고 AI가 그냥 잘 합니다. | 없음. 부르지 않으면 어떤 스킬도 시작되지 않고, 이런 요청에 불린 함수는 그냥 합니다. 무게 있는 요청 전의 되읽기는 시나리오 A의 한 줄로 받습니다. | — |
| 모름 : 앎 — 당신은 모르고 AI는 앎 | AI가 제대로 만들어도 당신(또는 승인할 사람)이 판단하지 못합니다. | 당신이나 승인자가 모르는 것을 드러냅니다. | teach-me, quiz, buy-in |
| 앎 : 모름 — AI는 모르고 당신은 앎 | 당신이 계속 AI를 고쳐 가며 결과를 끌어냅니다. | 결정 전에 AI가 모르거나 판단할 수 없는 것을 묻거나 되읽어 확인합니다. | interview, reference |
| 모름 : 모름 — 둘 다 아직 모름 | 산출물은 나와도 원하던 성과일 가능성은 낮습니다. 가장 넓은 칸입니다. | 양쪽의 미지를 드러냅니다: 당신의 것과 AI 자신의 것. | blindspot, brainstorm, prototypes, deviation-log, tweakable-plan |

`unknowns`는 세 칸 모두를 다룹니다: 어느 빈틈이 중요한지 판단하고 그 빈틈을 위한 함수를 부릅니다. **산출물(output)**은 AI가 만든 것이고, **성과(outcome)**는 당신이 실제로 이루려던 것입니다. 결과가 완료 조건을 모두 채워도 성과를 놓칠 수 있으므로, 작업을 주고 부른 `unknowns`는 결과가 성과를 이뤘는지 당신에게 묻는 것으로 끝납니다.

---

## 빠른 시작

Claude Code 세션 안에서 마켓플레이스로 설치합니다:

```
/plugin marketplace add ajitta/know-your-unknowns
/plugin install unknowns@know-your-unknowns
```

새 세션을 시작하거나 `/reload-plugins` 후, 로드되었는지 확인합니다:

```
/unknowns:unknowns
```

답이 함수 열 개가 각각 무엇을 위한 것이고 어떻게 부르는지를 몇 줄로 알려 주면 로드된 것입니다. 그다음부터는:

- 분야와 상관없이 크고 낯선 작업 → `unknowns로 같이 진행해줘: <작업 설명>`. Claude가 가리킨 자료를 읽고, 당신만 알 수 있는 것을 먼저 묻고, 당신이 무엇을 바란다고 이해했는지 고칠 수 있게 말한 뒤, 성과 확인까지 작업을 끌고 갑니다.
- 특정 기법만 필요 → 요청에 "unknowns"라는 단어와 원하는 것을 넣습니다. 예: `unknowns로 이 보고서 퀴즈 내줘`. 슬래시 형식(`/unknowns:quiz`)도 됩니다.
- 여러 개를 순서대로 → 이름을 대면 됩니다: `unknowns: 사각지대 조사하고, 거기서 남은 것을 인터뷰해줘`. 앞의 결과를 당신에게 보여 준 뒤에 다음 것이 그 위에 쌓습니다.
- "unknowns"도 슬래시도 없으면 `계획 세워줘`, `가르쳐줘`, `퀴즈 내줘` 같은 일상 요청에는 스킬 없이 평소대로 답합니다. 함수 다섯 개는 자기 이름표로도 시작됩니다: "blind spot pass", "divergent prototypes", "tweakable plan", "deviation log", "buy-in doc". 같은 이름표를 다른 말로 해도(`이탈 기록해줘`, `사각지대 조사해줘` 같은 번역) 그 함수가 시작될 수 있습니다.

나머지 설치 경로(클론·개별 복사·데스크톱)는 아래 [설치](#설치)에 있습니다.

---

## 스킬 한눈에 보기

원문 11개 예시 커버 — prototypes가 2개 커버, `unknowns`가 나머지를 부릅니다.

| 시점 | 스킬 | 칸 | 받는 것 | 원문 예시 |
|---|---|---|---|---|
| 전 | `blindspot` | 둘 다 모름 | 물어볼 줄 몰랐던, 영토에 있는 것 → 그것을 담아 다시 쓴 당신의 요청(프롬프트) | Blindspot Pass |
| 전 | `teach-me` | 당신이 모름 | 작업이 달려 있는 용어와 결과를 판단하는 법 → 그 용어로 다시 쓴 당신의 요청 | Teach Me My Unknowns |
| 전 | `interview` | AI가 모름 | 당신의 결정과 당신만 아는 사실, 당신의 말 그대로 → 작업 프롬프트 | The Interview |
| 전 | `prototypes` | 둘 다 모름 | 정말로 다른 버전들 → 당신의 반응이 이끈 완성본 | Four Design Directions / Mock |
| 전 | `brainstorm` | 둘 다 모름 | 오늘 오후부터 분기짜리 베팅까지의 방법들 → 고른 것의 상세 | Brainstorm the Intervention |
| 전 | `reference` | AI가 모름 | 레퍼런스를 AI가 어떻게 읽었는지, 부분별로, 당신이 고칠 수 있게 → 당신의 자리에 맞게 만든 실물 | Point at a Reference |
| 전 | `tweakable-plan` | 둘 다 모름 | 당신이 바꿀 만한 결정이 앞에 오는 계획 | The Tweakable Plan |
| 중 | `deviation-log` | 둘 다 모름 | 작업이 계획을 떠난 곳의 기록 | Implementation Notes |
| 후 | `quiz` | 당신이 모름 | 작업의 어느 부분을 당신이 책임지고 답할 수 있는지, 어디를 다시 읽을지 | Quiz Me Before I Merge |
| 후 | `buy-in` | 당신이 모름 | 승인자에게 근거로 답하고 열린 항목을 밝히는 문서 | The Buy-In Doc |
| 전체 | `unknowns` | 세 칸 모두 | 호출자: 함수 하나, 순서대로 여러 개, 또는 성과 확인까지 끌고 가는 작업 | — |

---

## 설치

플러그인은 `unknowns`입니다. 요청에 "unknowns"를 넣거나 슬래시 형식을 씁니다: Claude Code는 `/unknowns:<skill>`, Codex는 `$unknowns:<skill>`. 둘 다 없는 일상 요청에는 스킬 없이 평소대로 답합니다.

**소유자가 0.12.2에서 확인함(2026-10-28):** claude.ai의 Add marketplace 설치(Claude 모바일 앱에도 이어짐), ChatGPT zip 업로드와 ChatGPT 모바일에서 스킬 호출. **소유자가 0.14.0에서 확인함(2026-11-26):** claude.ai Add marketplace 설치, Codex CLI 마켓플레이스 설치, ChatGPT 데스크톱 마켓플레이스 설치(셋 다 플러그인이 설치되고 주 스킬이 시작됨), Claude 데스크톱, 그리고 0.14.0의 ChatGPT zip 업로드. **소유자가 1.0.0에서 확인함(2026-12-02):** Claude Code, claude.ai, Claude 데스크톱의 설치. **소유자가 아직 확인하지 않음:** claude.ai zip 업로드(마켓플레이스 경로를 쓰면 필요 없음), 1.0.0에서의 Codex CLI·ChatGPT 데스크톱 마켓플레이스 설치, ChatGPT zip 업로드, ChatGPT 모바일과 Claude 모바일 앱, 그리고 1.0.1과 그 뒤 모든 버전에서의 모든 경로. 소유자 확인이 아닌 기록된 자동 실행: 0.10.0, 0.12.1, 0.12.3, 0.13.0–0.13.4에서 이 플러그인을 쓴 Codex CLI 실행과, 0.13.2부터 1.0.3까지 모든 릴리스(1.0.2는 따로 릴리스하지 않고 병합만 했습니다)와 1.1.2, 1.1.3에서 두 마켓플레이스(이 저장소와 `ajitta/claude-plugins`)로부터 빈 Claude Code 설정에 설치한 것이 있습니다(1.1.0과 1.1.1에는 그런 실행의 기록이 없습니다). `CHANGELOG.md`를 보세요.

**모델:** 2026-12-25부터 텍스트의 대상은 claude-opus-5-6, high effort이고, 변경을 판단하는 실행도 거기서 합니다. 그 모델의 기본값은 medium이며, 그날의 첫 실행들은 대부분 medium으로, 나중 실행들은 high로, 일부는 xhigh로 했습니다. 1.0.0의 텍스트는 claude-fable-5-2, high effort를 전제로 썼고 그 릴리스를 위해 Claude Code에서 그 모델로 돌렸습니다. 2026-12-08부터 2026-12-25까지는 변경을 claude-opus-5-5, high effort로 판단했습니다. 다른 모델과 effort 수준에서도 플러그인은 로드되지만 약속하는 것은 없으며, 릴리스 때 GPT 6.2 Sol로 하는 확인은 더 하지 않습니다.

### claude.ai 웹과 Claude 데스크톱

1. Customize › Plugins › Add › Add marketplace에서 `ajitta/know-your-unknowns`를 입력합니다.
2. Discover에서 `unknowns` 플러그인을 선택하고 Add를 누릅니다. 마켓플레이스만 추가하면 플러그인은 설치되지 않습니다.
3. 요청에 "unknowns"를 넣습니다. 예: `unknowns로 지원사업 신청서 사각지대 조사해줘`.

1·2단계 대신 Customize › Plugins › Add › Upload plugin에서 [know-your-unknowns.zip](https://github.com/ajitta/know-your-unknowns/releases/latest/download/know-your-unknowns.zip)을 올려도 됩니다. Skills가 아니라 Plugins 업로드를 쓰세요. [Claude 공식 설치 안내](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)는 웹·데스크톱 플러그인이 계정에 저장되고 지원 표면에 따라온다고 설명합니다. 이 플러그인에서 소유자는 Add marketplace 경로를 쓰며 이 경로가 모바일 앱까지 이어지므로 zip 업로드는 필요 없습니다. zip 업로드 경로와 데스크톱 동기화는 아직 확인하지 않았습니다.

### Claude 모바일

1. 위 절차대로 claude.ai 웹에 플러그인을 설치합니다.
2. 같은 계정의 모바일 앱을 열고 요청에 "unknowns"를 넣습니다.
3. 답이 그 함수가 하는 일을 하는지 확인합니다. 소유자는 0.12.2의 Add marketplace 설치로 이 경로가 된다고 보고했습니다(2026-10-28). zip 업로드는 필요 없습니다.

### Claude Code

1. Claude Code 세션 안에서 실행합니다:

   ```
   /plugin marketplace add ajitta/know-your-unknowns
   /plugin install unknowns@know-your-unknowns
   ```

2. 새 세션을 시작하거나 `/reload-plugins`를 실행합니다.
3. `/unknowns:unknowns`를 호출해 함수 열 개가 무엇을 위한 것인지 알려 주는지 확인합니다.

### Codex CLI

1. 마켓플레이스와 플러그인을 추가합니다:

   ```
   codex plugin marketplace add ajitta/know-your-unknowns
   codex plugin add unknowns@know-your-unknowns
   ```

2. `$unknowns:unknowns`처럼 스코프가 있는 스킬 이름 뒤에 작업을 적어 요청합니다.
3. 답을 확인합니다. 소유자가 0.14.0에서 이 경로를 확인했습니다(2026-11-26).

### ChatGPT 데스크톱(Codex 포함)과 모바일

소유자가 0.12.2에서 zip 업로드와 ChatGPT 모바일의 스킬 호출을 확인했습니다(2026-10-28). 데스크톱 마켓플레이스 경로는 소유자가 0.14.0에서 확인했습니다(2026-11-26).

1. **웹에서 zip 업로드(웹·모바일).** [know-your-unknowns-openai.zip](https://github.com/ajitta/know-your-unknowns/releases/latest/download/know-your-unknowns-openai.zip)을 내려받아 chatgpt.com의 플러그인 zip 업로드로 올립니다. 플러그인은 계정에 저장되어 ChatGPT 웹·모바일에서 사용합니다. 이 zip에는 OpenAI 매니페스트·스킬·목록용 자산이 들어 있습니다. 업로드는 자동으로 갱신되지 않으므로 새 릴리스마다 다시 올립니다.
2. **데스크톱 앱에서 마켓플레이스 추가.** 앱의 Codex 플러그인 화면에서 GitHub 마켓플레이스 `ajitta/know-your-unknowns` 또는 로컬 클론을 추가하고 `unknowns`를 선택해 설치합니다. 이 경로는 데스크톱 앱의 로컬 Codex 폴더에 설치하며 웹·모바일용 계정에 저장되지 않습니다. 업데이트는 마켓플레이스로 받습니다.

### Windows

1. 위에서 사용하는 호스트의 경로를 같은 패키지로 따릅니다.
2. 설치된 플러그인은 지시문과 목록용 자산만 싣기 때문에 Python이나 셸이 필요 없습니다.
3. 소스에서 빌드하는 개발자에게는 Python이 필요합니다. 아래 개발 명령의 `python3` 대신 `py -3`을 쓰세요. Windows 호스트 안에서의 플러그인 동작은 Claude Code에서만 돌려 보았습니다.

### 표면별 지원

- 스킬 11종은 모두 대화에 마크다운을 내고, 파일을 쓸 수 있고 그것이 필요한 형태면 파일로도 줍니다. 당신은 자기 말로 반응합니다.
- 이름 있는 에이전트 2종은 Claude Code에서 실행되고, Anthropic의 [플러그인 문서](https://claude.com/docs/plugins/platform-support)에 따르면 Cowork에서도 실행됩니다(이 플러그인으로는 아직 확인하지 않음). claude.ai 웹·데스크톱 앱·모바일의 채팅은 에이전트를 시작할 수 없습니다. 에이전트를 시작할 수 없는 곳에서는 어시스턴트가 읽기를 직접 합니다. independent-reviewer 에이전트를 시작할 수 없는 곳에서는, 다른 에이전트는 시작하지만 이 플러그인의 에이전트는 없는 호스트도 포함해, 어시스턴트가 확인을 직접 하고 그렇다고 밝히며, 자신이 만든 작업의 확인은 만든 쪽 자신의 확인이라고 밝힙니다. 기록된 Codex 실행에서처럼 호스트가 reviewer 대신 띄우는 일반 하위 에이전트에는 independent-reviewer 에이전트의 지침이 없으므로 이 확인이 아닙니다.
- 어떤 표면에서도 설치된 패키지에 훅이나 스크립트는 없습니다. 실행해 봐야 하는 버전이나 대화에서 읽기에 너무 긴 버전은 호스트가 지원하면 파일로 씁니다.
- 이탈 기록은 파일을 쓸 수 있으면 나중에 열어 볼 수 있는 파일입니다. 파일 이름은 당신이 정한 것, 작업이 이미 쓰는 것, 또는 계획 옆에 새로 만든 것입니다. 쓸 수 없으면 항목을 저장할 형식 그대로 답에 줍니다.
- quiz는 작업에서 찾은 잘못을 첫 답에서 알리고, 정답을 적은 파일을 만들지 않습니다.

### 클론에서 바로 실행

생성된 플러그인 폴더를 사용합니다:

```bash
git clone https://github.com/ajitta/know-your-unknowns.git
claude --plugin-dir ./know-your-unknowns/plugins/unknowns
```

커밋된 생성물은 바로 로드할 수 있습니다. 소스를 고친 뒤에는 개발 절의 명령으로 다시 생성하세요.

### 개별 스킬 복사

`plugins/unknowns/skills/<name>/`의 폴더 전체를 `agents/openai.yaml`까지 복사합니다. 스킬 폴더마다 자기 완결적입니다. 함수를 복사할 때는 `unknowns`도 함께 복사하세요: 함수 다섯 개(brainstorm, interview, quiz, reference, teach-me)는 `unknowns`가 실행할 때나 슬래시 명령으로만 시작되며, `unknowns` 없이 설치한 함수에 대해서는 약속하는 것이 없습니다.

같은 폴더를 Claude Code의 `.claude/skills/`에 그대로 복사해도 됩니다: 텍스트가 두 에이전트를 플러그인 접두사 없이 부르기 때문입니다. 선택적으로 에이전트 프롬프트를 `claude-code/agents/*.md`에서 `.claude/agents/`로 복사할 수 있습니다. 호출은 `/unknowns`, `/quiz`처럼 짧아집니다.

Customize › Skills에서 스킬을 하나씩 받는 호스트용으로는:

```bash
python3 scripts/build-skill-zips.py
```

`dist/unknowns.zip`과, 그 옆에 원하는 `dist/<skill>.zip`을 올리세요. 플러그인과 같은 설명을 씁니다. 설명은 각각 200자 이하이고 `scripts/skill-descriptions.json`에 있으며, 테스트가 두 사본이 같은지와 각 설명이 자기 게이트 문장으로 끝나는지를 확인합니다.

### 업데이트

자체 마켓플레이스용 명령입니다:

```
/plugin marketplace update know-your-unknowns
/plugin update unknowns@know-your-unknowns
/reload-plugins
```

설치본 업데이트에는 플러그인 버전 변경이 필요합니다. 업로드 설치본은 새 아카이브로 교체해야 합니다.

**1.0.0:** `unknowns-loop` 스킬은 없어졌고 별칭도 없습니다. `unknowns`가 그 자리를 대신합니다. 이제 "unknowns"라는 단어는 `unknowns`를 시작하고, `unknowns`가 요청에 적힌 함수를 실행하므로 `unknowns로 퀴즈 내줘`는 그대로 됩니다. "unknowns"도 슬래시도 없이 함수를 말로만 지명하면("interview 스킬 써줘") 더는 시작되지 않습니다. 업로드한 zip은 교체하고, 함수를 올릴 때는 `unknowns`도 함께 올리세요.

예전에 스킬을 시작하던 일상 문구(예: `계획 세워줘`, `퀴즈`, `인터뷰해줘`, `운영 루프로 진행`)로는 이제 스킬이 시작되지 않습니다. 요청에 "unknowns"를 넣거나, 이름표가 있는 함수는 그 이름표를 쓰거나, 슬래시 형식을 쓰세요. 그렇지 않으면 스킬 없이 평소대로 답합니다. 카탈로그 [ajitta/claude-plugins](https://github.com/ajitta/claude-plugins)도 대안 마켓플레이스이며, 그쪽 설치명은 계속 `unknowns@ajitta`입니다.

0.12.0에서 이름이 바뀐 스킬 두 개는 그 이름 그대로입니다: `notes`는 `deviation-log`, `plan`은 `tweakable-plan`입니다. `/unknowns:deviation-log`, `/unknowns:tweakable-plan`으로 부릅니다(Codex: `$unknowns:deviation-log`, `$unknowns:tweakable-plan`).

플러그인 이름이 `field-guide`였던 0.1.x에서 올라올 때는 `/plugin uninstall field-guide@ajitta`를 실행한 뒤 빠른 시작대로 `unknowns`를 설치합니다. 옛 저장소 URL(`ajitta/field-guide`)은 리다이렉트되며, 옛 스킬 이름은 `reference-map` → `reference`, `impl-notes` → `deviation-log`(0.12.0 전까지는 `notes`)로 대응합니다. 옛 `loop`에는 같은 모양의 후속이 없고, 작업을 주고 부르는 `unknowns`가 그 자리를 대신합니다.

---

## 스킬별 상세 사용법

절마다 언제 부르는지, 어떻게 부르는지, 텍스트가 무엇을 돌려주라고 하는지를 적었습니다. 1.0.0을 위한 실행은 함수당 과제 하나였고, 이 가운데 일부는 개별 과제에서 빠졌습니다(`CHANGELOG.md` 1.0.0). AI가 거기까지 어떻게 가는지(질문을 몇 개, 어떤 순서로, 어떤 형식으로 하는지)는 AI가 스스로 판단하므로, 두 번의 실행이 같은 모양일 필요는 없습니다.

### 1. `/unknowns:unknowns` — 호출자

**언제**: 평소의 답이 아니라 이 방법을 원할 때. 목표가 흐릿한 크거나 낯선 일(프로그램 신설, 행사 기획, 연구, 제품 기능), 또는 기법 하나, 또는 여러 개를 이어서.

**호출**:
```
/unknowns:unknowns 우리 아파트 단지에 자원봉사자가 운영하는 공구 도서관 만들기
```
트리거: "unknowns", 한국어로 "unknowns로 같이 진행해줘"

지나가는 말로 쓴 단어("이 견적에는 unknowns가 너무 많아")는 호출이 아닙니다. 맨 `/loop`는 Claude Code 내장 인터벌 러너이며 이 플러그인과 관계없습니다.

**단어 뒤에 무엇이 오는지가 받는 것을 정합니다**:

- **뒤에 아무것도 없음**: 함수 열 개가 무엇을 위한 것이고 어떻게 부르는지 몇 줄.
- **함수 하나가 다루는 요청**(`unknowns로 퀴즈 내줘`): 그 함수.
- **순서대로 지명한 여러 개**: 그 함수들을 그 순서로. 앞의 결과를 당신에게 보여 준 뒤 다음이 그 위에 쌓습니다.
- **작업**: 작업을 끝까지 끌고 갑니다. 가리킨 자료를 읽고, 당신만 알 수 있고 잘못 짐작하면 일을 망치는 것을 짧은 메시지 하나로 먼저 묻습니다. 이때 당신이 무엇을 바란다고 이해했는지도 고칠 수 있게 적습니다. 작고 분명한 요청은 그냥 합니다. 그다음 결과를 주면서 당신이 말한 것, AI가 가정한 것, 확인하지 않은 것을 보통 말로 구분해 적고, **성과 확인**을 합니다: 바라던 것에 비해 모자란 곳을 말하고, 결과가 거기에 닿았는지 묻습니다.

---

### 2. `/unknowns:blindspot` — 영토에 대해 둘 다 모르는 것

**언제**: 확인해 보지 않은 영역에서 일을 시작하기 전: 지원사업 공고, 새 규정, 낯선 모듈이나 라이브러리. "내가 뭘 모르는지 모르는" 상태일 때.

**호출**:
```
/unknowns:blindspot 첫 시 문화예술 지원사업 신청: 도서관 세 곳 벽화 프로그램
```
트리거: "blind spot pass"

단어로도 부릅니다: `unknowns로 사각지대 조사해줘`, `unknowns로 이 공고에서 내가 놓친 게 뭔지 봐줘`.

**받는 것**: 먼저 당신이 확실히 아는 것, 가정만 하는 것, 판단할 수 없는 것을 묻습니다. 발견을 보기 전에 한 당신의 말이 있어야 나중에 어느 발견이 당신에게 새로웠는지가 드러나기 때문입니다. 답하지 않아도 조사는 전부 합니다. 그다음 요청이 닿는 자료를 읽고(Claude Code에서는 많은 자료를 `unknowns:unknowns-scout` 에이전트에 넘길 수 있습니다), 당신이 말한 것 하나하나에 대한 판정, 자기 것으로 표시한 AI 자신의 가정, 그리고 발견들을 돌려줍니다. 발견은 이 작업이 그것을 만날 가능성과 만났을 때 깨지는 정도 순이며, 각각 왜 여기서 문제인지와 어떻게 아는지가 붙습니다. 살피지 않은 곳도 말합니다.

**핵심 산출물**: 이 모두를 담아 **프롬프트로 다시 쓴 당신의 요청**. 그대로 보낼 수 있을 만큼 완전하며, 당신의 결정은 당신의 말로, 당신 몫의 선택은 정하지 않은 채로, 확인하지 않았거나 일반 지식으로만 아는 것은 작업 전에 할 확인으로 적혀 있습니다. 거기서 끝나고, 작업 자체는 하지 않습니다.

**팁**: 코드에도 똑같이 됩니다 — 예: `unknowns: auth 모듈에 카카오 OAuth 추가하기 전에 blind spot pass, git 이력과 tests/ 위주로`. 분야 어휘 자체를 배워야 한다면 아래 teach-me가 더 맞습니다.

---

### 3. `/unknowns:teach-me` — 모르는 분야의 말

**언제**: "더 좋게 해줘"밖에 말할 수 없을 때. 그 분야의 용어를 몰라 요청이 모호해지거나 결과를 판단할 수 없을 때.

**호출**:
```
/unknowns:teach-me 영상 색보정. 완전 초보야
```
단어로 부릅니다: `unknowns로 가르쳐줘`, `unknowns로 영상 색보정 용어 가르쳐줘`.

**받는 것**: 짧은 답과 갈 길 하나를 먼저 주고, 그다음 선택이 달려 있는 용어 몇 개를 당신의 경우와 숫자로 설명합니다. 용어마다 이렇게 고르면 결과에서 무엇이 달라지는지를 봅니다. 견적이나 물건을 앞에 두고 혼자 판단하는 방법, 그리고 당신의 사정을 충분히 들은 뒤에는 그 용어로 쓴, 가서 말하거나 건네줄 글을 줍니다. 남이 정하는 가격, 한도, 규칙을 기억으로 적은 것은 그렇다고 밝힙니다. 전세 계약, 연구 방법론, 커피 로스터의 용어에도 똑같이 됩니다.

---

### 4. `/unknowns:interview` — 무엇이든 정하기 전에, 당신만 아는 것

**언제**: 일이 덜 정해졌고 답은 당신에게 있을 때: 당신의 제약, 관련된 사람들, 지역 규칙, 우선순위. blindspot 조사 직후.

**호출**:
```
/unknowns:interview 4개국에서 오는 친척 40명의 이틀짜리 가족 모임. 아무것도 안 정해졌어
```
단어로 부릅니다: `unknowns로 인터뷰해줘`, `unknowns로 가족 모임 계획 전에 인터뷰해줘`.

**받는 것**: 먼저 자료를 읽어서 자료가 답할 수 없는 것만 묻습니다. 그다음 당신 몫의 결정과 당신만 아는 사실 가운데 작업의 모양이 달려 있는 것과 되돌릴 수 없는 피해에 닿는 것을 묻습니다. 질문을 몇 개, 어떤 순서와 형식으로 할지는 AI의 판단이고, 그 너머로 얼마나 더 갈지는 당신이 정합니다. 끝에는 같은 내용을 말하는 두 가지가 나옵니다: **한눈에 확인할 수 있는 형태로 정리한 인터뷰 결과와 작업 프롬프트**. 둘 다에서 당신이 정한 것은 당신의 말과 이유 그대로, 당신이 열어 둔 것은 아무것도 대신 고르지 않은 채 열린 대로, 답이 없었던 것은 그렇다고 표시되며, 각 경우에 작업이 어떻게 하는지도 적힙니다.

**팁**: 깊은 인터뷰를 원하면 그렇게 말하세요(`갈 데까지 탈탈 털어줘`). 기능 개발이라면: `unknowns로 OAuth 작업에 대해 인터뷰해줘, 아키텍처 질문 먼저`.

---

### 5. `/unknowns:prototypes` — 보고 반응할 버전들

**언제**: 원하는 걸 말로 설명 못 하겠고("보면 안다") 반응해 볼 여러 버전이 있으면 알 수 있을 때. 디자인 씽킹에서 말하는 프로토타입입니다: 채용 공고, 행사 형식, 캠페인, 계획, 보고서 양식, 대시보드, API.

**호출**:
```
/unknowns:prototypes 첫 운영 총괄 채용. 직무 기술서를 못 쓰겠어, 4개 보여줘
```
트리거: "divergent prototypes"

단어로도 부릅니다: `unknowns로 시안 만들어줘`, `unknowns로 직무 기술서 4개 버전 보여줘`.

**받는 것**: 첫 답에 버전들. 요청한 개수만큼이고, 각각 몇 마디로 밝힌 서로 다른 생각 위에 지어집니다. 당신이 이미 정한 것은 모든 버전에서 같고, 채우려고 지어낸 것은 그렇다고 표시합니다. 열어 보거나 실행해야 하는 버전은 파일로 줍니다. 무엇을 남기고 무엇을 버릴지, 버린 것은 무엇이 걸렸는지 묻습니다.

**반응하는 법**: 자기 말로, 또는 `두 번째의 범위 + 네 번째의 어조`처럼 조합으로 말하세요. 당신이 무엇을 원한다고 읽었는지 한두 줄로 말해 고칠 수 있게 하고, 그 위에 지은 다음 버전을 보여 줍니다. 당신이 "이거다" 할 때까지 이어 갑니다. 끝에는 필요한 형태의 **완성본**을 받습니다.

**팁**: 버전들이 너무 비슷하면 그렇다고 말하고 더 멀리 벌려 달라고 하세요. 코드 아키텍처 비교에도 됩니다: `/unknowns:prototypes 이벤트 기반 vs 폴링 vs 푸시를 스켈레톤으로 나란히`.

---

### 6. `/unknowns:brainstorm` — 문제에 손댈 수 있는 방법들

**언제**: 문제는 아는데 뭘 해야 할지 모를 때. 첫 아이디어에 바로 뛰어들기 전에.

**호출**:
```
/unknowns:brainstorm 동네 독립서점 매출이 3년째 매년 15%씩 줄어. 임대 1년 남음
```
단어로 부릅니다: `unknowns로 브레인스토밍해줘`, `unknowns로 서점 매출 살릴 방법 브레인스토밍해줘`.

**받는 것**: 문제에 손댈 방법들을 한 줄씩, **오늘 오후부터 한 분기까지**, 정말 다른 종류로, 엉뚱해 보이는 것도 넣어서. 되도록 이미 있는데 쓰지 않는 것 위에 짓고, 당신의 한계에 부딪히는 것은 그렇다고 적습니다. 목록을 바꿀 질문 몇 개도 함께 옵니다: 이미 해 본 것, 할 수 없는 것, 곁에 있는 사람이나 물건. 고르기 전에는 추천하지 않습니다. 고른 것은 시작할 수 있게 풀어 줍니다: 첫걸음, 필요한 글, 잘못될 수 있는 것, 문제 자체가 달라졌다는 신호.

---

### 7. `/unknowns:reference` — 레퍼런스로 무엇을 짓기 전에 되읽기

**언제**: 본뜰 예시가 있을 때: 다른 기관의 규정, 지난 제안서, 계약서 양식, 경쟁 제품, 예시 코드, 목업.

**호출**:
```
/unknowns:reference 옆 학교 학부모회 회칙. 우리 학교는 훨씬 작아, 우리 것 만들어줘
```
단어로 부릅니다: `unknowns로 이거 참고해서 만들어줘`, `unknowns로 옆 학교 회칙 참고해서 우리 것 만들어줘`.

**받는 것**: AI가 **레퍼런스를 어떻게 읽었는지**를, 하나씩 고칠 수 있는 부분으로 나누어. 부분마다 거기서 하는 일, 당신의 것에서는 그대로 둘지 바꿀지 뺄지와 그 이유가 붙습니다. 당신의 사정이 레퍼런스가 만들어진 곳과 다른 데는 당신이 말하기 전에 짚습니다. 당신만 답할 수 있는 질문 몇 개를 함께 묻고, 짧은 것이면 초안도 같이 줍니다. 읽기가 맞으면 당신의 자리에 맞게 끝낸 **실물**을 받고, 무엇을 남기고 바꾸고 뺐는지, 그중 무엇이 AI의 짐작인지 듣습니다.

**팁**: 코드 포팅도 같은 방식입니다 — 예: `/unknowns:reference legacy/billing.py, 새 서비스에서 TypeScript로 포팅`. 스크린샷이나 원하는 산출물의 실제 예시도 레퍼런스가 됩니다.

---

### 8. `/unknowns:tweakable-plan` — 당신이 바꿀 만한 것이 앞에 오는 계획

**언제**: 살피고 묻는 일이 끝나고 작업 전 계획이 필요할 때.

**호출**:
```
/unknowns:tweakable-plan 시 소유 공터에 공동체 텃밭 열기: 상자 텃밭 20개, 창고, 수도, 대기 50가구
```
트리거: "tweakable plan"

단어로도 부릅니다. `unknowns`가 이 함수를 고르도록 이름표를 함께 말하세요: `unknowns로 tweakable plan 세워줘`, `unknowns로 텃밭 개장 tweakable plan 세워줘`.

**받는 것**: 계획이 무엇을 이루려는지와 지킬 한계를 당신의 말로 한두 줄. 그다음 **당신이 다르게 하고 싶을 만한 선택부터**, 각각 무엇 대신 골랐는지, 왜인지, 바꾸면 무엇이 함께 움직이는지. 이어서 누가 언제 하는지가 적힌 단계, 그리고 계획에서 근거가 가장 얇은 곳. 바꾸면 거기에 달린 것을 모두 고친 전체 계획을 다시 주고, 확인·한계·안전 조건은 말없이 빠지지 않습니다. 파일을 쓸 수 있으면 계획은 실제로 쓸 형태로 파일에 있습니다. 작업은 당신이 승인하면 시작합니다.

---

### 9. `/unknowns:deviation-log` — 작업이 계획을 떠난 곳

**언제**: 작업 중 계획·스펙에 없던 상황을 만났을 때. 부를 때 실행되고, 저절로 시작되지는 않습니다.

**호출**:
```
/unknowns:deviation-log 구민회관 보수공사로 송년 행사를 초등학교 강당으로 옮김(엘리베이터 없음)
```
트리거: "deviation log"

단어로도 부릅니다: `unknowns로 이탈 기록해줘`, `unknowns로 행사 장소 바뀐 것 기록해줘`.

**기록되는 것**: 작업은 계속하고, 계획을 떠난 곳마다 나중에 열어 볼 수 있는 파일에 날짜가 붙은 항목이 하나씩 남습니다: 무엇을 어디서 발견했는지, 계획에는 뭐라고 있었는지, 대신 무엇을 하는지, 왜인지(AI의 설명으로 적음), 계획의 다른 무엇이 걸리는지. 문구 수정에는 항목이 없습니다.

**당신을 기다리는 것**: 돈, 남에게 한 약속, 영향받는 사람, 당신이 세운 목표는 그대로 두고, 거기에 달린 것은 말 한마디면 끝낼 수 있게 준비해 둡니다. 계획 문서는 당신이 부탁하거나 그 점을 정한 뒤에만 고치고, 더는 맞지 않는 곳을 기록에 적습니다. 답은 당신이 정할 것부터 말합니다.

---

### 10. `/unknowns:quiz` — 그 작업을 당신이 책임지고 답할 수 있는지

**언제**: 맡긴 큰 작업이 끝난 직후, 발표·제출·서명·머지 직전. "내가 이걸 설명할 수 있나?" 싶을 때.

**호출**:
```
/unknowns:quiz 아까 정리해 준 전세 계약 검토. 내일 계약하러 가
```
단어로 부릅니다: `unknowns로 퀴즈 내줘`, `unknowns로 전세 계약 검토 내용 퀴즈 내줘`.

**받는 것**: 작업에서 찾은 잘못이 있으면 그것부터, 어디에 있고 어떻게 하면 되는지와 함께. 그다음 짧은 설명과, 남들이 물을 질문을 한 번에 하나씩(한꺼번에 달라고 하면 한꺼번에). 답할 때마다 무엇이 맞았고 무엇이 빠졌고 어떻게 말하면 되는지 알려 주고, 틀린 것은 다른 모양으로 다시 묻습니다. 마지막으로 **부분별로 당신이 어디에 서 있는지**: 답할 수 있는 것, 아직 아닌 것과 다시 읽을 곳, 작업에 드러나 있지 않은 것과 그것을 알 사람, 묻지 않은 것.

---

### 11. `/unknowns:buy-in` — 승인하는 사람들을 위한 문서

**언제**: 작업이 끝났고, 그 작업을 보지 못한 사람의 **승인**이 필요할 때: 이사, 재단, 고객, 위원회, 코드 리뷰어.

**호출**:
```
/unknowns:buy-in 하이브리드 근무 규정. 결재는 내 상사, 작년 봄 COO가 비슷한 안을 반려함
```
트리거: "buy-in doc"

단어로도 부릅니다. `unknowns`가 이 함수를 고르도록 이름표를 함께 말하세요: `unknowns로 buy-in doc 만들어줘`, `unknowns로 상사 결재용 buy-in doc 만들어줘`.

**받는 것**: 승인자에 대해 당신은 알고 AI는 알 수 없는 것(누가 결정하는지, 각자 무엇을 중요하게 여기고 전에 무엇에 반대했는지)을 묻고, **그들이 읽을 문서**를 당신에게 먼저 보여 줍니다. 문서는 결과부터 보여 주거나 말로 밝히고, 이어서 그들에게 결정해 달라는 것, 우려마다의 답(그들이 열어 볼 수 있는 근거에 선 것, 당신의 진술에 선 것, 아직 답하지 못한 것), 완료 조건을 하나씩 작업 상태에 대어 본 것, 그리고 합의한 한계 가운데 승인자가 이미 알거나 당신이 보이기를 원하는 것(나머지 한계는 문서 옆에서 당신에게만; 지켜지지 않은 한계는 어느 쪽이든 문서의 열린 항목으로 들어갑니다), 있는 그대로 적은 열린 항목들, 누가 확인했고 무엇이 나왔는지를 담습니다. Claude Code에서는 그 확인을 `unknowns:independent-reviewer` 에이전트에 맡길 수 있습니다. 문서 옆에는 당신만 보도록: 어느 우려가 AI의 추측인지, 승인자에 대해 아직 알아봐야 할 것이 무엇인지. quiz가 당신의 빈칸을 채운다면, buy-in은 승인자의 빈칸을 채웁니다.

---

## 에이전트 사용법

에이전트는 별도 컨텍스트에서 도는 전문가입니다. 자연어로 지명하거나, 플러그인 스코프 id — `unknowns:unknowns-scout`, `unknowns:independent-reviewer` — 로 부르면 됩니다. Agent 도구의 `subagent_type`과 `@agent-unknowns:unknowns-scout` 멘션 형식이 요구하는 것이 이 id입니다. `subagent_type`에 스코프 없는 `unknowns-scout`을 주면 거부됩니다.

이름 있는 에이전트는 Claude Code에서, 그리고 Anthropic 문서에 따르면 Cowork에서 실행됩니다(표면별 지원 참고). 둘 다 도구 목록을 선언하지 않으므로 세션이 허용하는 모든 도구를 물려받고, 프롬프트에도 읽기 전용 규칙이 없습니다. 제한이 필요하면 자신의 권한 설정이나 샌드박스를 쓰세요.

당신이 읽는 것은 에이전트의 보고 자체가 아니라 어시스턴트가 그것을 다시 전한 것입니다. 발견마다 어떻게 아는지(읽음, 실행함, 추론, 확인 안 함)까지 보려면 보고를 돌아온 그대로 보여 달라고 요청하세요. 1.0.0부터 1.0.3까지의 실행에서, reviewer의 보고를 보여 달라는 요청은 5회 중 4회 보고를 통째로 돌려주었고, scout에게 무엇이 문제가 될 수 있는지 물은 요청은 4회 모두 그 표시가 거의 다 빠진 요약을 돌려주었습니다. 두 요청은 에이전트도 과제도 달랐으므로, 요청 문구가 원인이라는 것은 그럴듯한 추정이지 잰 결과가 아닙니다.

**unknowns-scout** (조사):
```
unknowns-scout 에이전트로 지원사업 공고와 우리 초안에서 놓친 게 뭔지 조사해줘
unknowns-scout 에이전트로 auth 모듈 정찰해줘
```
`unknowns`, blindspot, brainstorm은 대화에서 다 읽어 둘 수 없을 만큼 자료가 많은 조사를 이 에이전트에 넘길 수 있습니다. 그 밖에는 이름을 불렀을 때만 돕니다: 다른 워크플로가 탐색·조사용 서브에이전트를 찾으면 그 워크플로의 에이전트, Explore, 일반 에이전트가 갑니다. 에이전트는 당신의 대화를 전혀 보지 못하므로 넘겨받은 것으로 일합니다: 요청, 확인할 가정, 자료. 돌려주는 것은 가정마다의 판정, 작업이 만날 가능성과 깨지는 정도 순으로 정렬한 발견(각각 읽음, 실행함, 추론, 일반 지식, 확인 안 함, 미정으로 표시), 읽거나 확인하지 않은 것, 그리고 작업 프롬프트로 다시 쓴 요청입니다.

**independent-reviewer** (작업을 만들지 않은 쪽의 확인):
```
independent-reviewer 에이전트로 이 갈라 행사 계획을 이사회 목표 네 가지에 비춰 검토해줘
이 브랜치를 계획에 비춰 unknowns independent-reviewer로 돌려줘
```
만든 쪽의 설명을 **주장으로만** 취급하고 하나하나를 작업 자체와 그 출처에 대어 확인합니다: 문서, 수치와 그 수치가 나온 곳, 코드라면 코드를 읽고 테스트를 돌려서. 돌려주는 것: 작업이 그 목적을 이룰 것 같은지, 완료 조건과 합의한 한계 하나하나가 충족·부분 충족·미충족 중 무엇이고 무엇에 근거하는지, 기록된 이탈마다의 판단과 작업에는 보이는데 어느 기록에도 없는 이탈, 주장마다 확인됨·반박됨·확인할 수 없었음·확인 안 함, 잘못된 것(심각한 순), **확인했고 문제없던 것**(침묵은 검토 안 함과 구별되지 않으니까), 그리고 확인하지 않은 것. 완료 조건이나 성과를 넘겨받지 못했으면 작업에서 지어내지 않고 판단 불가로 보고합니다. 코드의 일반 버그·보안 점검은 `/code-review`와 `/security-review`의 몫이니 함께 돌리세요. buy-in과 `unknowns`가 이 에이전트를 부를 수 있습니다. 그 밖에는 이름을 불렀을 때만 돕니다: 이름 없는 "독립 리뷰"는 다른 리뷰 도구나 일반 에이전트로 갑니다.

---

## 추천 시나리오

**시나리오 A — 둘 다 이해한 요청** (오타 수정, 변수 이름 바꾸기, 분명한 한 단계 작업): 스킬이 필요 없습니다. Claude가 바로 합니다. 1.0.0부터는 이런 요청을 위한 되읽기가 어느 스킬 텍스트에도 없습니다: 부르지 않으면 아무것도 로드되지 않습니다. **팁:** 결과가 무게를 가지는 요청(오늘 밤 운영에 나갈 마이그레이션)마다 짧은 되읽기를 받으려면 당신의 `CLAUDE.md`에 이 한 줄을 넣으세요:

```
Before doing a request whose result carries weight (it ships, is sent or is hard to undo), reply with only a 2-3-line read-back (the request, your assumptions, what counts as done) and wait for my confirmation; just do self-evident requests.
```

한 대화에서만 받으려면, 대신 이 문장을 메시지로 붙여 넣으세요:

```
For this conversation: before doing a request whose result carries weight (it ships, is sent or is hard to undo), reply with only a 2-3-line read-back (the request, your assumptions, what counts as done) and wait for my confirmation; just do self-evident requests. When that work is finished, mark each done criterion with its evidence and ask me whether the result achieved the outcome.
```

한국어로는 이렇게 쓸 수 있습니다. 측정은 위의 영어 문장으로 했습니다.

> 이 대화에서는: 결과가 무게를 가지는 요청(배포되거나, 발송되거나, 되돌리기 어려운 것)을 하기 전에 2–3줄 되읽기(요청, 어떤 가정을 했는지, 무엇이 완료인지)만 답하고 내 확인을 기다려 주세요. 자명한 요청은 바로 하세요. 그 작업이 끝나면 완료 기준마다 근거를 붙여 표시하고, 결과가 성과를 달성했는지 나에게 물어 주세요.

어느 쪽을 쓸지: `CLAUDE.md` 한 줄은 모든 대화에서 작동하므로, 무게 있는 요청을 늘 확인한 뒤 진행하고 싶을 때 씁니다. 붙여 넣는 문장은 붙여 넣은 그 대화에서만 작동하므로, 중요한 작업 하나에만 쓰고 싶을 때 맞습니다. 붙여 넣는 문장은 그 작업이 끝났을 때 결과가 당신이 바란 것을 이뤘는지도 묻습니다. `CLAUDE.md` 한 줄은 그 질문을 하지 않습니다. 1.0.0을 위해 측정한 것(Claude Code, claude-fable-5-2, high effort, 각 3회): 6회 중 6회에서 답이 확인을 기다렸고 방법을 실행하지 않았습니다. 되읽기는 658–784자로, "2-3줄"이라는 말보다 깁니다. 둘 다 없을 때 이런 요청에 모델이 어떻게 하는지는 재지 않았습니다.

**시나리오 B — 중간 규모 코드 작업** (버그 원인 애매, 모듈 반쯤 아는 상태):
```
unknowns: checkout/ 모듈의 "장바구니 합계가 가끔 틀림"을 사각지대 조사하고, 거기서 남은 것을 인터뷰해줘
→ (끝에 나온 프롬프트 검토)
/unknowns:tweakable-plan
→ 구현
/unknowns:quiz
```

**시나리오 C — 크고 낯선 일** (새 프로그램, 행사, 처음 해 보는 절차):
```
/unknowns:unknowns 직원 80명 회사에 사내 멘토링 프로그램 도입. 인사 담당은 나 혼자
```
Claude가 당신만 알 수 있는 것을 먼저 묻고, 당신이 무엇을 바란다고 이해했는지 고칠 수 있게 말하고, 일을 한 뒤, 결과를 당신이 바라던 것에 대어 보고 거기에 닿았는지 묻습니다.

**시나리오 D — 새 분야** (디자인, 연구, 아직 틀을 못 잡은 결정):
```
/unknowns:teach-me 유튜브 썸네일 디자인. 어휘부터
/unknowns:prototypes 채널 아트 4안, 철학이 다르게
/unknowns:brainstorm 채널 성장이 멈췄어. 이번 달에 해볼 것들
```

**시나리오 E — 입력한 작업보다 높게 겨냥하기** (요청이 그 목적보다 좁아 보일 때: Felix Rieseberg의 [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)에 나오는 "목표 너머의 목표"):
```
/unknowns:brainstorm 분기 리뷰 덱 만드는 데 일주일이 걸려. 오늘 오후 할 수 있는 것부터 분기 단위 베팅까지, 대신 할 수 있는 것들
→ (마음이 가는 것 말하기)
/unknowns:blindspot <고른 방향>
→ (끝에 나온 프롬프트 검토)
```
brainstorm은 오늘 오후의 수정부터 분기 단위 베팅까지 후보를 펼치고 선택은 사용자에게 맡깁니다. 그래서 더 큰 목표는 AI가 대신 정하지 않고 사용자가 고릅니다. 이어서 blindspot이 고른 방향의 가정을 확인하고 다시 쓴 프롬프트로 끝납니다. 그 프롬프트를 그 분야 최고 실무자처럼 실행하려면(가장 원천에 가까운 자료, 그들의 방법, AI와 사용자가 아닌 것으로 하는 확인) [dialectic-skills](https://github.com/ajitta/dialectic-skills)의 `dia-techne`를 쓰는 방법이 있습니다.

---

## 문제 해결 (FAQ)

**Q. 스킬이 시작되지 않습니다.**
`unknowns`는 "unknowns"라는 단어로 부를 때 시작되고, 그다음 요청에 적힌 함수를 실행합니다. 함수 다섯 개는 자기 이름표(위 함수마다 적혀 있음)로도 시작되고, 어느 스킬이든 슬래시 형식으로 시작됩니다. 이것이 없는 `계획 세워줘`, `가르쳐줘`, `퀴즈 내줘`, `옵션 보여줘` 같은 일상 요청에는 스킬 없이 평소대로 답합니다. 플러그인이 평범한 요청을 가로채지 않도록 일부러 그렇게 했습니다. 함수를 말로만 지명해도("interview 스킬 써줘") 시작되지 않습니다. 가장 확실한 것은 슬래시 형식입니다: `/unknowns:blindspot`. 설치 직후라면 새 세션을 시작하거나 `/reload-plugins`. 스킬을 많이 설치했다면 원인이 하나 더 있습니다: Claude Code는 스킬 목록에 예산(기본 컨텍스트 창의 1%)을 두고, 넘치면 **많이 쓰는 스킬(최근성 가중)만** 설명을 남기고 나머지는 이름만 보여 줍니다. 훨씬 이전의 설명으로, unknowns 설명이 전부 빠진 조건에서 한 번 잰 측정에서는 영어 트리거 11건 중 9건이 여전히 발화했습니다([docs/trigger-eval-crowd-2026-09-30.md](https://github.com/ajitta/know-your-unknowns/blob/400af13/docs/trigger-eval-crowd-2026-09-30.md)). 1.0.0의 설명으로는 재지 않았습니다. `/doctor`로 목록 비용을 보고, `skillListingBudgetFraction` 설정(예: `0.02`)으로 예산을 늘리거나, 드물게 쓰는 다른 스킬을 `skillOverrides`에서 `"name-only"`로 두세요(플러그인 스킬에는 적용되지 않으므로 이 스킬들을 보호하는 게 아니라 자리를 비우는 방법입니다). eval의 `--crowd N` 옵션이 이 경우를 잽니다.

**Q. 부르지 않았는데 스킬이 시작됐습니다.**
무엇이 로드되는지는 1.0.0을 위해 사례당 한 번씩 쟀습니다. 이름표를 다른 말로 한 것은 그 함수를 시작할 수 있습니다. 승인자를 설득할 문서를 달라는 한국어 요청(`결재받을 수 있게 설득 문서 만들어줘`)은 메시지에 "unknowns"가 없는데도 buy-in을 로드했고(3회 중 3회), 이것은 의도한 동작입니다. 두 사례에서, 한국어로 계획을, 영어로 결재 준비를 요청받은 `unknowns`가 tweakable-plan이나 buy-in이 아니라 interview를 실행했습니다(각 2회 중 2회). 이것은 빗나간 것으로 세지 않습니다(소유자 결정 2026-12-02): 두 요청 모두 함수를 지명하지 않았으므로 `unknowns`는 당신만 답할 수 있는 것을 먼저 물었고, 계획이나 문서는 답을 들은 뒤에 옵니다. 그 함수를 원하면 함수 이름이나 이름표를 함께 말하세요.

**Q. `/unknowns:blindspot` 대신 `/blindspot`이라고 쳐도 되나요?**
대부분은 됩니다. 플러그인 스킬은 스코프 이름으로도, 맨 이름으로도 호출됩니다 — 같은 이름을 쓰는 다른 명령이 없는 한. 그래서 `/blindspot`, `/quiz`는 그냥 동작합니다. Claude Code는 자체 `loop` 스킬(반복 인터벌 러너)을 싣고 있는데, 이 플러그인과는 관계없습니다. 스코프 형식은 절대 모호하지 않아서 이 README는 그쪽을 씁니다.

**Q. 예전에 field-guide로 설치했는데요.**
0.1.x의 옛 이름입니다. 위 업데이트 절의 field-guide 문단을 따라 제거 후 재설치하세요.

**Q. 산출물은 어디에 나오나요?**
대화의 마크다운으로 나오고, 필요한 형태가 파일이면 호스트가 지원할 때 파일로 나옵니다. 자기 말로 답하면 됩니다.

**Q. 원문과 플러그인이 다른 부분은?**
[`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md)에 "원문에서 직접 검증된 부분"과 "제작 시 확장한 부분"이 표로 구분되어 있습니다.

---

## 저장소 구조

```
skills/<name>/                 소스: SKILL.md, agents/openai.yaml
claude-code/agents/             소스: Claude Code 에이전트 프롬프트
plugin-manifest.json           소스 매니페스트, 현재 1.2.0
packaging/                     배포 README, 목록 아이콘, OpenAI 인터페이스와 SVG
.claude-plugin/marketplace.json 마켓플레이스 -> ./plugins/unknowns
plugins/unknowns/               생성된 Claude 플러그인; 설치되는 페이로드
releases/know-your-unknowns.zip 생성된 Claude 아카이브, 최상위 unknowns/
releases/know-your-unknowns-openai.zip
                               생성된 OpenAI 아카이브, 스킬과 목록 자산만 포함
plugin-release.json            생성된 버전과 콘텐츠 다이제스트
tools/package.py               검증, 재생성, 커밋된 생성물 검사
scripts/build-skill-zips.py     선택적인 개별 스킬 업로드
tests/                         개발용 검사
evals/                         모델 eval 케이스, 수동·멀티턴 러너
docs/                          유지보수 문서: 인계, 작성 지침, 트리거 매트릭스, 출처
```

## 개발

소스를 고친 뒤 다시 생성하세요. `plugins/unknowns/`나 아카이브를 직접 고치지 않습니다:

```bash
python3 tools/package.py
python3 tools/package.py --check
python3 -m unittest discover -s tests -v
claude plugin validate --strict plugins/unknowns
claude plugin validate --strict .
python3 evals/run-manual.py --verify
python3 evals/run-multiturn.py --verify
```

CHANGELOG.md에 내용이 있는 `## [Unreleased]` 항목이 있으면 배포 콘텐츠가 바뀌어도 같은 버전으로 빌드하고 `plugin-release.json`을 갱신할 수 있습니다. 해당 항목이 없으면 콘텐츠 변경에 버전 올림이 필요하고, 풀 리퀘스트에서는 CI의 `version-bump` 작업이 어느 경우든 버전 올림을 요구합니다. `--check`는 언제나 오래된 생성 파일·아카이브·다이제스트 기록을 거부하므로 먼저 다시 빌드하세요.

릴리스: `plugin-manifest.json`의 버전과 위 저장소 구조에 적힌 버전을 올리고, Unreleased 항목을 새 버전 아래로 옮기고, 다시 빌드한 뒤 CI가 통과하면 머지합니다. 그다음 주석 태그 `unknowns--vX.Y.Z`가 릴리스 워크플로를 실행해 커밋된 zip 둘을 검증하고 첨부합니다. 로컬 빌드로 릴리스가 생성되지는 않습니다.

텍스트는 UTF-8과 LF를 씁니다. 릴리스 아카이브는 바이트 재현성을 위해 ZIP_STORED와 고정 시각·모드를 사용합니다. 패키저는 표준 라이브러리만 사용하고 Python 3.7+를 지원하며, 선택적인 개별 스킬 도우미는 Python 3.9+를 사용합니다.

CI 개발 도구 테스트는 Ubuntu와 Windows에서 실행되며, 엄격한 플러그인 검증은 Ubuntu에서 실행됩니다. `docs/trigger-matrix.md`와 `CHANGELOG.md`의 라우팅 결과는 각각 명시한 버전의 것입니다. 구조 검사는 스킬의 동작·로딩·업로드를 측정하지 않습니다. `evals/`의 eval 스위트는 1.0.0 이전 텍스트를 위해 쓰였고 1.0.0에서는 돌리지 않았습니다. 채점기는 2026-12-02에 1.0.0 텍스트에 대어 분류하고 2026-12-03, 2026-12-08, 2026-12-09, 2026-12-11, 2026-12-18, 2026-12-22에 지금 텍스트에 맞춰 고쳤습니다. 스위트 전체는 그 뒤로 돌리지 않았고, 2026-12-21에 `trigger-*` 케이스 22개를 1.1.1 사본으로 플러그인이 있는 쪽과 없는 쪽 한 번씩 돌렸는데 한 번으로는 채점기에 대한 판정이 나오지 않습니다. 지금 어떻게 읽는지는 `evals/README.md`에 있습니다.

---

## 출처 표기와 라이선스

이 플러그인은 독립적인 서드파티 저작물입니다. **Anthropic PBC와 제휴·후원·보증 관계가 없습니다.**

토대가 된 방법론, 예시 제목, 인용된 프롬프트 문구는 "Know your unknowns" 예시 모음에서 왔습니다. Copyright 2026 Anthropic PBC, Apache License, Version 2.0 — https://www.apache.org/licenses/LICENSE-2.0. "Field Guide to Fable" 강연에서 가져온 짧은 문구는 출처를 밝힌 인용으로 사용했습니다. 플러그인 자체의 코드와 문서는 MIT입니다. `LICENSE`에 MIT 전문이 있고, `NOTICE`에는 Apache-2.0 고지와 전문 링크가 있습니다.

---

## 출처

- 예시 모음: https://thariqs.github.io/html-effectiveness/unknowns/ ("Know your unknowns")
- 원본 저장소: https://github.com/ThariqS/html-effectiveness
- 부모 글: https://thariqs.github.io/html-effectiveness/ ("The unreasonable effectiveness of HTML")
- 강연: https://www.youtube.com/watch?v=9fubhllmsBU (AI Engineer World's Fair 2026)
- 이 플러그인: https://github.com/ajitta/know-your-unknowns
- 검증 상세와 관련 문헌: [`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md)
