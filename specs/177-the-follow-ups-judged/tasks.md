# Tasks -- spec 177

Base: `origin/master` `744e66f` (spec 176 merged) + the spec at `0685769` (rebased from `26d59b9`). Built 2026-11-29
(11:26-12:40 ET) by a builder (Claude Fable 5.1) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-eval-177`,
branch `spec-177`. keel-cloud read from keel-cloud-docs master `4a0caa30` (293 + 294 merged, contract 105), keel-web
from master `4ea4dacb` (the stack served `68c047a1`, the checkout's HEAD by the time the walks ran), through the
worktree's sibling links (`../keel-cloud-docs`, `../keel-web`). **Paid once**: the judge's one call at 12:23 ET
(`claude-sonnet-5-5`, medium, the staging key inline from the keychain, never echoed or written): **$0.0351** (3,869 in /
2,734 out, 14.2 s). Everything else unpaid: six dry walks on the local stack (the fakes), `make unit` three times.

- [x] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked), the base's `make unit` (`git archive 744e66f`
  into the scratchpad, the siblings linked beside it, the same venv), this file.
- [x] T1 FR-1 the lines: the mirrors moved to registry 10 (`2af7b3a`, `3341d49`).
- [x] T2 FR-2 the cards: section 7 on the nine rungs' cards, the digest (`3c06a15`).
- [x] T3 FR-3 the judge: `harness/follow_ups.py`, `evals/e2e_177_follow_ups.py`, the prompt, the config block, `make
  follow-ups-judge`; six dry walks, the sixth green (`42dac53`); the run of record (this commit).
- [x] T4 FR-4 unit: the spec's tests (31), the moved tests, `make unit` against the base, DRIFT #167-#171, AGENTS.md's
  line, this file.

## How each FR is met

- **FR-1 The lines** -- `harness/interviewer_fake.py`: **`LADDER_293`** (the nine rungs of registry 10 in registry
  order, `against` / `lock_rule`, `text` = `spoken` with their placeholders), `RUNGS_293`, `FALLBACKS`, `FORMS`
  (Importance's `several` / `none`, Adoption friction's `shorter`), `ALSO_293` / `ALSO_FALLBACKS` (Frequency's Never),
  `RUNG_HEADINGS_293`, `WOULD_NOT_PAY_FALLBACK`, `SAID_BACK` / `PLACEHOLDERS` / `SPOKEN_PLACEHOLDERS`
  (`FollowUpBlock`'s), `FILL_DEFAULTS` the composer's (293's `{name}`, `{task_ing}`, `{own_short}`, `{the_setup}`,
  `{job}` *do this*, `{their_answer}` *that*), `SENSE_REASONS`, `SPOKEN_BUDGET_S` 8, the log lines; **`compose`** /
  `wording_of` / `shorter_of` / `sense` / `fallback_filled` / `the_setup` / `placeholders_in` / `sentences` /
  `rung_293` / `walks_293` -- `FollowUpComposer.compose` as the cloud wrote it (the wording by the answer, the fill, the
  sense check in its order, the shorter form and the check again, the fallback; the grammar rule read off the cloud's
  log, never mirrored). The named wordings of 200 / 208 retired to `NAMED_RETIRED_293` / `ALSO_NAMED_RETIRED_293`;
  **the pre-293 `LADDER` / `ALSO` / `NAMED` / `RUNG_HEADINGS` stay whole** as the back-test walk's expectation table
  (judgement call 1). `instructions/spoken.py` `follow_up_lines()` (the one table, read off the fake's copy);
  `instructions/corpus.py` `FOLLOW_UP_RUNGS` the nine + `FOLLOW_UP_RUNGS_RETIRED`; `instructions/registry.py`
  `REGISTRY_293` / `is_293`; `harness/three_surfaces.py` 293's problem lines (`PREVALENCE_LINE`, `DIFFERENCE_LINE` /
  `_FALLBACK`, `NEVER_LINE` / `_FALLBACK`, `IMPORTANCE_LINE` / `_SEVERAL` / `_NONE` / `_FALLBACK`), `why_said` by
  phrase (`NEVER_PHRASES`); `harness/solution_surfaces.py` `WHYS` 293's, `WHY_FALLBACKS`, `ADOPTION_SHORTER`,
  `WHYS_BEFORE_293`, `why_matches`; `evals/three_views_strangers.py` `_why_of` and the solution roster's words check
  through `why_matches`. What the wire says is read by the judge's leg (FR-3): `FollowUpQuestion.text` = `spoken`,
  the fallback where the sense check fell (`is_fallback`), `clip` a `/v2/clips/{id}` of the fake voice, the detail's
  `followUps[].question` the line heard, the log lines `follow-up spoken:` / `follow-up fallback:`.
- **FR-2 The cards** -- `quality/readers/dimensions.md` carries section 7 (*The follow-up (keel-cloud 293)*) on the
  nine rungs' cards, byte for byte the cloud's `dimension-cards.md`'s (sha256 a679faf0); `quality/cards.py`
  `CARDS_SHA256` 479c10ae...; the two without a follow-up carry none. The cloud's copy is **not** equal to the eval's:
  it is the pre-162 / pre-175 vendoring (twelve cards, Commitment, 245's Compatibility) with section 7 on it, so it
  differs in `CARDS_MOVED` alone and owes the re-vendor (judgement call 5, DRIFT #170 a).
- **FR-3 The judge** -- `make follow-ups-judge` (`evals/e2e_177_follow_ups.py`, `harness/follow_ups.py`,
  `quality/readers/follow-ups-judge.md`, `quality/readers.toml` `[follow_ups_judge]`): on the local stack, over
  **payroll** (keel-cloud's fake readings) and **03-lullaby** (the corpus entry told on the wire in its own words, the
  fakes echoing them), a PROBLEM project (`StoryWire`), a SOLUTION project on it (`IdeaWire`), a COMMERCIAL project
  on that (the persona step on the page, the money calibration on the wire), each locked on Keel's door by a stand-in
  with the refusal kept; nine people on the wire -- the problem's four (No + None of these; About half the time + one
  other row; Now and then + two; Never after a Yes + the own row), the solution's two (No on Compatibility and
  Relative advantage; No on Adoption friction), the decision-maker's three (a band below + someone else had to agree +
  a long time; the price + decided alone + a long time; I wouldn't pay) -- every rung of registry 10 heard under the
  cap of two; every `FollowUpQuestion` served kept with the question asked, the answer just given, the served fallback,
  the stored `question`, the clip fetched; code's reads beside (`code_reads` / `code_faults`); then ONE call (Sonnet
  5.5 at medium, the film reader's door) marking each line on the four rules; the sheet
  `runs/<stamp>-follow-ups-judge/follow-ups-judge.md` and its copy **`specs/177-the-follow-ups-judged/judge-sheet.md`**;
  a judged fail or a code fault turns the target red naming the defect. `DRY=1` walks and writes the sheet unjudged.
- **FR-4 Unit** -- `tests/test_the_follow_ups_judged_177.py` (31 tests: the ladder of record held to the registry
  export, the fallbacks / forms / second stem / headings, every placeholder known, the composer's defaults / said-back
  slots / cap / budget / log lines held to the Java, keel-cloud 293's own table of every line as filled (17 rows), the
  Lullaby Compatibility fallback, the sense check's reasons in order, the three mirrors beside the fake, the pre-293
  ladder kept, section 7 byte for byte, the people's owed rungs, the answers on the wire by label and place, code's
  reads and faults, the prompt / the judge's answer read back / the sheet written and read back on a canned run, the
  leg / the runner / the make target / contract 104 / the canon's examples through `sense`); the moved tests
  (`test_follow_up_ladder`: the two ladder tests on registry 10 -- they had skipped since 269 on a predicate that read
  Current solution -- and the composer's 293 constants; `test_dimension_cards_131`'s card-ending pin;
  `test_corpus_r19`'s rung with no why). `make unit` below.

## The judge's sheet (the run of record, 12:19-12:23 ET; `judge-sheet.md`)

28 follow-ups heard (14 an entry), **18 pass, 10 fail**, 0 code faults; every line `text` = `spoken`, one question mark
at the end, within 20 words, a clip fetched as audio, the stored `question` the line heard; the respondent instruction
files' sha256 unchanged. Line by line (both entries read the same way; the words differ by the job and the brand):

| rung · the answer | the line heard | verdict | the judge's reason |
|---|---|---|---|
| Prevalence · No | *How do you {job}, and why doesn't this issue happen to you?* | **FAIL** one question | two things joined by *and* |
| Importance · None of these | *You said none of these. What would you most like made easier instead?* | pass | says it back, one natural question |
| Frequency · About half the time | *You said about half the time. What's different on the times it doesn't happen?* | pass | |
| Importance · one other row | *Why does {pick} matter more to you than {own}?* | pass | |
| Frequency · Now and then | *You said now and then. What's different ...?* | pass | |
| Importance · two other rows | *Why does {first pick} matter more to you than {own}?* (the one-pick form: the two-pick line ran past 20 words) | **FAIL** says it back, makes sense | names only one as if it were the single pick |
| Frequency · Never (after a Yes) | *You said never. But it happened to you that time. What was different?* | **FAIL** makes sense | *asserts an incident the person never mentioned* -- the judge was not told the gate's Yes (below) |
| Compatibility · No | *You said no. What would get in the way of {task_ing} with {name}?* | pass | |
| Relative advantage · No | *You said no. What would {name} have to do better than the way you do it today?* | pass | |
| Adoption friction · No | *You said no. What makes starting with Runcheck a trouble?* / *... makes letting the app use the microphone at night a trouble to start?* | pass | |
| Price · a band below | *You said under $10 a month. What would make {name} worth more to you than that?* | pass | |
| Buyer and payer · someone else | *You said someone else would have to agree. Who, and what did they need to see?* | **FAIL** one question | *who*, and *what they need to see* |
| Purchase friction · a long time | *What would take the time when buying {name}?* (the FALLBACK: `pasted_whole`) | **FAIL** says it back (+ makes sense on Lullaby: the POS provider in the item's question) | says nothing back |
| Price · I wouldn't pay | *You said you wouldn't pay for {name}. What would change your mind?* | pass | |

**The defects of keel-cloud 293, as the judge names them** (never scored around; the lines are decided -- no rewording
proposed here): (1) Prevalence's and (2) Buyer and payer's wordings ask two things (the founder's own lines; the sense
check's *one question mark* rule passes them); (3) the two-pick line past the cap falls to the one-pick form and drops
the second pick (293 FR-4b by design; the judge reads it as not saying the answer back); (4) Purchase friction's
`{their_answer}` on a three-answer list (*Yes, and it would take a long time*, 8 words) is `pasted_whole` and the
fallback says nothing back; (5) Frequency's Never line was judged without the gate's Yes before it -- the judge's
prompt of the run of record gave each line the item asked and the answer alone; the harness now hands the judge the
conversation so far (*earlier in this conversation*: the gate's answer, the story, the earlier items), unpaid, for the
next run of record (judgement call 9) -- whether that line makes sense with the Yes before it is the founder's to read.

## Judgement calls

1. **The pre-293 ladder stays whole beside the ladder of record.** Rewriting `LADDER` in place turned 455 tests red
   (11:43-11:51 ET: `vectors_script`'s expected follow-up lines, the interviewer marks, 075 / 129 / 132 / 118 / r19
   -- the back-test walk's whole expectation machinery reads the old rows and the named wordings). The mirror of
   record is `LADDER_293` with its fallbacks, forms and `compose`, held to the registry and the Java; the old table is
   kept for the records from before and the paid walks, whose move to the new lines is the next quality cycle's (DRIFT
   #167). FR-1 names `instructions/spoken.py` as the mirror: the lines live in the fake (where every follow-up copy has
   lived since spec 051) and `spoken.follow_up_lines()` is the one table read off it.
2. **The sense check's grammar rule is not mirrored** (`StrangerGrammar` has no eval copy); the reason is read off the
   cloud's `follow-up fallback:` line, and the founder's four rules do not ask it.
3. **The judge reads the caption.** The fake voice keeps no words, so *the clip's words where the fake voice keeps
   them* is `FollowUpQuestion.text` by contract 104 (`spoken` the same words); the clip is fetched as audio and its
   presence checked by code.
4. **Nine people, not one per rung**: the cap of two makes a person hear at most two whys, so every rung of registry 10
   is reached by four problem people, two solution people and three money people; the Lullaby entry walks the same
   nine. The decision-maker's three items are answered by their served labels and places (the wire's `ItemOption`
   carries no code).
5. **The cards**: the cloud's copy is stale (pre-162 / pre-175) with section 7 on it; the eval's file takes section 7
   byte for byte and keeps 162's and 175's cards; `CARDS_MOVED` unchanged; the cloud owes the re-vendor (DRIFT #170 a).
6. **The money calibration is answered on the wire** (`vectors_script.calibration_answers` of the chain's base entry,
   01-countly): the 157 chain's screen walk (`leg_calibrate`) timed out on a payroll-based money study's fourth
   question; the persona step stays on the page. So every money study's items name countly's steps (*the POS
   provider*) and price (*about $30 a month*) -- the lines judged are the project's own.
7. **The Lullaby entry on the fakes**: told in `film_frames.entry_beats`' words on keel-cloud 288's six beats (268's
   seventh is the sixth; the first telling was refused *there is no beat 7*), the other tasks said as the echo splits
   them (commas and *and*; the semicolon list echoed as one row and the lock answered ONE_MORE_NEEDED), the idea's
   setup said as one row opening on *to* (the echo keeps beat 2 whole as the one setup row; the composed sentence came
   back as *What makes beforing you can start ... a trouble to start?* -- the item's own question was garbled too, so
   the telling, not the line, was moved). The gate's window is the chain's 7 nights.
8. **The lock keeps its refusal** (`lock_with_stand_in`: `three_views.lock_once`'s way with the 422's body in the
   check's detail) -- how the ONE_MORE_NEEDED above was read.
9. **The judge's prompt, after the run of record**: the Never line's fail showed the judge had not been told the gate's
   Yes; the prompt now carries *earlier in this conversation* (the gate's or the check's answer, the story told, the
   earlier items' answers), the template says a follow-up may refer back to it. Not re-run: the founder's word is one
   paid call, and the sheet of 12:19 ET stands as the run of record with that reading named on it (DRIFT #171).
10. **`CONTRACT_177` = 104**; the stack serves 105 (294's demo routes ride along); 161's and 175's `== CONTRACT` pins
    stay red as before, owed to their mirrors.
11. **The target goes red on a judged fail** (the founder's rule: a fail is a defect, never scored around) -- so `make
    follow-ups-judge` exited 2 on the run of record, with the ten defects named; that is the check working.
12. **Commit attribution**: the brief's (Claude Fable 5.1), which is this session's model.

## make unit

The main checkout's `.venv` (symlinked); the siblings the main checkouts (keel-cloud-docs `4a0caa30`, keel-web at its
HEAD).

- **Base** (`744e66f`'s tree, 11:28-11:35 ET): **129 failed, 6264 passed, 194 skipped** (the same numbers as spec 176's
  final).
- **Final** (this tree, 12:26-12:33 ET, keel-cloud-docs `4a0caa30`): **125 failed, 6303 passed, 192 skipped**.

Against the base, by name (`comm` over the FAILED / ERROR lines):

- **New reds of this spec's: none.** (A first in-place rewrite of the fake's `LADDER` had turned 455 red at 11:43-11:51
  ET -- 584 / 5809 / 194 -- and was undone before any commit: judgement call 1.)
- **Base reds turned green: four**, by name -- `test_follow_up_ladder::test_the_composers_defaults_and_its_one_more_thing`
  (the composer's DEFAULTS and 293's `WOULD_NOT_PAY_FALLBACK`, the retired `WORTH_MORE` pin moved),
  `test_the_solution_walked_162::test_the_whys_are_the_registrys` and
  `test_dimension_cards_131::test_the_solutions_three_are_yes_or_no_over_prevalences_bins` (the solution whys and the
  cards' section 7 on 293's words), `test_the_solution_walked_162::test_the_cards_digest_is_the_one_spec_162_moved`
  (the digest re-pinned).
- **Two skips un-skipped**: `test_follow_up_ladder::test_the_ladder_is_the_registrys_own` and
  `::test_each_texts_placeholders_are_the_registrys_and_fill_knows_them` (skipped since 269 on a predicate reading
  Current solution) now run on registry 10 and pass (194 -> 192 skipped).
- **+39 passed**: the spec's 31, the two un-skipped, the four greens, and the two rows `evals/e2e_177_follow_ups.py` adds
  to the scenario-wide checks (`test_page_object_calls_exist`, `test_scenarios_use_the_stack_addresses`).
- **The 125 reds are the base's** (the same 125 by name), owed elsewhere: keel-web 284-291's selectors and words (154,
  `test_interviewer_screens`, 157, 159, 075, 076, 092, 130, 172, the ladder test's three keel-web pins), keel-cloud
  289-294's contracts 100-105 / charge 26 / registry 10 on the 13x / 14x mirrors, 161's `== CONTRACT` pin, 088, 089,
  110, 121, 087, `test_instruction_spoken` (#161 b), `test_report_marks`' headings (the pre-293 `RUNG_HEADINGS`, kept:
  judgement call 1).

## What cloud 293 / 294 did that the spec did not foresee

- The cloud's `dimension-cards.md` is the pre-162 / pre-175 vendoring with section 7 on it (judgement call 5).
- `FollowUpComposer.DEFAULTS` moved (`{job}` *do this*, `{their_answer}` *that*, the four new placeholders) --
  `test_follow_up_ladder`'s composer pin, red at the base, is green on the new defaults.
- The pick-aware lines fall to their fallback or their shorter form on ordinary rows (a two-pick line past 20 words; a
  three-answer Purchase friction label pasted whole) -- the judge's fails (3) and (4) above.
- The orb moment of the money start (`money-replay`) is not drawn at `/p/{id}` on keel-web `68c047a1`; the persona step
  is opened by its address (a note on the sheet, not a check).
- keel-cloud 294 (contract 105) on the stack; the walk written to 104.

## Commits

| Commit | Task | What |
|---|---|---|
| `ab75ac6` | T0 | the worktree, the venv, the base's make unit, this file |
| `2af7b3a` | T1 | FR-1 the lines mirrored to registry 10 |
| `3c06a15` | T2 | FR-2 section 7 on the nine cards, the digest |
| `42dac53` | T3 | FR-3 the judge's machinery, the spec's tests, the moved pins, DRIFT #167-#170, AGENTS.md |
| `3341d49` | T1 | `spoken.follow_up_lines` on the ladder of record |
| (this commit) | T3 / T4 | the run of record's sheet, the prompt's conversation context, DRIFT #171, `make unit`, this file |

## Open

- The ten defects of keel-cloud 293 named on the sheet: the founder's to decide (the lines are his; two ask two things
  by their wording; the cap and the said-back cut drop words he wanted heard).
- The next run of record with the conversation in the prompt (one paid call, on his word).
- The back-test walk's expectation table (`vectors_script`, the pre-293 ladder) moved to 293's lines: the next quality
  cycle's.
- The cloud's re-vendor of the cards (162's and 175's cards, the intro's count).
