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
