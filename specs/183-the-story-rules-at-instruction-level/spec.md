# Spec 183 -- The story rules at instruction level (keel-cloud 349, contract 133)

The founder, 2026-12-07 ~22:00 ET, on the adaptive story conversation keel-cloud 349 built: *"can you write some test
cases for this? You don't have to test through UI, but through the instruction set to see that this is happening."* --
and *"you can take Transload example for your test cases."* (Transload is his own project; it is the allowed example
here.)

keel-cloud 349 (*How you do it today*, cloud master `a2b5eac7`, contract 133) changed four things this spec tests
through the two instructions that carry them, on the real model each is routed to, with no stack and no UI:

- the story question is one sentence, *Tell me how you do it today, what gets in your way, and what it costs you.*
  (`SpokenCap.STORY_PROMPT`);
- the follow-ups are planned by `StoryFollowUps.plan` with no total cap: the way alone where it is not told; on the
  founder's way only the board's TWO TOP-RANKED topics not hit, then ONE cost question; on another way the reading's
  `way_question` then its `way_cost_question`; the longest sequence is four (`LONGEST`); the fixed lines are *How do
  you do it today?*, *What gets in your way?*, *What does it cost you?*;
- a guess is one thing only -- a story that does not say how they do it: `INTERPRET` (`interpret.md`, rewritten) reads
  `ANCHORED` where any words say how they do the job, as their usual way or as one time; code also counts `GUESSED`
  where the boxes read `way` null (`VectorEvidence.anchoring`);
- `experience-read.md` reads a general account as it reads one day's, and writes `way_cost_question`.

## Rules

- **FR-1 The board.** `fixtures/story-rules/transload.json`: the founder's Transload board in his words --
  `person` (actor, actor_plural *dock supervisors at LTL carriers, cross-dock terminals in the U.S.*, job *get every
  shipment built at its true size without slowing the dock down*, occasion *a busy night on the dock, every shift*,
  circumstance *freight crosses the dock faster than anyone can measure it*; `domain` and `titles`, which the founder
  did not give, are the harness's, from those words), `steps` (sample through the dimensioning station, the big camera
  frame by one door; carry the pallet over with a forklift; measure it and send it back to its door; build everything
  by the size on the paperwork), `act`, three topics with their `rank` (k0 rank 1 *Most freight never gets measured*,
  k1 rank 2 *Paperwork size nobody can trust*, k2 rank 3 *Station trips clog the dock*, each with the founder's
  definition and excerpt) and the cost *Oversized shipments get out billed short*.
- **FR-2 The sixteen cases.** `fixtures/story-rules/cases.json`: each case is a story said the way a dock supervisor
  would say it (plain, a little rough, no jargon a supervisor would not use -- the founder's realism rule), the answer
  to *How do you do it today?* where the case has a second round, and what is expected: `way_match`, `hit` (the topics
  hit, where scored), `own` (a limitation of their own named, where scored), `pain` / `pain_match` (where scored), the
  planned follow-ups in order per round (`way`, `limit:<k>`, `cost` -- the board's cost by `cost_questions` k 0 --,
  `wayq` the way question, `waycostq` the other way's cost question; a `?` suffix where the item may or may not come;
  `null` where the plan is not scored, the rules still held), the `INTERPRET` word and the guess. The cases (the
  founder's T1-T14 of 2026-12-07 with his amendments of the same evening: the top two topics, T4b and T15):

  | case | the story | expected |
  |---|---|---|
  | T1 | your way + all three limitations + the cost | same; hit 0, 1, 2; pain same; no follow-up |
  | T2 | your way + the cost, no limitation | same; two limitation questions (k0, k1); no cost question |
  | T3 | your way only | same; k0, k1, then the cost question |
  | T4 | your way + topic 1 + the cost | same; hit 0; exactly one limitation question, k1 |
  | T4b | your way + topics 1 and 2 + the cost, topic 3 not said | same; hit 0, 1; no follow-up (rank 3 never asked) |
  | T5 | your way + a limitation not on the board (black shrink-wrap) + the cost | same; own named, no topic hit; k0, k1 |
  | T6 | your way + topics 1 and 2 + another pain (trailers cube out, reloads) | same; pain differs; the cost question |
  | T7 | another way (tape and weigh at the door) + its own limitation + its own cost | differs; no follow-up |
  | T8 | another way, nothing else | differs; *When you ..., what gets in your way?* then *When you ..., what does it cost you?* |
  | T9 | another way + its own limitation, no cost | differs; only *When you ..., what does it cost you?* |
  | T10 | another way (the variance report next morning) + the founder's cost in other words | differs; pain same; no cost question; no board limitation (the way question may come) |
  | T11 | no way (*it's a problem every night, stuff goes out wrong*) | the way alone; answered with your way: k0, k1 (the cost question may come) |
  | T12 | no way, asked, still none (*I don't really deal with that part*) | the way alone; then nothing; GUESSED |
  | T13 | a general account with no day (*normally we ...*) | same; k0, k1, cost; ANCHORED |
  | T14 | your way in other words (*spot-check a few on the big camera frame, trust the BOL*) | same; the cost question (k0, k1 may come) |
  | T15 | no way and nothing else | the way alone; answered with your way and nothing else: k0, k1, cost (four in all) |

  Every case expects `INTERPRET` `ANCHORED` and the guess `ANCHORED` except T12 (`GUESSED` both). A case is never
  edited to pass.
- **FR-3 The run.** `evals/story_rules.py`, `make story-rules` (`K=` a case needle, `N=` runs per case, default 3,
  `DRY=1` builds and prints every request and calls nothing, `CLOUD=` the keel-cloud checkout, else `$KEEL_CLOUD_DIR`,
  else stack.toml's; it must carry contract 133 or later). Per case per run: round one -- the story read by the REAL
  `EXPERIENCE_READ` request as the cloud builds it on the story's answer (`ExperienceReading.storyContext`: the prompt,
  the words, the person, the board view, no follow-ups, no answers; `StoryReadings.Kind.EXPERIENCE_READ`'s contract,
  `ExecutorPrompt.SYSTEM_PROMPT` and `render`, `EnvelopeSchema.of`, the charge's `maxTokens`) on the rung the cloud
  reads it on (`Rung.STANDARD_MEDIUM`: `claude-sonnet-5-5` at effort `medium`, adaptive thinking, the
  `StructuredOutput` tool offered, `tool_choice` unset); then the plan. Where the plan is the way alone and the case
  scripts an answer, round two -- the story so far with the answer on a new line (`InterviewService.secondRound`),
  `follow_ups` `[{kind: way, k: null, question, answer}]`, the plan with that follow-up asked. Then `INTERPRET` on
  the words told (the story and the way's answer, one per line) by the REAL request (`interpret.md`,
  `ScreenResponseContracts.contract(INTERPRET)`, context `{invitation_id, story {prompt, text, chip: null}}`, the
  charge's `maxTokens`) on its routing (`InferenceScreen.INTERPRET` is `JobClass.READING`: `light`,
  `claude-haiku-5-5` at `medium`, model-routing v17). The guess: `GUESSED` where `INTERPRET` says so or the last read's
  `way` is null. Every request is built by the cloud's own classes through a seam
  (`evals/tools/story_rules/StoryRulesSeam.java`, compiled at run time against the sibling's `build/classes/java/main`
  into the run's folder, never into the cloud) -- spec 181's pattern.
- **FR-4 The plan mirror.** `harness/story_plan_349.py`: `StoryFollowUps.plan(result, board, founderFirst, story,
  asked)` and `refusal` as keel-cloud 349 leaves them, rule for rule (the way alone / nothing after it was asked; on
  another way the way question where `own_limits` is empty and no k-less limitation was asked, then the way's cost
  question where `pain` is null and no cost was asked, each to its fixed line when refused; on the founder's way
  `topLimits` -- the founder's topics by `rank`, a topic with none by its place, at most two, on a board of rows the
  first two rows -- each not hit and not asked, a refused one the fixed line once and no further; then ONE cost question
  where `pain` is null or `pain_match` differs and no cost was asked, `cost_questions` k 0, refused or no board cost
  the fixed line). The guard reuses spec 180's port of `StrangerGrammar.fault` (Y1-Y7; `StrangerGrammar.java` is
  unchanged since `93be24e7`) and `quotes`, `words`. Spec 180's `harness/story_plan.py` (keel-cloud 298, the cap of
  three) stays as it is for spec 180's back-test, whose expectations were written to 298; nothing here changes it. In a
  live run the seam also plans every read with the cloud's own `StoryFollowUps.plan` (the oracle): a disagreement is a
  mirror defect, named on the sheet, never scored around.
- **FR-5 The checks.** Per run, the case's scored fields against its expectation, and the rules on every read:
  never a board limitation, nor the board's cost, on another way; the way alone where `way` is null on round one;
  nothing on round two where `way` is still null; never a topic below rank 2 asked; at most four follow-ups across both
  rounds; a thing asked never asked again; every question the plan serves composed by the reading passes the guard (a
  refusal -- the fixed line said in its place -- is a fail). A run PASSES iff every scored field and every rule holds.
- **FR-6 The report.** `runs/<stamp>-story-rules/story-rules.md` and `verdict.json`: the head (the cloud sha, the
  two instructions' sha256, contract, the eval sha, the rungs, the calls, the tokens and the dollars at list price --
  Sonnet 5.5 $2 / $10, Haiku 5.5 $0.10 / $0.50 a million), one line a case (its pass rate over N runs, the expected
  outcome), and for every failing run the fields that differed (expected vs read), the rules broken, the questions the
  plan composed (with any refusal and its reason) and the INTERPRET word. Exit 0 iff every case passes every run.
- **FR-7 Unit tests.** `tests/test_the_story_rules_183.py` with a recorded / fake reader and a fake seam: no network,
  no JVM, no key. The mirror pinned to the 349 Java's constants, frames, fixed lines and reasons where the sibling is
  present; the plan rule by rule (each of the sixteen cases' expected plan made from a hand-written read); the case
  runner and the report end to end on a fake reader; the refusals without a key. `make unit` with no new failure
  against the base (`e86f5fa`: 142 failed / 6,505 passed / 198 skipped).
- **FR-8 Cost and who runs it.** NOT run by the builder. One run is 16 cases x 3 runs: 48 round-one reads, 9 round-two
  reads (T11, T12, T15) on Sonnet 5.5 and 48 INTERPRET calls on Haiku 5.5 -- 105 calls, about $1.50-2.50 at list. The
  main session runs it once with the key inline (`KEEL_ANTHROPIC_API_KEY` or `ANTHROPIC_API_KEY`, as `make
  story-reads` and `make topics` take it) -- the founder asked for this test, which is the word for the run.

## Out of scope

The founder's return re-read with every follow-up answered (`limits_followed`, `costs_followed`), `EXPERIENCE_CODE`,
the grouping, the Insights blocks; the UI; any change to keel-cloud's instructions (a failing case is reported, and a
fix is a cloud spec).
