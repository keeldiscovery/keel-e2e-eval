# Tasks -- spec 180 (the story read back-test, and the mirror of keel-cloud 298, contract 109)

Base: `origin/master` `a227542` (the spec commit on `2ebbb87`, spec 179 merged). Built 2026-11-30 (18:14 ET onward) by a
builder (Claude Fable 5.1) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-eval-180`, branch `spec-180`.
keel-cloud read from keel-cloud-docs master `93be24e7` (298 merged, contract 109) through the worktree's sibling links
(`../keel-cloud-docs`, `../keel-web`); its `build/classes/java/main` was stale (2026-11-29 21:43) against that master
and recompiled read-only there (`./gradlew --offline compileJava`, 18:14 ET; no commit on that checkout). **ONE paid run**
(FR-5, below); nothing else paid: no judge walk, no stack, no film. Pushed after every commit; not merged.

- [x] T0 Set up: the worktree (`.git` a file), the main checkout's `.venv` symlinked, the siblings linked beside it; the
  base's `make unit` measured on the pristine worktree before any edit (below).
- [x] T1 FR-1 the fixtures (`18849b4`): `fixtures/story-reads/<case>.json` x 27 and `expected.json`, copied (`cp`) from
  the scratchpad's `story-read-test-c/cases/*.json` (the contexts, not the `.req.json`) and `expected.json`; no case
  edited.
- [x] T2 FR-2 / FR-3 the runner (`acbed76`): `harness/story_plan.py`, `evals/story_reads.py`, `make story-reads`,
  `evals/tools/story_read_request/StoryReadRequest.java`.
- [x] T3 FR-4 the mirror (`bd99bf9`): `harness/interviewer_fake.py`, `harness/interviewer_screens.py`,
  `harness/follow_ups.py`, `quality/readers/follow-ups-judge.md`, `evals/three_views_strangers.py`, the 174 stub and
  walk, `tests/test_the_story_read_back_test_180.py` (13 tests).
- [x] T4 FR-5 the one paid run: `runs/20261130T233306Z-story-reads/story-reads.md`, its copy
  `specs/180-the-story-read-back-test/story-reads-sheet.md`; this file.
- [x] T5 the final `make unit`; this file closed.

## How each FR is met

- **FR-1 The fixtures** -- 27 contexts exactly as the cloud builds the reading's context (`story {prompt, text}`,
  `board {steps, act, limits[{k, limit}], cost, costs[{k, cost}]}`, `follow_ups`, `answers`): the dock five, the
  payroll four, the three YC boards x six strangers (same way all limitations, same way one missing, another way with
  its own limitation, another way bare, a thin story, the thin story's second round -- `*-r2-*`, `follow_ups` naming
  the way). `expected.json` per case: `way`, `hit`, `own`, `pain` (null: not scored), `plan` (`limit` / `wayq` / `way`
  / `cost`, `?` where it may or may not come), `round2`. `test_the_27_fixtures_and_their_expectations_hold_the_readings_shape`.
- **FR-2 The runner** -- `evals/story_reads.py` (`make story-reads`, `K=` a needle, `N=` runs, `DRY=1`): the request
  built by the cloud's OWN classes through `evals/tools/story_read_request/StoryReadRequest.java`, compiled at run time
  (`javac`) against the sibling's `build/classes/java/main` plus the Gradle cache's Jackson jars (the newest of each),
  refused by name where the classes are missing or older than the sibling's HEAD commit -- `ExecutorPrompt.SYSTEM_PROMPT`,
  `ExecutorPrompt.render` of the payload (the instruction read from the sibling's `experience-read.md`, the context, no
  history, an empty input, `StoryContracts.contract(EXPERIENCE_READ)` AS IT IS -- the scratchpad's widening dropped:
  298's contract carries `way_question` on its own, nullable string 200, required), `EnvelopeSchema.of` as the
  `StructuredOutput` tool's schema, `InferenceCharge.EXPERIENCE_READ.maxTokens()` (48,000). The call (`body_of`,
  `read_once`): `claude-sonnet-5-5`, `output_config.effort` medium, `thinking: {type: adaptive}`, the tool offered,
  `tool_choice` unset, 120 s, three threads, one retry on a transport error or 429/5xx; a reply with no `tool_use`
  block is counted `prose` and its JSON parsed from the text. Per read: seconds, output tokens, the result, the plan
  (`harness/story_plan.py`) and the refusals. The seam: no module under `instructions/` renders this kind (they shell
  Gradle for the corpus tests and the compare engine), so the small dump class the spec allows is used.
  `harness/story_plan.py` = `StoryFollowUps.plan` and `refusal` as 298 leaves them, rule for rule, with
  `StrangerGrammar.fault` (Y1-Y7) and `SpokenForm.words` ported; `Refused` collects what the guard refused. **Proof**: a
  Java oracle (scratchpad `dump180/PlanOracle.java`, calling the cloud's real `StoryFollowUps.plan` / `refusal` on the
  81 baseline reads with `ExperienceTold.Board` and `KeptAnswers.FollowUp`) and the port agree on every plan and every
  refusal reason of the 81 (0 mismatches); the port re-scores the baseline to the spec's line exactly (p50 2.1, p90
  3.1, max 4.9, prose 0, way 81, pain 81, hit 72, own 72, plan 69, rules 81/81).
- **FR-3 The sheet and the verdict** -- `runs/<stamp>-story-reads/story-reads.md` (the repo's `runs/<stamp>-<slug>`
  shape): the head (keel-cloud sha, the instruction's sha256, the contract, the rung), the baseline of 2026-11-30 as
  the spec words it, the rung line (n, p50, p90, max, over 8 s, prose, errors), the accuracy line, the plan line, the
  rule-check line, the refusals, the dollars; then one row per case per run (seconds, out tokens, the five marks
  `whopq`, the read's `way_match` / `limits_hit` / `own_limits` / `pain`, the plan with its words, any refusal). PASS
  iff the four RULE checks hold on every read AND prose 0 AND p90 <= 4 s AND way >= 95 % AND pain >= 95 % AND hit >=
  80 % AND own >= 80 %; a FAIL names the case and the rule (`verdict.reasons`, the sheet's *The rule breaks*). The exit
  code: 0 PASS, 1 FAIL, 2 refused.
- **FR-4 The mirror** -- `interviewer_fake.STORY_FOLLOW_UP_ORDER` = (way, limit, cost): the way first (alone where
  unknown), then the limitations or the way question, then the pains, the cap of three across both rounds;
  `WAY_FRAME` (*When you ..., what gets in your way?*), `story_follow_up_kind` reads it as `limit`,
  `follow_up_answer` answers it with their way said back, `story_follow_up_faults` accepts it (no `limitK`; a fault on
  the fake stack, which writes no way question). `Player.served_follow_ups` appends the second round a later reply
  served on an item of the first (the way's window). The 174 stub page appends `storyFollowUps` from a follow-up's
  window; `test_the_ways_window_serves_a_second_round_answered_on_its_own_windows` walks it (the way alone, su-2 and
  su-3 numbered on, all three answered on their own windows, `conversation_verdict` ok, `window_faults` none).
  `follow_ups.way_said_back` + `code_reads` (the way question says THEIR WAY back) and the judge prompt's rule 2.
  Contract 109: `CONTRACT_180 = 109` (`test_contract_109_...`: `x-keel-contract` >= 109, the second round documented on
  the `story_follow_up` window's reply, `composeAgain` / `round=` / `secondRound` in the cloud). The fixed lines
  unchanged (`STORY_WAY`, `STORY_LIMIT`, `STORY_COST` pinned to `PassageComposer`).
- **FR-5 Cost** -- one run, 2026-11-30 18:33 ET (`20261130T233306Z`), 81 reads in 64 s: 626,580 input / 25,248 output
  tokens, **$1.51** at list (Sonnet 5.5 $2 / $10 per MTok). Nothing else paid.

## The one paid run (FR-5) -- PASS

`runs/20261130T233306Z-story-reads/story-reads.md` (copy: `story-reads-sheet.md` beside this file), keel-cloud
`93be24e7`, instruction sha256 `bdaa99ec74fa3ef1`, contract 109, keel-e2e-eval `bd99bf9`:

- rung: n=81 p50=2.2 s p90=2.9 s max=4.3 s over_8s=0 prose=0 errors=0
- accuracy: way **81/81** hit **73/81** own **72/81** pain **81/81** (pain null on 27: not scored, counted held)
- plan: right **73/81**; rule checks **324/324** (81 reads x the four rules); refused by the guard 6
- **PASS**: every rule on every read; prose 0; p90 2.9 <= 4; way 100 %, pain 100 %, hit 90 %, own 89 %.

The 8 plan misses are the baseline's families, read judgement, never a rule: `auth-jess-differs-none` x3 (the late
prior auth read as the stranger's own limitation: `own` true, so no way question -- the cost alone); `dock-dwayne-two-
of-four` x3 (limitation 1 read as hit, 2 not: by meaning both sides defensible); `dock-marcus-same-all` r3 and
`dock-rosa-new-limit` r1 (limitation 2 not read as hit); `pay-p1-same-all` x3 (limitation 0 not read as hit -- the story
says it by meaning). `dock-hamid-guess` x3 miss `own` only (the way null: the way alone, as the rule says). The six
refusals are all one line: the lien board's cost question *And the payment run slipping and subs calling about their
money, how much does that cost you?* refused by `StrangerGrammar` Y1 (*their* beside *you* in one sentence) on
`lien-pete-differs-none` and `lien-sandra-differs-own` every read -- the fixed *What did it cost you?* stood (a finding
for keel-cloud, below).

## `make unit`

- The base (`a227542`, the pristine worktree before any edit, 18:16-18:24 ET): **126 failed, 6411 passed, 192 skipped**
  (the same 126 as spec 179's final: keel-web source pins in `test_cloud_245_250_248_web_186_190_mirror_154`,
  `test_interviewer_screens`, `test_three_views_157` and friends, none of this spec's).
- The branch (`dc28ecb` + DRIFT, 18:34-18:42 ET): **126 failed, 6427 passed, 192 skipped in 7m 39s** -- the same 126 reds
  as the base by name (0 new, 0 gone), +16 green: the 13 of `test_the_story_read_back_test_180.py`, the re-cut
  `test_a_plan_by_298s_order_holds_and_each_break_is_named`, `test_the_ways_window_serves_a_second_round_answered_on_its_own_windows`.

## DRIFT

`runs/DRIFT.md` #177 (the finding) and #178 (a-g, the not-foreseen), restated:

- **#177 (finding, keel-cloud 298 / spec 123's `StrangerGrammar` Y1)**: the guard refuses a cost question whose pain
  names a third party's possession -- *And the payment run slipping and subs calling about their money, how much does
  that cost you?* -- as *you and they in one sentence* (Y1 reads *their* as the stranger), so on the lien-waiver board
  every read falls to the fixed *What did it cost you?* (6 of 81 here; 8 of 81 on the baseline's reads re-scored with
  the cloud's own guard, where the sheet of 2026-11-30 counted 1 because its `score2.py` guard had no grammar check).
  The plan's kinds do not move (the fixed line is the cost's slot), so no rule and no mark is scored around it; the
  cloud's call whether Y1 should spare a *their* that is not the stranger's.
- **#178 (a) Contract 108 had no pin in the harness** (spec 179's is 107; keel-cloud 297 was mirrored by no eval spec): the
  spec's *109 pinned where 108 is* is met by the new `CONTRACT_180 = 109` in `tests/test_the_story_read_back_test_180.py`
  (`>=`, as 179 pins); no existing pin moved.
- **The sheet's folder** is `runs/<stamp>-story-reads/story-reads.md` (the repository's `runs/<stamp>-<slug>` shape,
  `harness.evidence`), not the spec's literal `runs/<stamp>/story-reads.md`.
- **The founder's first name** is not in the fixtures' contexts (the cloud's plan takes it from the project): the port
  and the runner pass `None`, so the guard's *the founder's name* rule is tested (`test_the_guard_...`) but never fires
  on the 27.
- **The Anthropic SDK is not in the venv** (`requirements.txt` has none; `import anthropic` fails): the runner calls the
  Messages API with `requests`, the door `quality/film_reader.py` and the 177 judge use, in the executor's shape; no
  new dependency.
- **The judge walks (177) are not re-run** (the spec's FR-5): the way question's rule 2 is in the prompt and in
  `code_reads`, exercised by the unit tests alone.

## Commits

| Commit | What |
|---|---|
| `18849b4` | T1 the 27 fixtures and expected.json |
| `acbed76` | T2 story_plan.py, story_reads.py, make story-reads, the dump class |
| `bd99bf9` | T3 the mirror of 298, test_the_story_read_back_test_180.py |
| `dc28ecb` | T4 the paid run's sheet, tasks.md |
| (this) | T5 the final make unit, DRIFT #177 / #178, tasks.md closed |

Tasks: 6 of 6 `[x]`.
