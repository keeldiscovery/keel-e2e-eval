# Tasks -- spec 175

Base: `origin/master` `3230899` (spec 174 merged). Built 2026-11-28 (19:34-20:40 ET) by a builder (Claude Opus 5.5) in the
worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-175`, branch `175-mirror-of-cloud-288`. Nothing paid: no
model, no key, no vendor, no stack, no `make eval`, no remote journey, no network but `git push` of this branch.
keel-cloud read from keel-cloud-docs master `15e4773e` (288-291 merged, contract 102; read-only), keel-web from master
`ac09db05` (283-285 merged; read-only), both through the worktree's sibling links (`../keel-cloud-docs`, `../keel-web`).

- [x] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked), the base's `make unit`, this file.
- [x] T1 FR-4 the links' lines: the solution link's and the copilot's 288 words, the money link where the idea's film is
  built; `spoken_opening`, IM3's order.
- [x] T2 FR-3 the six beats: the beats, the questions, beat 2's ask answered on `/turns/2`, the checks.
- [x] T3 FR-1 registry 9, Commitment retired: the invariants' counts, Buyer and payer at 9 words, Commitment's card.
- [x] T4 FR-2 the counts and the scores: the corpus, the brief facts, the compare, the plan card.
- [x] T5 FR-5 the wire: the title alone, the Commitment step not walked, buyer-payer and purchase-steps.
- [x] T6 FR-6 the spec's tests and the touched ones, `make unit`, DRIFT #156-#161, AGENTS.md's line, this file.

## How each FR is met

- **FR-1 (registry 9, Commitment retired)** -- `instructions/registry.py`:
  - `REGISTRY_288` 9, `PER_VECTOR_288` 3 / 3 / 5, `PER_PART_288` (part 3 five), `RETIRED_KEYS_288`.
  - `is_288`: the version at or past 9, or a registry past 269 with Commitment gone. `check_invariants` takes 288's
    counts from it; a registry before 9 (the eval's own slice at 4) is read by 269's or 087's as before.
  - Invariant 2's *none on the gate or Commitment* needed no change: where Commitment is absent only the gate is held.
  - Buyer and payer's rows are 9 words. `vectors_script.ROW_CAP` is now exactly the registry's three caps (203's test
    holds it to them). The retired lists' caps moved to `ROW_CAP_RETIRED`, read only for a corpus row;
    `BUYER_ROW_CAP_BEFORE_288` is 4.
  - Commitment's card is removed from `quality/readers/dimensions.md` (288 judgement call 12: *keel-e2e-eval owes its
    removal*). There are now eleven cards, five of the money. Buyer and payer's card says 9 words.
    `quality.cards.CARDS_SHA256` and `CARDS_SHA256_141` are re-pinned (`c8438957...`). `CARDS_MOVED_175` (Buyer and
    payer, Commitment, the intro) joins 162's moved set in `CARDS_MOVED`.
- **FR-2 (the counts and the scores)**:
  - `instructions/corpus.py`: `through_288_on(registry)`, `RETIRED_288` and `SPEC_288_COMMERCIAL`. The latter is
    keel-cloud's `VectorCorpusFixture` value: 06-repeatline's money verdict becomes TOO_FEW_TO_CALL, decided by
    Existing sacrifice. `expected_269(..., registry=)` drops Commitment's standing and moves that verdict only against
    a registry at 9. The corpus refusals (`_check_keys`) read Commitment's records as not asked there.
  - `instructions/brief_facts.py`: `_expected` takes the registry handed, else the one the entry is bound to. On 9 there
    is no Commitment card (the registry no longer iterates it) and the money verdict is over five.
  - `DECISION_CHANGE`: 05-paidly becomes *Not yet: Existing sacrifice did not hold, ... Price split them too, ...*
    (Commitment was its money stage's one line holding). 06-repeatline's *Change the first step you ask for too* is
    gone. Both follow `DecisionChangeCorpusTest`.
  - `instructions/compare.py` hands the registry to `expected_269`, so the r10 check counts 94 on 9 (101 on 5).
  - `evals/corpus_scenario.expected_status` reads through the entry's registry.
  - `evals/scope_marks.PLAN_LINES`: the money plan has five lines (keel-web 284 FR-14's `SCOPE_PLAN`).
    `PLAN_LINES_BEFORE_288` keeps the six for a plan card that still draws them.
  - `score.py`, `step_cost.py`, `marks.py` and `cloud_corpus.py`: every Commitment rule there is keyed on the dimension
    being served (L15 / L34, the step's cost). On 9 none fires, so nothing moved.
  - `backtest.BAR_LINES` and `brief_facts.BAR_LINES` keep Commitment, as the cloud's own constant does (#161 c). On 9 no
    Commitment card exists, so four bars are counted.
- **FR-3 (the six beats)** -- `harness/story_screens.py`:
  - `BEATS` is 1..6, `LAST_BEAT` and `OTHER_TASKS_BEAT` are 6, `COST_BEAT` 4, `ALL_OF_THEM_BEAT` 5.
  - `STORY_QUESTIONS` holds the six of `StoryTurns.QUESTIONS`. 268's seven are `STORY_QUESTIONS_268`, the late when is
    `WHEN_QUESTION_268`, and `WHEN_BEAT` / `WHEN_BEAT_268` / `OTHER_TASKS_BEAT_268` are kept for a 268 script.
    `WHEN_ASK` is *And when does that come up for them?*.
  - `said_turns` reads 288's six. The beat-2 entry marked `answers_ask: "moment"` is not a beat of its own:
    `moment_answer` gives its words, `moment_reading` the reading that names the moment, and `moment_asked` says
    whether the ask is owed. 268's seven are still read.
  - Both tellers (`StoryWalk.tell`, `StoryWire.tell`) take `moment=` and say it after beat 2's ask on `/turns/2`. Beat 6
    (the other tasks) is closed by `done: true` as beat 7 was. The late when is skipped only on a 268 script.
  - `evals/three_views.story_wire_checks`: *beat 2 asked the moment where the words named none* replaces 268's *beat 6
    asked only where owed*. It checks `ask`, `next` 2, the second answer read as the moment, and no beat past 6. Beat
    7's other-tasks check is now beat 6's (`other_tasks_beat`). A 268 script keeps 268's check.
  - On screen, beat 2's two sends are joined in the *sent whole* check, and Keel's questions are held to the six.
  - `LONG_BEATS` is `BEATS`, and the long-beat check holds every beat the leg told.
  - The box checks already counted rows and never words. No harness check pinned *I kept the four limitations ...* or
    *Which one should the strangers be asked about?*, so nothing else moved.
- **FR-4 (the links' lines)**:
  - `harness/solution_surfaces.py` has 288's `OPENING` / `OPENING_SPLIT` / `TO_THE_FILM` / `PLATE_BEFORE` /
    `PLATE_AFTER` and the first person (`OPENING_FIRST`, `PLATE_BEFORE_FIRST`, `PLATE_AFTER_FIRST`). 272's words are
    `*_BEFORE_288`.
  - `is_288_link` reads the era off the wire (the bridge, or the plate's second line). `link_faults` no longer expects
    *First, one question.* on 288. `first_person_faults` reads *I have been talking to ...*.
  - The money link where the idea's film is built: `interviewer_fake.is_money_film_link`, the `MONEY_*` words (verbatim
    `MoneyLink`'s) and `money_after_the_film`. `solution_surfaces.money_link_faults` checks the opening by who holds
    the link, *First, a quick check ...* where the check comes first, `toTheFilm` null, the plate's two lines,
    `afterTheFilm` the count, no *believes*, the pilot ask and the cap. `three_views_strangers.wire_checks` runs it on
    the money link.
  - `interviewer_fake.spoken_opening` returns `passages.opening` whole on such a link (was None).
  - `interviewer_leg` records `money_film` on each role, and IM3's `_expected_kinds` then says PLATE_BEFORE /
    PLATE_AFTER in place of the idea paragraph (SOLUTION).
  - The strangers' check words, `SCREEN_CHECKS_260`, the plate's *said over its fade* check and the card's plate check
    read the served `plate.after`.
- **FR-5 (the wire)**:
  - `vectors_script`: `role_from_title` / `plain_case` (`PersonaModel.roleFromTitle`), `decider_sent` and
    `decider_role_served`.
  - `vectors_screens.Corridor.persona` types the title alone where the page draws keel-web 284 FR-9's one box (*Who
    decides? Their job title*, `PERSONA_TITLE_284`) and reports `title_alone`. A page with the role box is walked as
    before. `corpus_scenario` holds the persona read back to the role kept or derived.
  - The Commitment step is not walked (`calibrated_keys` / `commitment_retired`), so the calibration carries at most
    five answers (`CALIBRATION_MAX_ANSWERS`).
  - `GET calibration/COMMERCIAL/purchase-steps` is read where the walk reaches Purchase friction
    (`corpus_scenario._read_purchase_steps`, `purchase_steps_faults`). A 404 or a reply out of shape is a finding.
  - Buyer and payer's `PUT .../buyer-payer` has its body and reply check (`buyer_payer_body`,
    `buyer_payer_reply_faults`). The script's PUT of the list stays, as FR-5 says, until a walk goes through keel-web
    284 FR-12's page.
  - `harness/corpus_script.py` (the old stage script) carries no decider, Commitment or buyer: nothing to move.
  - `three_views.CONTRACT` is 99 (`CONTRACT_175`).
- **FR-6 (nothing paid)** -- `tests/test_mirror_of_cloud_288_175.py` (18 tests: the siblings' sources, fixtures, a fake
  founder's call) plus the touched tests: 131, 141, 157, 161, 162, 174, 203, 211, 118, the compare, the study scopes,
  DRIFT #95-#97's and the host journey's. `make unit` is below; DRIFT #156-#161.

## Judgement calls

1. **Commit attribution**: the session's (Claude Opus 5.5) in place of the brief's *Claude Fable 5.1*, as 174's builder
   did.
2. **The registry gate**: Commitment is retired by the registry the code is handed, never unconditionally (FR-1's *a
   registry before 9 is read as before*). This differs from 161's Current solution, whose drop was unconditional. The
   eval's own slice (registry 4) and its fixtures keep every Commitment row, card count and pin.
3. **An entry bound to no registry is walked as 288's** (`commitment_retired`). The walks' entries come from
   `vectors_script.entry_for`, unbound, and are walked against the stack's cloud (contract 99 and past), whose PUT
   refuses a Commitment answer. Three walk-count tests now read `commitment_retired`.
4. **The moment's answer** is the script's own: the beat-2 entry keel-cloud marks `answers_ask: "moment"`. It is told
   on `/turns/2` after the cloud's ask, never as a beat. `said_turns` still returns one entry per beat, so every
   `dict(said_turns(...))[n]` reader is unchanged.
5. **The era of a link is read off the wire** (`is_288_link`, the plate's `after`, the card's plate), not a version.
   A link serving 272's words is held to 272's.
6. **The title alone only where the page draws one box.** The founder's inputs keep the corpus's role word, so the
   recorded beliefs and `who_answers` still compare. The persona read back is held to what the cloud keeps (a role
   sent) or derives (`role_from_title`).
7. **Buyer and payer by voice is not walked.** FR-5 keeps the script's PUT of the list until a walk goes through keel-web
   284 FR-12's page, and the founder's 284 screens are out of scope. Only the body and reply shapes are mirrored and
   tested.
8. **Commitment's card is removed, not marked.** That follows 288 judgement call 12 and 162's precedent for Current
   solution. The spec 132 drift-template test became *the card is retired with its row*, and the 205-settled set lost
   Commitment.
9. **`BAR_LINES` kept as is** (#161 c): a pre-288 card would still read *Did not hold*, and on 9 none is drawn.
10. **05-paidly's sentence keeps the eval's pre-246 figure** (*$58.33*). Only 288's move (*Not yet*, Price's *split
    them too*) is mirrored. The 246 move is not this spec's (#161 d).
11. **The spoken scorer is not mirrored to 269 / 272 / 285** (#161 b). It was tried and reverted: those faults (the yes-or-no
    count lines, Current solution's escape, Frequency's five) are a spec of their own, not 288's.
12. **The base is re-measured**: the full `make unit` on the base tree (`git archive 3230899`, the same venv, the
    siblings by absolute path) right before the final run, because keel-cloud-docs' `build/` outputs were rewritten
    during this build (`build/spoken-corpus.txt`, `build/brief-facts/` at 19:41 ET). The first base run (19:35) and the
    re-measured one differ by that alone.

## make unit

The main checkout's `.venv` (symlinked); the siblings the main checkouts (keel-cloud-docs `15e4773e`, keel-web
`ac09db05`):

- **Base, first** (`3230899` + T0, 19:35-19:43 ET, before keel-cloud-docs' `build/` was rewritten at 19:41):
  **112 failed, 6206 passed, 228 skipped**.
- **Base, re-measured** (the base tree, 20:15-20:22 ET, the same environment as the final): **109 failed, 6212 passed,
  220 skipped, 5 errors** (114 reds).
- **Final** (`205aeba`, the finished tree but this file; 20:31-20:39 ET; keel-web had moved to `d591b442`, spec 286):
  **84 failed, 6279 passed, 191 skipped, 0 errors** (84 reds).

Against the re-measured base, by name (`comm`):

- **New reds of this spec's: none.** One red is new against the base run:
  `test_three_views_157::test_every_selector_the_walk_presses_is_in_keel_web[src/components/story/FilmReview.tsx]`. It
  comes from keel-web 286 (merged to keel-web master `d591b442` between the two runs; `film-fix` is gone). It fails on
  the base tree too, re-run at 20:30 ET.
- **Two checks keep the skip they had at the base**, now by name instead of at the registry's refusal. They are
  `test_corpus_r19`'s spoken guard and `test_money_cards_redrawn_118`'s record of record. Registry 9 now loads, and
  they would read 269 / 272 / 285's spoken shapes the scorer has not mirrored (#161 b,
  `v9_fixtures.skip_a_spoken_record_on_registry_nine`).
- **31 base reds turned green**:
  - the registry-9 reads and Commitment's card (`test_dimension_cards_131` x15, `test_four_questions_161`'s registry
    and six questions, `test_cloud_203_204`'s row caps, `test_controls_089`'s registry of record,
    `test_corpus_r11_shape`, `test_cycle_5_to_the_end_119`'s bands, `test_lock_frontier_110` x7,
    `test_instruction_spoken`'s known item);
  - the counts (`test_instruction_compare`'s r10 engine on 94 checks, `test_instruction_brief_facts`' Purchase
    friction);
  - the beats (`test_three_views_157` x2, `test_conversation_158`'s questions);
  - the links (`test_the_solution_walked_162`'s link words).
- **174's five `test_instruction_spoken` errors** (the registry's invariants) are now four failures and one pass. The
  four fail on the spoken scorer's 269 / 272 shapes (#161 b), not on 288.
- **The other 83 reds are the base's**, owed elsewhere: keel-cloud 289-291 (contract 102, charge 26), keel-web 284-286's
  walker specs (157's BoxesReview / FilmReview selectors and story lines, 172's boxes words), and the 13x / 154
  mirrors.

## What cloud 288-291 / web 284-285 did that the spec did not foresee

- keel-cloud is at 291, contract 102. 289 is the film fixed by one recording. 290 retired the face, set one project
  price and moved `InferenceCharge.VERSION` to 26 (BREAKING). 291 is the copilot's story read. The walk is written to
  99, so the contract and charge pins stay red, owed to their mirrors.
- The fake readings carry the moment's answer as a second beat-2 entry marked `answers_ask: "moment"`.
- `SolutionLink.ONE_QUESTION` and `BriefFacts.BAR_LINES`' Commitment stay in the cloud, unused.
- `MoneyLink.plateBefore` puts the problem's one sentence ahead of *{founder} has built {name} for this.*.
- keel-web 284 FR-9: one persona box, *Who decides? Their job title* (hint *One to five words. Keel writes the rest
  from it.*). 284 FR-14: the plan card's money five. keel-web's sample report, landing and example report still name
  Commitment.
- keel-web 285 drew the six-beat screens (the record control, Change / Next). 157's BoxesReview selectors (`boxes-no`,
  `boxes-fix-said`) and its story lines stay red, owed to the walker spec that follows 285.
- With registry 9 passing the invariants, the spoken-record tests that the registry used to refuse now run and fail on
  269 / 272 / 285's spoken shapes (#161 b).

## Commits

| Commit | Task | What |
|---|---|---|
| `f6fb907` | T0 | this file's tasks, the base |
| `37f871e` | T1 | FR-4 the links' lines |
| `f56d5aa` | T2 | FR-3 the six beats |
| `62dd43d` | T3 | FR-1 registry 9, Commitment's card |
| `df2b395` | T4 | FR-2 the counts, the spec's test file |
| `4ec8c9c` | T5 | FR-5 the wire |
| `5856fe6` | T6 | the touched tests, contract 99 |
| `e275758` | T6 | the walks' job counts on 9 |
| (this commit) | T6 | DRIFT #156-#161, AGENTS.md's line, this file |

## Open

- The walk of record (paid, on the founder's word, against staging after both deploys): nothing was run here.
- Buyer and payer by voice and Purchase friction's cards on the founder's screens (keel-web 284's walker spec).
- The spoken scorer's mirror of 269 / 272 / 285 (#161 b); the contract 100-102 and charge 26 mirrors.
