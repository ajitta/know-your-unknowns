# 트리거 × 스킬 매트릭스 (description은 2026-12-08 1.1.0에서 바뀐 뒤 그대로)

스킬 열한 개가 각각 어떤 말에 로드되는지(frontmatter `description`의 게이트), 그리고 그 경계를 어디까지 쟀는지를 적는다.

## 시작 규칙: 단어 "unknowns"로 시작하는 것은 `unknowns` 하나

게이트 문장과 시작 규칙(단어 "unknowns"는 `unknowns`만 시작하고 함수는 `unknowns`가 돌린다, 슬래시 명령은 description을 거치지 않는다, 평범한 요청은 트리거가 아니다)은 `.claude/rules/skill-writing.md` 18번이 정하고, 게이트 문장은 `tests/test_portability.py`가 글자 그대로 고정한다. 함수 이름을 말로 부르는 것("use the interview skill")도 그 함수를 시작하지 않는다.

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

CI에서 `tests/test_trigger_containment.py`는 두 가지를 검사한다: README가 트리거로 내세운 영어 문구가 그 스킬의 description에도 있는가(한글 문구는 건너뜀), 그리고 README.ko.md가 내세운 한국어 문구 가운데 하나라도 그 스킬의 `trigger-ko-*` 프롬프트에 있는가(모든 문구를 덮는다는 뜻은 아니다). 거꾸로 description에만 있고 README에는 없는 문구는 검사하지 않으므로, 그쪽은 이 표로 기록한다.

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

**따옴표 밖의 이름에 주의**: description 맨 앞의 이름("Teach me my unknowns —", "Blind-spot pass —")은 따옴표 트리거가 아니다. blindspot의 경우 맨 앞 이름은 "Blind-spot pass", 게이트의 이름표는 "blind spot pass"로 서로 다른 것이다.

## 측정

어느 측정이든 Skill 호출과 세션 기록에서 무엇이 로드됐는지만 읽었다. 수치와 한계는 `CHANGELOG.md` 1.0.0과 1.1.0의 Checked, 그리고 1.1.2의 Changed (developer-only)에 있는 2026-12-21 실행 항목에 있다.

**잰 적 없는 것**: 1.1.0에서 설명이 바뀌지 않은 여섯 함수(brainstorm, deviation-log, prototypes, quiz, teach-me, tweakable-plan)의 케이스 가운데 `trigger-*`는 2026-12-21에 1.1.1 사본으로 플러그인이 있는 쪽과 없는 쪽 한 번씩 돌렸고(`claude plugin eval`, CLI 기본 effort; 있는 쪽에서 22개 모두 자기 함수를 로드) 나머지는 1.0.0 뒤로 다시 돌리지 않았다. 1.0.0 첫 측정에서 통과한 비코딩·unknown-cell·네거티브 케이스 가운데 1.1.0에서 돌린 라우팅 케이스 38개에 들지 않은 것도 지금 게이트로는 돌리지 않았다. 경계 케이스(`What are the unknowns in this plan?`)는 한 번도 돌리지 않았다. 0.17.0과 비교하는 실행은 하지 않았다.

## 경계와 남은 위험

| # | 경계 | 상태 (1.1.0) |
|---|---------|-------------------|
| 1 | 함수 이름이 섞인 평범한 문구("Quiz me", "인터뷰해줘") | **게이트로 해소.** 게이트를 바꾼 뒤 일곱 케이스가 아무것도 로드하지 않았다(각 1회). `neg-plain-phrase-does-not-load-unknowns`("Run the operating loop on this.")는 3회 중 1회 `unknowns`를 로드했으나 라우팅 실패 기준(3회 중 2회)에는 못 미친다 |
| 2 | 이름표를 다른 말로 한 요청(`record a deviation`, 이름표의 한국어 번역) | **허용**(소유자 판정 2026-11-26). `결재받을 수 있게 설득 문서 만들어줘`가 buy-in을 시작하는 것도 허용(소유자 결정 2026-12-02, 3회 중 3회 로드) |
| 3 | "unknowns"를 보통 명사로 쓴 요청("too many unknowns in this estimate") | **`unknowns` 게이트의 "the word used in passing is not a call"로 해소.** `neg-word-1`~`-6` 여섯 케이스가 모두 아무것도 로드하지 않았다(각 1회, 그중 하나는 1.0.0 첫 측정에서만 돌림) |
| 4 | `unknowns`가 어느 함수를 고르는가 | **본문이 판단.** description이 아니라 `unknowns` 본문의 표가 정한다. 함수를 지목하지 않은 요청에서 `unknowns`가 interview를 먼저 돌린 것(`unknowns로 계획 세워줘`, `Use unknowns to help me get sign-off …`)은 빗나감으로 세지 않는다(소유자 결정 2026-12-02, `CHANGELOG.md` 1.0.1) |
| 5 | tweakable-plan과 기본 plan mode | **경계는 본문 안.** 바꿀 만한 결정이 없는 일에는 짧은 계획이 나온다(문턱 숫자 없음) |
| 6 | 에이전트 independent-reviewer·unknowns-scout와 다른 워크플로의 리뷰·조사 에이전트 | **해소, 문구 유지.** 두 description의 "only when the user names this agent or an unknowns skill … calls for it"와 "use the agent that workflow names"를 `tests/test_agent_descriptions.py`가 고정한다. 케이스는 `neg-unnamed-*` 셋 |
| 7 | 내장 `loop` 스킬 | **해당 없음.** 이 플러그인에는 loop 스킬이 없다. 케이스는 `neg-interval-loop-does-not-fire-unknowns` |

- 따로 올리는 경우: 이름표 없는 함수 다섯은 `unknowns` 없이 설치되면 게이트가 성립할 수 없다. README가 `unknowns`와 함께 올리라고 안내한다.
- 스킬이 많아 스킬 목록 예산이 넘치는 경우는 1.0.0 뒤의 어떤 description으로도 재지 않았다. 0.x의 측정 기록은 커밋 `400af13`의 `docs/trigger-eval-*.md`에 있고, 그 수치는 각 기록이 밝힌 버전의 description에 대한 것이다.
