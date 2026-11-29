# Tasks -- spec 176

Base: `origin/master` `ba52f28` (spec 175 merged) + the spec at `a6cbc69`. Built 2026-11-29 (10:44-11:25 ET) by a
builder (Claude Fable 5.1) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-eval-176`, branch `spec-176`.
Nothing paid: no model, no key, no vendor; the local stack with keel-cloud's fakes (the fake transcriber, the fake
readings, the fake voice, the fake classifier) and the scripted runtime; no network but `git push` of this branch.
keel-cloud read from keel-cloud-docs master -- `0736daea` (292 + 293 merged, contract 104) when the spec was written and
read, `4a0caa30` (294 merged at 10:58 ET, contract 105) by the time the stack booted and the walks ran (294 touched no
transcribe, answers, timeline or respondent-instruction source); keel-web from master `4ea4dacb` (291 merged, contract
103); both through the worktree's sibling links (`../keel-cloud-docs`, `../keel-web`).

- [x] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked), the base's `make unit`, this file.
- [x] T1 FR-1 the window on the wire: the transcribe readers carry `window`; `interviewer_fake`'s rule and its faults;
  the harness's own transcribes say the window; `window_checks` on every orb and face walk.
- [x] T2 FR-2 the answers block: `three_surfaces`' readers of `interview.followUps`, the timeline, the cap, the Insights
  quotes.
- [x] T3 FR-3 the two walks: `three_views.no_sayer_walked` (`make e2e-176`), green on the local stack (run 3, 11:12-11:16
  ET).
- [x] T4 FR-4 the spec's tests (31), the touched tests, `make unit` against the re-measured base, DRIFT #162-#166,
  AGENTS.md's line, this file.

## How each FR is met

- **FR-1 The window on the wire** -- `harness/interviewer_fake.py`: `WINDOW_STORY` / `WINDOW_STORY_FOLLOW_UP` /
  `WINDOW_FOLLOW_UP` (`WINDOWS`), `WINDOW_SECONDS` 120, `windows_said(transcripts)`, `window_faults(transcripts,
  gate_item, follow_up_item, story_follow_up_items, story_told)` -- a windowed recording names one of the three with
  the cap of 120 (`story` on the gate's item, `follow_up` on the served `FollowUp.itemId`, `story_follow_up` on a served
  `StoryFollowUp.itemId`); a plain one (the mic test first, the screener, the pilot ask) no window and no cap; a
  two-minute recording with no word on the gate's item is `STORY_LOST`, by name (*a page that forgets the window loses
  the story*); on a walk with no story (the No-sayer) no `story` / `story_follow_up` at all. `transcribe_log_faults`
  reads the cloud's `transcribe item=...` lines (`item=problem.prevalence` the mic test; `item=story` only where a story
  was told). `Player.transcripts` (`interviewer_screens`), `vectors_screens._transcribed` and
  `interviewer_leg._transcribed` carry the request's `window`; `three_views_strangers.window_verdict` /
  `window_checks` run inside `conversation_checks`, so every orb and face walk of the 157 chain asserts `windowsSaid`.
  The harness's own transcribes: `_dry_run_transcribe` sends `window: story` on the dry run's gate id and
  `window: follow_up` on the twin's id, and adds `follow_up_plain` (the twin's id with no window: 422 ITEM_NOT_ON_FORM),
  `wrong_word` (`mic_test`: 422 SHAPE_MISMATCH) and `story_plain` (the gate's id with no window: 200, written down as
  the mic test, nothing kept); `_recorded_follow_up`'s why says `window: follow_up`; the pilot ask sends none.
  `story_screens`' wire tellings transcribe nothing (the founder's beats are text): nothing moved there.
- **FR-2 The answers block** -- `harness/three_surfaces.py`: `follow_ups_of(detail)`, `follow_up_parts(timeline)`,
  `part_text`, `FOLLOW_UP_ROW_KEYS`, `NO_SAYER_PARTS` (gate, follow_up, question, follow_up); `timeline_faults` (KEPT
  with parts; the `story` part only where a story was told; the kinds in order where given; every follow_up part with
  its dimension, its question and one recording with words); `answers_block_faults` (the rows' shape, order and
  dimensions; each row's `text` the n-th follow_up part's last recording's words and its `question` the part's; `apart`
  as given); `cap_faults` (the first two owed asked, a rung past the cap neither a row nor a part, the Insights card's
  `capped` where one is handed); `insights_quotes_faults` (every PROBLEM-rung quote on Insights is some person's
  `followUps[].text`). `NONE_OF_THESE`, `RUNG_PHRASES` / `rung_of_why` (below).
- **FR-3 The two walks** -- `evals/three_views.py`: `NO_SAYER_LEGS`, `NO_SAYER` / `YES_SAYER` (the plans),
  `problem_project_on_the_wire` (a PROBLEM project from the landing, the payroll story of keel-cloud's own
  `fake-readings.json` told on the wire with `StoryWire`, the yes, the build, the window, the calibration answered at
  the yes, the plan complete, the lock once with Keel's door stood in, the questions on the own door), `no_sayer_walked`
  (the contract read, the instruction digests, the project, two TEXT links on the wire, `one_person_walked` twice, the
  Insights quotes over the scripted runtime's THEMES, the cap named), `one_person_walked` (the orb walk by `link_walk`
  with the plan; the response; `window_checks`; the cloud's log from the walk's offset; the detail and the timeline
  through `timeline_faults` / `answers_block_faults` / `cap_faults`; `interview.items`; the kept list off the clip
  store and `GET .../audio/story/1`; `founder_popup`), `founder_popup` (keel-web 291's selectors: the chips, the kept
  answers fetched, the rows and their words, the gate row's next sibling, the Frequency and Importance blocks, the story
  row, the marks, the first mark pressed -> `data-tab` audio and `audio-interview`'s `src`), `transcribe_lines`,
  `kept_list`. `three_views_strangers.link_walk` takes the plan's `none_of_these` (the escape said in its own words)
  and `two_picks` (a second row said on *And one more?*). `Run(legs=)` takes a leg set of its own; the 157 chain is
  untouched. `evals/e2e_176_no_sayer.py` + `make e2e-176`; `three_views_report.no_sayer_markdown` /
  `write_no_sayer_report` (`runs/176/<cloud>-<web>/report.md`, **MAX_FOLLOW_UPS = 2** named). `CONTRACT_176` = 103.
- **FR-4 Unit** -- `tests/test_the_no_sayer_walked_176.py` (31 tests: the window rule and every break of it named, the
  log's items, the walk's verdict, the harness's own transcribes, keel-web's `windowWord` and types, the contract's
  `noSayer` example read as the block, the timeline / block / cap / quotes faults, the two people's owed rungs, the
  plan keys, keel-web 291's selectors and kickers, the cloud's `MAX_FOLLOW_UPS`, the report, the instruction digests,
  the leg / runner / make target, contract 103) plus the touched `test_one_more_thing_075` (the dry run's call
  shapes). `make unit` below; DRIFT #162-#166; AGENTS.md's Spec 176 line.

## The two walks (the founder's acceptance), run 3 on the local stack, 11:12-11:16 ET

The stack: keel-cloud-docs `4a0caa30` (master; 292, 293, 294 merged; `x-keel-contract` 105), keel-web `4ea4dacb`,
keel-runtime `3988131`, keel-e2e-eval `b839406` + the T3 fixes (committed as `5d57c98`). `make e2e-176`: **1 passed,
34 checks ok, 0 failed** (260 s). The report is kept at `specs/176-the-no-sayer-walked/report-local-run.md` (the bundle
`runs/176/4a0caa30-4ea4dacb/20261129T161200Z` is local, `runs/` is ignored). Runs 1 and 2 (11:02, 11:04 ET) were the
builder's: run 1 stopped at the lock (the guide's welcome scrim over the ready page), run 2 misread every why's rung
(DRIFT #165); the product held on both.

**Walk 1 -- the No-sayer (No at the gate, *None of these* on Importance).** Owed Prevalence then Importance; asked
`[problem.prevalence, problem.importance]`, the response 201 (`recency: false`, no story, the Importance answer alone
with no option id, two follow-ups RECORDED).
- The windows seen on the wire: `[None, None, follow_up, follow_up]` -- the mic test and the screener's window plain on
  the gate's item, both whys `window: follow_up` on the served `FollowUp.itemId` with `maxSeconds` 120; no story window.
  The cloud's log: `item=problem.prevalence, problem.prevalence, follow_up, follow_up` -- never `item=story`.
- The timeline: `gate, follow_up (problem.prevalence), question, follow_up (problem.importance)` -- no story part; each
  follow_up part with its question and one recording with the words. `interview.items` = `[problem.importance]`.
- The answers block: `problem.prevalence` *How do you check the payroll before it goes out, and why doesn't this issue
  happen to you?* -> *We check it twice before it goes out, so it rarely gets that far.*; `problem.importance` *You
  said none of these. What would you most like made easier instead?* -> *Those take more of my week than this one
  does.*; both `apart` false, the texts the timeline's.
- The kept list (`kept.json`): `problem.prevalence/1, follow_up/1, problem.importance/1, follow_up/2` -- no `story/*`;
  `GET .../audio/story/1` 404.
- The popup opened on `audio`; the chips **No 0:00 · Follow-up 0:02 · Importance 0:05 · Follow-up 0:08** (no *Their
  story*); the player fetched the four kept answers. Answers: two `answer-follow-up` rows, each *Keel asked{question}They
  said{text}* with a play mark; Prevalence's the gate row's next sibling; Importance's inside its block; no story row;
  4 marks. The first mark pressed: `data-tab` audio, `src` `/v2/clips/f09563e1-...` = the Prevalence follow_up part's
  clip.

**Walk 2 -- the yes-sayer (Yes, the story, *Now and then*, two other rows on Importance).** Owed Frequency then
Importance; asked `[problem.frequency, problem.importance]`, the response 201 (`recency: true`, the story, *Now and
then*, two Importance picks neither the own row, two follow-ups RECORDED).
- The windows: `[None, None, story, story_follow_up, story_follow_up, story_follow_up, follow_up, follow_up]` -- the
  story on the gate's item, its three follow-ups on their own items, both whys on the `FollowUp.itemId`, every one at
  120. The log: `problem.prevalence ×2, story ×4, follow_up ×2`.
- The timeline: `gate, story, question (Frequency), follow_up (problem.frequency), question (Importance), follow_up
  (problem.importance)` -- the story part with its recording and the words.
- The answers block: `problem.frequency` *You said now and then. What's different on the times it doesn't happen?* ->
  *It depends on how many changes came in that week.*; `problem.importance` *Why did the ones you picked matter more to
  you?* -> *Those take more of my week than this one does.*; `apart` false.
- Kept: `story/1..4` among them; `audio/story/1` 200. The chips **Yes 0:00 · Their story 0:02 · Frequency 0:13 ·
  Follow-up 0:16 · Importance 0:19 · Follow-up 0:24**. Answers: the story row drawn, Frequency's follow-up inside the
  Frequency block, Importance's inside its block, 6 marks; the first mark plays the Frequency follow_up part's clip.
- **The cap of two, named: `MAX_FOLLOW_UPS = 2`** (keel-cloud `InterviewService.MAX_FOLLOW_UPS`, 270 FR-2). The check
  reads *the first 2 owed asked, none owed past it on a three-rung study* -- see judgement call 2.

Both walks: the respondent instruction files' sha256 unchanged (`respondent-questions.md` `44f2840f...`,
`respondent-review-readback.md` `0de7f89f...`, `respondent-review.md` `1f212419...`, keel-cloud 293's pins); the
Insights quotes on Prevalence, Frequency and Importance are the two people's `followUps[].text`.

## Judgement calls

1. **The window rule is held by the cap, not by a guess at the step.** The cloud's and keel-web's records agree that a
   windowed recording carries `maxSeconds: 120` and a plain one no cap, and that only the word tells the mic test from
   the story on the gate's item -- so `window_faults` reads: a word -> the cap of 120 and the item the word owns; no
   word -> no cap; a 120 with no word on the gate's item is `STORY_LOST`. The first recording is the mic test (plain).
   Which recordings a page sends (the screener's, the pilot's) is read, never pinned (#166 d).
2. **The third owed rung does not exist on a three-rung study.** keel-cloud 292's walk 2 asks for *the third owed rung
   stored notSent*; a PROBLEM study's rungs are Prevalence, Frequency, Importance, and a Yes at the gate is owed at most
   Frequency and Importance. `cap_faults` reads the cap where a rung is owed past it (neither a row nor a part; the
   Insights `capped`), the check says so by name, and the report names `MAX_FOLLOW_UPS = 2` for the founder. A stored
   `notSent` row is not served on any route (`NOT_SENT_READ_AS` = the Insights `capped`), so the wire's sight of it is
   the count.
3. **A why's rung is read by its phrase, never by the whole line** (DRIFT #165): keel-cloud 293 fills the line per
   person, so `_why_of`'s whole-line match sent every why to Importance; `rung_of_why` reads the phrase the wording and
   the fallback share, and the walk's `asked` comes off the response the page sent. The lines are spec 177's.
4. **The rungs asked are the page's, the screen's whys are held to them**: `one_person_walked` compares the response's
   `followUps[].dimension` to the owed order and the screen's whys (by phrase) to that -- the page knows the rung from
   the route; the walk never composes.
5. **The kept list is read off the clip store on disk** (`runs/.stack/clips-<profile>/interviews/{id}/kept.json`): no
   route serves it; the spec's *through the audio route* is read as `GET .../audio/story/1` (404 on the No-sayer, 200
   on the yes-sayer) beside the file. A file not on disk is a note, never a pass.
6. **The leg is its own run (`make e2e-176`), not a leg of the 157 chain**: the chain's legs and its report are pinned
   by 157's tests and take an hour; the founder's acceptance is two walks on one locked problem study, told on the
   wire in four minutes. `Run(legs=)` keeps the chain's default.
7. **The payroll entry is keel-cloud's own `fake-readings.json`** (the prototype's payroll room, spec 259's acceptance
   story), told on the wire as 157's wire telling does (`StoryWire`), never a corpus entry: the eval writes no trade
   word (the 157 rule).
8. **The window said is asserted on every orb and face walk of the 157 chain too** (`window_checks` inside
   `conversation_checks`, `stop=False`): FR-1 says *the respondent walks*; the chain's walks are those.
9. **`CONTRACT` moves to 103, not 104 / 105**: the spec mirrors 292; 293's lines are 177's and 294's demo nobody's yet.
   161's and 175's `== CONTRACT` pins stay red as they were (owed to the mirrors), and this spec's test reads `>=`.
10. **The told card is not a reader of the block**: it draws the story's follow-ups (keel-cloud 287 / 291, not rungs);
    the three surfaces read it through `three_surfaces` and the Insights quotes check.
11. **The guide's welcome is skipped at the lock** (`press_lock` -> `pass_the_welcome`): a ready page reached straight
    from the wire draws keel-web 080's scrim over the primary (run 1 stopped on it); the chain's legs reach the page
    after the story screens, which skip it themselves.
12. **The base is re-measured**: keel-cloud-docs master moved to `4a0caa30` (294) at 10:58 ET, after the first base run
    (10:50-10:56 ET, 129 / 6231 / 194 at `0736daea`); the base tree (`git archive ba52f28`, the same venv, the siblings
    by absolute path) was run again right before the final run, against the same checkouts.
13. **Commit attribution**: the brief's (Claude Fable 5.1), which is this session's model.

## make unit

The main checkout's `.venv` (symlinked); the siblings the main checkouts (keel-cloud-docs `4a0caa30`, keel-web
`4ea4dacb`):

- **Base, first** (`ba52f28`'s tree, 10:50-10:56 ET, keel-cloud-docs at `0736daea`): **129 failed, 6231 passed, 194
  skipped**.
- **Base, re-measured** (the same tree, 11:16-11:23 ET, keel-cloud-docs at `4a0caa30`, the same environment as the
  final, run beside it): **129 failed, 6231 passed, 194 skipped**.
- **Final** (`5d57c98` + DRIFT / AGENTS.md / this file, 11:16-11:23 ET): **129 failed, 6264 passed, 194 skipped**
  (+33: the spec's 31 tests and the two rows `evals/e2e_176_no_sayer.py` adds to the scenario-wide checks
  `test_page_object_calls_exist` / `test_scenarios_use_the_stack_addresses`, both green; every test of the base reads as
  it did).

Against the re-measured base, by name (`comm` over the FAILED / ERROR lines):

- **New reds of this spec's: none.** The 129 reds are the same 129 by name.
- **Base reds turned green: none.** Nothing this spec touched was red at the base (the touched `test_one_more_thing_075`
  pins were moved with the call shapes and are green on both).
- **The 129 reds are the base's**, owed elsewhere: 38 in `test_cloud_245_250_248_web_186_190_mirror_154`, 23 in
  `test_interviewer_screens`, 5 in `test_three_views_157` (keel-web 284-286's walker selectors and story lines), 4 each
  in `test_instruction_spoken` (#161 b), `test_follow_up_ladder` (registry 10's lines, spec 177's) and
  `test_cloud_205_208_mirror_132`, 3 in `test_four_questions_161` (its `== CONTRACT` pin among them, the cloud at 105),
  and the rest of the 13x / 14x mirrors, 075, 076, 088, 089, 092, 110, 121, 130, 131, 159, 162, 172 -- keel-cloud
  289-294 (contracts 100-105, charge 26, registry 10) and keel-web 284-291 as built, each owed to its mirror.

## What cloud 292 / 293 / 294 and web 291 did that the spec did not foresee

- keel-cloud is at 294, contract 105 (293: the follow-ups' lines filled per person, `FollowUpQuestion.text` the filled
  line and `Interview.followUps[].spoken` the fallback, the stored `question` on the row and the part, registry 10;
  294: the demo's conversation). The walk is written to 103; the filled lines are read by phrase (#165) and never
  pinned (177's).
- keel-cloud 292's *third owed rung stored notSent* has no rung to fall on in a PROBLEM study (judgement call 2).
- The kept list is a file in the clip store, not a route (judgement call 5).
- The orb's page sends two plain recordings before the whys (the mic test and the screener), none for the pilot ask,
  and four `story` windows for a story with three follow-ups (#166 d).
- keel-web 291's e2e stubs `HTMLMediaElement.play`; the founder's context here does the same (an init script) so the
  mark's press can be read headless.
- The guide's welcome over the ready page reached from the wire (#166 e).

## Commits

| Commit | Task | What |
|---|---|---|
| `c2a662a` | T0 | the worktree, the venv, this file |
| `1c2d9d4` | T1 | FR-1 the window said on the wire |
| `e6ca8ab` | T2 | FR-2 the answers block read |
| `b839406` | T3 | FR-3 the leg, the runner, the make target, the report, CONTRACT 103 |
| `5d57c98` | T3 | FR-3 the walks green on the stack (the rung by phrase, the welcome skipped), the run's report |
| (this commit) | T4 | the spec's tests, DRIFT #162-#166, AGENTS.md's line, this file |

## Open

- The walk of record (paid, on the founder's word, against staging after both deploys): nothing was run here.
- Spec 177: the follow-ups' lines and the judge (keel-cloud 293); the contract 104 / 105 mirrors.
- The yes-sayer's story follow-ups are answered by the walk's generic sentence per question (`fake.follow_up_answer`);
  a scripted answer per board row is the film strangers' (spec 165).
