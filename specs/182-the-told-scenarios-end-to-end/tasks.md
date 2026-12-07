# Tasks -- spec 182

Base: `master` `d68591b` (spec 181 closed). Built 2026-12-06 (from 18:24 ET, the clock) by a builder (Claude Opus 5.5)
in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-182-build`, branch `182-build`. keel-cloud read
at keel-cloud-docs `7bfda3b0` (origin/master, contract 124; `git show`, the checkout untouched), keel-web at master
`dab6bf94`. Staging tag `1a4808c` (the coordinator's deploy log: *"1a4808c is live. Previous was 5309955."*, 18:27 ET).
Pushed after every commit.

- [x] T0 Set up: the worktree (absolute path, `.git` a file), the main checkout's `.venv` symlinked, the base's
  `make unit`.
- [x] T1 FR-2 / FR-3 / FR-4 / FR-5 the pure module `evals/told_scenarios.py` and its tests (`6a27c3d`).
- [x] T2 FR-1 the walk `evals/e2e_182_told_scenarios.py`, `make e2e-182` (`6a27c3d`).
- [x] T3 FR-6 the registry's `plain_name`, keel-web 326's ids in the back-test's readers (`6a27c3d`).
- [x] T4 the live run on staging `1a4808c`, the report below (`2574ab7`, `b051ccf`).
- [x] T5 FR-7 `make unit`, this file closed.
- [x] T6 FR-9 (keel-cloud 340): `price_wizard` -- the two create bodies, the lineage faults, the idea's name; the
  composed sign-off takes the served name (no `OFFER` default); their tests.
- [x] T7 FR-9: `e2e_339_price_wizard.one_study` -- problem, window, solution told and agreed (`agree_a_solution`:
  `IdeaWire`, `entry_idea_beats`), the money study on the solution; the docstring and the Makefile's words. A fake
  wire (a bakery's synthetic entry) holds the solution's request order and the 422 of the old start.
- [x] T8 FR-9: `make unit` against the base `e887127` (142 failed / 6499 passed / 198 skipped): the branch **142
  failed, 6505 passed, 198 skipped** -- 0 new, the six new tests passing. The live run (`make e2e-339 PROFILE=remote`)
  is NOT run by the builder (the gate pair is the coordinator's): owed.

## The live runs (staging `1a4808c`, `PROFILE=remote`, the gate pair from the keychain, never printed)

- **Run 1** (18:35-18:36 ET): founder `told-182-233538`, a project made, stopped at beat 5 -- `422 STEP_OUT_OF_ORDER`
  *beat 5 comes after beat 4, which has no answer yet*. A HARNESS fault: the film walk's beat map (`entry_beats`, the
  old seven) against keel-cloud 319's seven, where beat 4 (the limitations) stays open until `done: true`. Fixed: the
  beats led by the served `next` (`tell_by_next`, `told_scenarios.FOUNDER_BEATS`). Four story turns spent, nothing
  locked; the founder and the unfinished project stay on the twin (nothing is deleted).
- **Run 2, the re-run** (18:37-18:44 ET, 442 s): founder `told-182-233710`, project
  `54f4abc9-4717-45e2-b940-ea7059f26961`; seven beats, the build ready, locked (201), the questions READY. Scenarios 2,
  3, 5, 6 PASS; scenario 4 FAIL on the Frequency question alone; scenario 1 stopped before it answered -- the link's
  first read timed out at `three_views_strangers.interview_of`'s 20 s (the first read speaks the passages on the real
  voice), a HARNESS fault. Fixed: `read_link` (90 s, four tries).
- **Scenario 1 completed** on run 2's project after the fix (18:45-18:46 ET, one more answer, Marcus Bell's unanswered
  link, judged on the change it made, the same `judge`): PASS. Not a third run: one stranger on the same study.
- The report: `report-staging-1a4808c.md` beside this file (the bundle `runs/182/20261206T233710Z/`).

## Findings (product)

1. **The Frequency question on the link does not name what goes wrong.** Served to every stranger (`InterviewItem
   .question` and `spoken.stem`, `framed: "film"`): *How often does this happen to you?* -- keel-cloud 285's
   `ItemFrames.FILM_FREQUENCY` after the problem's film. The clause 328 wrote is stored (the founder's record of the
   new-way stranger reads *How often do you have a shipment go out billed short at the declared size?*), but on a film
   link the stranger never hears it. keel-cloud 324 named this open (*whether the film's link should name the clause
   too*); the founder's acceptance of 2026-12-06 asks for the clause. Not coded around: scenario 4 and the link check
   FAIL on it.

## Judgement calls

1. **Judged on the change.** Each scenario's snapshot against the one before it (the strangers answer in order), so a
   count is credited to the stranger who moved it; scenario 1 completed last is judged the same way on its own change.
2. **The thin Importance answer is *None of these*** (the escape): the rung's why is owed on it (keel-cloud 293's
   *You said none of these. What would you most like made easier instead?*).
3. **The Frequency check is on what the stranger is served** (`question` on the link), never the founder's record.
4. **Spend**: the twin's ledger is not on the wire; the founder's credits read 2,000 -> 0 (the lock's PROJECT 2,000;
   every model job is priced 0 credits). The dollars are Keel's AI on the twin, not measured here.
5. **Not re-cut here**: the older mirrors that pin two follow-ups (`three_surfaces.MAX_FOLLOW_UPS`, specs 075 / 161 /
   176 tests) and `ways_faults`' floor of two stories -- keel-cloud 327 / 323 mirrors of their own; this spec's walk
   carries its own cap of three.

## `make unit`

- The base (`d68591b`, 18:29-18:37 ET): **145 failed, 6434 passed, 192 skipped** (keel-web and keel-cloud pins moved
  since spec 181's 127, none of this spec's).
- The branch (18:56-19:04 ET): **143 failed, 6470 passed, 192 skipped** -- 0 new failures; two of the base's
  (`test_stops_149::test_the_walk_hands_what_ended_it_to_the_record`, `test_wire_probe_146::test_the_journey_carries_
  the_back_tests_own_flag`) pass on the branch and alone, untouched by it (an order dependence, not this spec's).
  The first branch run named one new failure, `test_mirror_follows_117::test_the_leg_reads_154s_ids_and_falls_back_to_
  the_classes`: the stage row's new count read by its id alone; it falls back to the class now, as the card's does.

## Run 3 on staging `1841d52` (the coordinator's word; 19:41-19:48 ET, 464 s)

keel-cloud 333 deleted the fixed film line: after the film the stranger is served the project's stored Frequency
question. Founder `told-182-004104`, project `496cb9a7-529b-4eca-a5c7-89ddd47616c4`; report
`report-staging-1841d52.md`. The link: the story ask PASS (as run 2), **the Frequency question PASS** -- served *How
often do you have a shipment go out billed short at the declared size?* (run 2's finding 1 closed by 333). Reinforce,
New limitation, General answer, Follow-up PASS; New way PASS on every check but *one more teller* (served 2); New cost
FAIL on *one more teller* (served 0) and *a new pain row* (served none) -- the HARNESS read too early: the boxes were on
the stranger's record before the told card counted them, and the pain row (count 1, *hours on the phone, credit issued
for whole*) and the teller landed on the next snapshot. Fixed after the run (`settled(..., before)`: the told card must
count the stranger -- one more teller, or one more guess); not re-run.

## Run 4 on staging `1841d52` with the settle fix (the coordinator's word; 19:50-19:57 ET, 416 s)

Founder `told-182-005058`, project `f1817c33-8347-430f-8586-7472d582ea6f`; report `report-staging-1841d52-run2.md`.
**All six PASS, both link checks PASS** -- the Frequency question served *How often do you have a shipment go out
billed short at its declared size?*. The told card's lag after each answer (seconds from the 201 to the card counting
the stranger, read every second; then to settled): Reinforce 11.5 / 11.5, New limitation 8.1 / 10.4, New cost 9.1 /
9.1, New way 11.4 / 11.4, General answer 3.5 / 8.0, Follow-up 8.0 / 8.0. The last run allowed (no re-run after it).

## The night of 2026-12-06: staging `51f3052` (keel-cloud b47ea559, 334 + 335, contract 125; keel-web 5474675e, 336)

### Job 1 -- run 5 (22:34-22:41 ET, 378 s; founder `told-182-033428`, project `a1673996-e228-4077-acab-8e27cdce8295`)

Reinforce, New limitation, New cost, General answer, Follow-up PASS; New way FAIL on one check, the Frequency question,
and the link's Frequency check FAIL on the same: served *How often do you have a shipment leave the dock without going
through the dimensioning station?* -- the writer named a limitation (328 F5 allows it), not the billing the founder's
acceptance names. Not loosened. The story ask's first sentence read *Think of your last a shift when freight crosses
the dock faster than anyone can measure it.* (a grammar defect; the four-part check passes). Lags: counted 4.8-9.3 s.
Report `report-staging-51f3052.md`.

### Job 2 -- the Insights topics (FR-8), on run 5's project (22:41-22:42 ET)

Two cards with topics after the six (Frequency: Teresa's why; Importance: Angela's), every topic holding every rule;
the join stranger JOINED (*Shippers put the wrong size on paperwork*, the same sentence, 1 -> 2, no topic added); the
new stranger made *Empty trailers not spotted at the doors* (count 1) and the first topic kept its name and sentence.
No Prevalence card: nobody said No. `insights-staging-51f3052.md`.

### Job 3 -- the mirrors owed to tonight's changes

- The fake THEMES grouper at screen contract 27 (`interviewer_fake.themes`): every pile a topic (no cap), `what`
  *Their answers name the {word}.*, `placed: []`, ON_THEIR_OWN only for answers with no first noun (empty `what`);
  `THEMES_MAX` gone; `themes_with_junk` and `vectors_script.themes_entries` carry `what`. `report_marks`: no cap on the
  topics, a quote may sit in two. `test_report_marks`: held to the export where the checkout is at 334 (the local
  keel-cloud-docs master `7ee02347` is before it: skipped by name); the two runtime-resolution tests skip by name where
  keel-runtime's ScriptedExecutor still answers `{label, answerIds}` (its mirror of 334 is owed in keel-runtime).
- keel-web 336's Insights ids read by `vectors_screens.Answers.insights` beside the old (`insights-card`, the topics
  `insights-topic[data-source]` with name / count / what / quotes, `insights-count`, `-more-needed`, `-raw`,
  `-no-reason`, `-nothing`); the removed classes and ids read empty there. NOT re-cut: the marks that read the old
  structure (`report_marks`' Insights D-rules over `themes` / `count_line` / `capped`, `corpus_scenario`'s insights
  screens, `three_views_strangers.founder_page_on_screen`) -- a spec of its own on the founder's word; they fail truly
  on a 336 page until then.
- The cap of three (keel-cloud 327, keel-web 327) and one story enough (323): `three_surfaces.MAX_FOLLOW_UPS`,
  `CARD_MAX_FOLLOW_UPS`, `interviewer_fake`, `interviewer_screens`, `interviewer_marks` 2 -> 3; `ways_faults` from one
  story; `solution_surfaces.SOLUTION_ROSTER`'s three-No person owed all three; the pinned tests re-cut (075, 161, 164,
  166, 176, the IM23 seeds now four asked); 176's cloud-constant test skips by name on a checkout before 327.
- `make unit` (22:46-23:02 ET): the base `7072374` (archived, the same siblings) **143 failed, 6485 passed, 192
  skipped**; the branch **142 failed, 6480 passed, 198 skipped** -- 0 new; one base failure gone
  (`test_the_themes_fake_is_held_to_keel_clouds_cases`, now a named skip on the pre-334 checkout); six named skips added
  (the export before 334, keel-runtime's resolver before its 334 mirror, the cloud constant before 327).
