# 트리거 × 스킬 매트릭스 (description은 2026-12-08 1.1.0에서 바뀐 뒤 그대로)

스킬 열한 개가 각각 어떤 말에 로드되는지(frontmatter `description`의 게이트), 그리고 그 경계를 어디까지 쟀는지를 적는다. 0.17.0까지 쓰던 표(스킬마다 트리거 문구 여럿, 충돌 쌍 일곱)는 커밋 `1d81981`의 이 파일에서 볼 수 있다.

## 시작 규칙: 단어 "unknowns"로 시작하는 것은 `unknowns` 하나

- "unknowns"라는 단어가 로드하는 스킬은 `unknowns`뿐이다. 요청에 이 단어와 함수의 일이 같이 있으면(`unknowns로 퀴즈 내줘`) 먼저 `unknowns`가 뜨고, 함수는 `unknowns`가 돌린다.
- 함수 열 개의 description 끝 문장이 게이트다. 이름표가 없는 함수 다섯은 `Use only when the unknowns skill runs it.`, 이름표가 있는 다섯은 `Use only on "<label>" or when the unknowns skill runs it.`로 끝난다.
- 슬래시 명령(`/unknowns:<skill>`)으로 부르면 호스트는 description을 보지 않고 바로 로드한다.
- "make a plan", "teach me", "quiz me" 같은 평범한 요청은 트리거가 아니다. 함수 이름을 말로 부르는 것("use the interview skill")도 그 함수를 시작하지 않는다.
- 게이트 문장은 `tests/test_portability.py`가 한 글자도 다르지 않게 고정한다(`.claude/rules/skill-writing.md` 18번).

게이트가 이 꼴이 된 까닭: 1.0.0의 첫 description은 `Use only when invoked by name or when the unknowns skill runs it.`(이름표 있는 다섯은 `Use only when invoked by name, on "<label>", or when …`)였다. 그대로 잰 첫 측정에서 함수 이름이 섞인 평범한 문구("Interview me before you plan anything", "Quiz me", "브레인스토밍 해줘")가 그 함수를 불러왔고, "invoked by name"을 뺀 뒤에는 같은 케이스가 아무것도 로드하지 않았다(아래 '측정').

## 한국어 문구

0.5.1부터 `description`에는 영어만 쓴다. 한국어로 시작되는지는 `evals/trigger-ko-*` 케이스를 실제로 돌려서 확인하고, `tests/test_trigger_containment.py`는 README.ko.md가 트리거라고 내세운 한국어 문구가 그 스킬의 `trigger-ko-*` 프롬프트 안에 있는지를 검사한다. README.ko.md가 트리거로 내세우는 한국어 문구는 `unknowns`의 "unknowns로 같이 진행해줘" 하나다. 함수 절에 나오는 한국어 예문(`unknowns로 인터뷰해줘` 등)은 `unknowns`를 통해 부르는 예일 뿐, 그 함수 자체의 트리거가 아니다.

## 갱신 방법

저장소 루트에서 아래 블록을 실행하고 나온 그대로 표를 고친다(스킬 이름 알파벳순). 괄호 속 숫자는 접힌 `description`의 글자 수로, 스킬마다 200자를 넘지 않는다(18번, 테스트로 검사).

```bash
python3 - <<'EOF'
import os, re
for name in sorted(os.listdir("skills")):
    path = os.path.join("skills", name, "SKILL.md")
    if not os.path.exists(path):
        continue
    fm = re.match(r"^---\n(.*?)\n---\n", open(path, encoding="utf-8").read(), re.DOTALL).group(1)
    keep, on = [], False
    for line in fm.split("\n"):
        if line.startswith("description:"):
            on = True
            continue
        if on:
            if line[:1].strip():          # 다음 최상위 키를 만나면 끝
                break
            keep.append(line.strip())
    desc = " ".join(keep)
    print("%-11s (%3d자) %s" % (name, len(desc), " | ".join(re.findall(r'"([^"]+)"', desc))))
EOF
```

CI에서 `tests/test_trigger_containment.py`가 보는 방향은 하나다: README가 트리거로 내세운 문구가 description에도 있는가. 거꾸로 description에만 있고 README에는 없는 문구는 검사하지 않으므로, 그쪽은 이 표로 기록한다.

## 스킬별 시작 조건

| 스킬 | 따옴표 문구 (description 내) | 그 밖에 시작되는 길 | 길이 |
|------|------|--------|------|
| blindspot | blind spot pass | `unknowns`가 실행, 슬래시 | 181자 |
| brainstorm | — | `unknowns`가 실행, 슬래시 | 172자 |
| buy-in | buy-in doc | `unknowns`가 실행, 슬래시 | 167자 |
| deviation-log | deviation log | `unknowns`가 실행, 슬래시 | 164자 |
| interview | — | `unknowns`가 실행, 슬래시 | 136자 |
| prototypes | divergent prototypes | `unknowns`가 실행, 슬래시 | 166자 |
| quiz | — | `unknowns`가 실행, 슬래시 | 168자 |
| reference | — | `unknowns`가 실행, 슬래시 | 157자 |
| teach-me | — | `unknowns`가 실행, 슬래시 | 174자 |
| tweakable-plan | tweakable plan | `unknowns`가 실행, 슬래시 | 176자 |
| unknowns | unknowns | 슬래시 | 198자 |

`unknowns`의 description 마지막 문장은 `Use only when the user calls it by the word "unknowns"; the word used in passing is not a call.`이다. 세미콜론 뒤가 거꾸로 막는 절이다: 말하다 지나가며 쓴 단어("too many unknowns in this estimate")는 부른 것이 아니다.

**따옴표 밖의 이름에 주의**: description 맨 앞의 이름("Teach me my unknowns —", "Blind-spot pass —")은 따옴표 트리거가 아니다. blindspot의 경우 맨 앞 이름은 "Blind-spot pass", 게이트의 이름표는 "blind spot pass"로 서로 다른 것이다.

## 측정

어느 측정이든 Skill 호출과 세션 기록에서 무엇이 로드됐는지만 읽었다. 1.0.0의 수치와 한계는 `CHANGELOG.md` 1.0.0, 1.1.0의 것은 `CHANGELOG.md` 1.1.0의 Checked에 있다.

**1.0.0 (claude-fable-5-2, high effort, Claude Code, 케이스당 1회)**

- **"invoked by name" 게이트일 때의 첫 측정** (세는 89케이스 중 81개 실행): 통과 68, 실패 13. 실패 13 가운데 8개는 "unknowns"가 없는 평범한 요청이 함수를 로드한 경우(interview, quiz, teach-me의 영어·한국어, brainstorm 한국어, buy-in 한국어), 3개는 단어가 있었는데 `unknowns`를 거치지 않고 함수가 곧장 로드된 경우, 2개는 `unknowns`가 엉뚱한 함수(interview)를 고른 경우다. 다시 돌린 12개 중 11개는 두 번 모두 실패했다.
- **지금 게이트로 다시 잰 것** (실패했던 12, 실행되지 않았던 8, 나머지 trigger 20 중 15): 통과 30, 실패 2. 3개는 러너 제한 시간을 넘겨 무효로 남았지만, 세션 기록을 보면 `unknowns`에 이어 그 함수가 로드돼 있었다. trigger 5개는 돌리지 못했다.
- **빗나감으로 세지 않은 것**: `unknowns로 계획 세워줘`(가족 행사, 의견이 갈리고 예산은 미정)에서 `unknowns`는 tweakable-plan이 아니라 interview를 돌렸다(2회 중 2회). 영어 `Use unknowns to help me get sign-off …`도 첫 측정에서 interview로 갔다. 두 요청 다 함수를 지목하지 않았고, 첫 답 넷을 읽어 보니(2026-12-03) `unknowns`가 사용자만 답할 수 있는 것부터 묻고 계획이나 문서는 그 답 다음이라고 했으므로(넷 중 둘은 고른 함수를 밝힘) 빗나감으로 치지 않는다(소유자 결정 2026-12-02). "unknowns" 없이 `결재받을 수 있게 설득 문서 만들어줘`가 buy-in을 로드한 것(3회 중 3회)도 세지 않는다: 이름표를 다른 말로 바꾼 것으로 보아 허용했다(소유자 결정 2026-12-02).

**1.1.0 (claude-opus-5-5, high effort, Claude Code 격리 설정·커넥터 끔, 케이스당 1회, 2026-12-08)**

- 설명이 바뀐 다섯 스킬(unknowns, blindspot, interview, reference, buy-in)의 라우팅 케이스 38개: trigger·비코딩·이름표 케이스와 그 묶음에 든 행동 케이스 하나는 모두 `unknowns`나 지목된 함수를 로드했다. 네거티브는 하나를 빼고 아무 unknowns 스킬도 로드하지 않았다. 그 하나 `neg-plain-phrase-does-not-load-unknowns`는 3회 중 1회 `unknowns`를 로드했는데, 1.0.3 설명으로도 3회 중 1회여서 라우팅 실패(3회 중 2회)가 아니고 변경 탓도 아니다.
- 표시만 하는 것: `noncode-ko-reference`는 매번 `unknowns`를, reference 함수는 3회 중 1회 로드했다(1.0.3 설명으로도 같음). `noncode-en-buy-in`(`Use unknowns to help me get sign-off …`)은 `unknowns`를 로드하고 buy-in은 로드하지 않았다(1회, 1.0.0 기록과 같은 모양).
- independent-reviewer 설명의 라우팅 케이스 둘: unknowns 스킬도, reviewer·scout도 뜨지 않았다(각 1회).
- claude-fable-5-2로는 돌리지 않았다. 라우팅은 Opus로 돌리면 충분하다(소유자의 말: "라우팅 테스트는 opus로 충분하다는 의미이다.").

**잰 적 없는 것**: 1.1.0에서 설명이 바뀌지 않은 여섯 함수(brainstorm, deviation-log, prototypes, quiz, teach-me, tweakable-plan)의 케이스는 1.0.0 뒤로 다시 돌리지 않았다. 1.0.0 첫 측정에서 통과한 비코딩·unknown-cell·네거티브 케이스 가운데 1.1.0의 38개에 들지 않은 것도 지금 게이트로는 돌리지 않았다. 경계 케이스(`What are the unknowns in this plan?`)는 한 번도 돌리지 않았다. 0.17.0과 비교하는 실행은 하지 않았다.

## 경계와 남은 위험

| # | 경계 | 상태 (1.1.0) |
|---|---------|-------------------|
| 1 | 함수 이름이 섞인 평범한 문구("Quiz me", "인터뷰해줘") | **게이트로 해소.** 게이트를 바꾼 뒤 일곱 케이스가 아무것도 로드하지 않았다(각 1회). `neg-plain-phrase-does-not-load-unknowns`("Run the operating loop on this.")는 3회 중 1회 `unknowns`를 로드했으나 라우팅 실패 기준(3회 중 2회)에는 못 미친다 |
| 2 | 이름표를 다른 말로 한 요청(`record a deviation`, 이름표의 한국어 번역) | **허용**(소유자 판정 2026-11-26). `결재받을 수 있게 설득 문서 만들어줘`가 buy-in을 시작하는 것도 허용(소유자 결정 2026-12-02, 3회 중 3회 로드) |
| 3 | "unknowns"를 보통 명사로 쓴 요청 | **세미콜론 뒤 절로 해소.** `neg-word-1`~`-6` 여섯 케이스가 모두 아무것도 로드하지 않았다(각 1회, 그중 하나는 1.0.0 첫 측정에서만 돌림) |
| 4 | `unknowns`가 어느 함수를 고르는가 | **본문이 판단.** description이 아니라 `unknowns` 본문의 표가 정한다. 빗나간 것처럼 보인 두 요청은 위 '측정' |
| 5 | tweakable-plan과 기본 plan mode | **경계는 본문 안.** 바꿀 만한 결정이 없는 일에는 짧은 계획이 나온다(문턱 숫자 없음) |
| 6 | 에이전트 independent-reviewer·unknowns-scout와 다른 워크플로의 리뷰·조사 에이전트 | **해소(0.9.2), 문구 유지.** 두 description의 "only when the user names this agent or an unknowns skill … calls for it"와 "use the agent that workflow names"를 `tests/test_agent_descriptions.py`가 고정한다. 세 `neg-unnamed-*` 케이스는 1.0.0 첫 측정에서 통과했고, independent-reviewer 설명을 바꾼 1.1.0에서는 그 설명의 케이스 둘이 통과했다 |
| 7 | 내장 `loop` 스킬 | **해당 없음.** 이 플러그인에는 loop 스킬이 없다. `neg-interval-loop-does-not-fire-unknowns`는 1.0.0 첫 측정에서 통과했다 |

- 따로 올리는 경우: 이름표 없는 함수 다섯은 `unknowns` 없이 설치되면 게이트가 성립할 수 없다. README가 `unknowns`와 함께 올리라고 안내한다.
- 스킬이 많아 스킬 목록 예산이 넘치는 경우는 1.0.0 뒤의 어떤 description으로도 재지 않았다. 0.x의 측정 기록은 커밋 `400af13`의 `docs/trigger-eval-*.md`에 있고, 그 수치는 각 기록이 밝힌 버전의 description에 대한 것이다.
