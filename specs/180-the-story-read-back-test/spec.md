# Spec 180 -- The story read back-test, and the mirror of keel-cloud 298 (contract 109)

The founder, 2026-11-30: *"important thing is we need to backtest it ... pick up, say, 2 to 3 use cases ... generate a
founder's methodology and its limitation, pick some YC scenarios, create some synthetic users, and see if our
backtesting is working correctly."* keel-cloud 298 (the follow-ups planned by the way they told: never the founder's
limitations of another way, the way first, a second round after it; contract 109) was written from an instruction-level
back-test of 27 stories x 3 reads (the demo's five dock recordings, four payroll personas, and three YC-shaped boards --
restaurant food cost, clinic prior authorisation, construction lien waivers -- with six synthetic strangers each: same
way all limitations, same way one missing, another way with its own limitation, another way bare, a thin story, and the
thin story's second round). This spec makes that back-test the harness's, repeatable, and mirrors the cloud's change.

## Rules
- **FR-1 The fixtures.** `fixtures/story-reads/<case>.json` (the reading's context exactly as the cloud builds it:
  `story {prompt, text}`, `board {steps, act, limits[{k, limit}], cost, costs[{k, cost}]}`, `follow_ups`, `answers`) and
  `fixtures/story-reads/expected.json` (per case: `way` same | differs | null, `hit` the board's k, `own` whether a
  limitation of theirs is named, `pain` true | false | null (null: not scored), `plan` the kinds expected in order --
  `limit`, `wayq` (the way question), `way`, `cost`, a `?` suffix where the kind may or may not come -- and `round2`),
  copied from `/private/tmp/claude-501/-Users-athulrajeev-Documents-projects-keel-marketing/dcd554c4-c62e-473d-a149-7eccd60ef306/scratchpad/story-read-test-c/cases/*.json`
  (the 27 contexts, not the `.req.json`) and `expected.json` there. Every story sounds like a person in that trade (the
  founder's realism rule); a case is never edited to pass.
- **FR-2 The runner.** `evals/story_reads.py`, `make story-reads` (`K=` a case needle, `N=` runs per case, default 3;
  `DRY=1` builds and prints every request and calls nothing): for each case, the request EXACTLY as the cloud sends the
  EXPERIENCE_READ reading -- `ExecutorPrompt.SYSTEM_PROMPT`, `ExecutorPrompt.render` of the payload (the instruction
  `src/main/resources/keel/inference-instructions/experience-read.md` read from the keel-cloud sibling at the sha the
  run names, the context, the response contract `StoryContracts.contract(EXPERIENCE_READ)`), `EnvelopeSchema.of` as the
  `StructuredOutput` tool's schema, `InferenceCharge.EXPERIENCE_READ.maxTokens()` -- through the seam `instructions/`
  already uses to run keel-cloud's own classes, or, where none renders this kind, a small dump class compiled against
  the sibling's `build/classes/java/main` (the scratchpad's `story-read-test-c/src/.../ExpDump2.java` is the model;
  after 298 the contract carries `way_question` on its own and the widening is dropped). The call: Sonnet 5.5
  (`claude-sonnet-5-5`), effort medium, adaptive thinking, the tool offered and `tool_choice` unset, timeout 120 s --
  the executor's shape; a prose answer (no `tool_use` block) is counted as prose and its JSON parsed from the text.
  Per read: seconds, output tokens, the result, the plan the cloud WOULD make (`harness/story_plan.py`: a Python model
  of `StoryFollowUps.plan` as 298 leaves it, rule for rule, and of `refusal` -- the frames *How do you handle …?*, *And
  …, how much does that cost you?*, *When you …, what gets in your way?*; one sentence; 20 words; no number; the refused
  characters; never six of the story's words in a row), and the refusals.
- **FR-3 The sheet and the verdict.** `runs/<stamp>/story-reads.md`: the rung line (n, p50, p90, max, over 8 s, prose),
  the accuracy line (way, hit, own, pain against expected), the plan line (right against expected), and per case per
  run the row (seconds, the four marks, the read, the plan, any refusal). PASS iff every RULE check holds on every read
  -- never a board limitation question where `way_match` is differs; the way alone where `way` is null on round one;
  nothing on round two where `way` is still null; the way question only where differs and `own_limits` is empty, and
  then well-formed by the guard -- AND prose is 0 AND p90 <= 4 s AND way >= 95 % AND pain >= 95 % AND hit >= 80 % AND
  own >= 80 %. The baseline of 2026-11-30 (the reference, in the sheet's head): 81 reads, p50 2.1 s, p90 3.1 s, max
  4.9 s, prose 0, way 81/81, pain 81/81, hit 72/81, own 72/81, plan 69/81 (the 12 are read judgement: a late return
  read as the person's own limitation, a limitation matched by meaning the expectation did not), rule checks 81/81,
  refused 1 (a limitation question the read did not write -> the fixed line). A FAIL names the case and the rule, never
  scored around.
- **FR-4 The mirror of keel-cloud 298.** `harness/interviewer_fake.py` and the stub strangers: on the `story_follow_up`
  window of the way, the fake stack's reply may carry `storyFollowUps` (the second round, numbered on); the walkers
  (174's conversation walk, 176, 177's follow-ups judge) answer a second round where one is served and count the cap of
  three across both; the judge's four rules apply to the way question (*says the answer back* = their way said back).
  Contract 109 pinned where 108 is (`grep -rn 108`), the fixed lines unchanged (`STORY_WAY`, `STORY_LIMIT`,
  `STORY_COST`). `make unit` green; DRIFT entries for anything the cloud's record (`specs/298-.../tasks.md`, "What
  keel-web must follow", "Eval 180 must mirror") says that the harness could not hold.
- **FR-5 Cost.** One run of `make story-reads` on the built cloud master (~$2, Sonnet 5.5 medium, 81 reads) is the
  acceptance of this spec -- the founder asked for the back-test; the builder runs it ONCE after cloud 298 is on master,
  attaches the sheet, and runs nothing else paid. The judge walks (177) are not re-run here.

## Out of scope
The told-personas matrix over the nine holdout use cases (memory `told-personas-matrix-2026-11-25`): this spec is its
first three; the ask-later fallback (not built).
