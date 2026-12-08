# Tasks -- spec 183 (the story rules at instruction level, keel-cloud 349)

Base: eval master `e86f5fa`. Worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-183-build`, branch
`183-build` (`.git` a file; the main checkout's `.venv` symlinked). keel-cloud read -- never built, never edited -- at
`/Users/athulrajeev/Documents/projects/wt/keel-cloud-349-build` `a2b5eac7` (contract 133), its classes as compiled
there (00:55 ET, no source newer). Nothing paid: no model was called (no key read or looked for). Pushed after every
commit; not merged.

- [x] T1 FR-1 / FR-2 the board and the sixteen cases (`fixtures/story-rules/transload.json`, `cases.json`).
- [x] T2 FR-4 the plan mirror (`harness/story_plan_349.py`).
- [x] T3 FR-3 the seam (`evals/tools/story_rules/StoryRulesSeam.java`) and the runner (`evals/story_rules.py`,
  `make story-rules`).
- [x] T4 FR-5 / FR-6 the checks and the report.
- [x] T5 FR-7 the unit tests (`tests/test_the_story_rules_183.py`, 35); `make unit` against the base (below).
- [x] T6 a DRY run against the 349 checkout: 35 requests built (16 + 3 reads, 16 INTERPRET), nothing called.
- [ ] T7 THE PAID RUN -- the main session's, once (FR-8):

  ```
  cd /Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-183-build
  KEEL_ANTHROPIC_API_KEY=$(security find-generic-password -s keel-anthropic-api-key -w) \
    make story-rules CLOUD=/Users/athulrajeev/Documents/projects/wt/keel-cloud-349-build
  ```

  105 calls (48 + 9 EXPERIENCE_READ on Sonnet 5.5 medium, 48 INTERPRET on Haiku 5.5 medium), about $2-3 at list
  (a read's request is about 25,000 characters, ~7,500 tokens in; INTERPRET's ~9,700). The sheet:
  `runs/<stamp>-story-rules/story-rules.md`, `verdict.json` beside it, every call under `calls/`.

## How each FR is met

- **FR-1** -- the founder's board verbatim (person, the four steps, the act, three topics with rank 1-3, definitions,
  excerpts, the cost). `domain` (*LTL carriers, cross-dock terminals*) and `titles` (*dock supervisor*) are the
  harness's, from his words; the cloud always sends both keys (`StoryTopics.person`).
- **FR-2** -- sixteen cases, his T1-T14 with the evening's amendments (top two topics: T2/T3 two limitation questions,
  T4 = topic 1 + cost -> one question about topic 2, T4b, T15). Judgement calls, each marked in the case's `what`:
  T6 tells topics 1 and 2 so the cost question is the only follow-up; T5 tells the cost so the plan is the two topics;
  T10's way question is optional (*by then the freight's long gone* may be read as their own limitation, which spends
  no question); T11's cost question is optional (*stuff goes out wrong* may be read as a cost, and differs); T14 scores
  the way, the own box, the pain and the cost question, not which topics the read hits (*spot-check a few* may be read
  as topic 1). No story or answer carries a digit (a test holds it).
- **FR-3** -- the seam builds the EXPERIENCE_READ request with `ExperienceReading.storyContext` (project null: since
  349 `ScreenContextBuilder.storyPrompt` reads nothing of it) and the INTERPRET request with
  `ScreenResponseContracts.contract(INTERPRET)` and the context `ScreenContextBuilder.build` makes for it; the bodies are
  spec 180's `body_of` (the executor's shape) on the routed model. The second round's text is
  `story + "\n" + answer` (`InterviewService.secondRound`), its `follow_ups` and `asked` the way's one follow-up.
  INTERPRET reads the words told: the story and the way's answer, one per line (the scripted cases answer only the
  way's question; the limitation and cost questions are not answered -- out of scope).
- **FR-4** -- the mirror's constants are refused at run start where they are not the cloud's (`constants` op); the
  oracle (`plan` op, the cloud's own `StoryFollowUps.plan`) is asked on every live read and a disagreement is a rule
  break named on the sheet. `test_the_mirror_is_the_clouds_own_plan_on_every_case` ran green here against the 349
  checkout (`KEEL_CLOUD_DIR=...keel-cloud-349-build`): every case's hand-written read, a refused limitation and the
  other way's fixed lines, with nothing asked, the way asked and topic 0 asked. In `make unit` (stack.toml's
  `../keel-cloud-docs`, before 349) the pins and the oracle skip.
- **What the mirror does not mirror itself**: `StrangerGrammar.fault` is spec 180's port (Y1-Y7), unchanged in the
  cloud since `93be24e7` -- held to the Java only by the oracle on a live run; `SpokenForm.words` likewise; the Java
  logs no refusal per question, the mirror collects them for the sheet; `ExperienceReading.check` and the repair turn
  are not run (the story's answer is read with no repair turn, `readNow`, as here).
- **FR-5 / FR-6** -- as the spec says; a round two owed but not reached (round one did not plan the way alone) is a
  difference, never skipped silently.
- **FR-7** -- `make unit` (`pytest tests -q`, this machine): the base worktree at `e86f5fa` 143 failed / 6,504 passed /
  198 skipped; the branch 143 failed / 6,539 passed / 200 skipped -- the same 143 tests by name (diffed), 0 new. (The
  brief's base count was 142; this machine's base run gives 143, and the branch adds none.) The two new skips are the
  349 pins and the oracle, which skip against stack.toml's pre-349 `../keel-cloud-docs` and pass with
  `KEEL_CLOUD_DIR=/Users/athulrajeev/Documents/projects/wt/keel-cloud-349-build` (35 passed).
