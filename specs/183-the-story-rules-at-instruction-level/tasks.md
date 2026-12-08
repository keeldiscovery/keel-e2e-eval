# Tasks -- spec 183 (the story rules at instruction level, keel-cloud 349)

Base: eval master `e86f5fa`. Worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-183-build`, branch
`183-build`. keel-cloud read (never built, never edited) at `/Users/athulrajeev/Documents/projects/wt/keel-cloud-349-build`
`a2b5eac7` (contract 133).

- [ ] T1 FR-1 / FR-2 the board and the sixteen cases (`fixtures/story-rules/`).
- [ ] T2 FR-4 the plan mirror (`harness/story_plan_349.py`).
- [ ] T3 FR-3 the seam (`evals/tools/story_rules/StoryRulesSeam.java`) and the runner (`evals/story_rules.py`,
  `make story-rules`).
- [ ] T4 FR-5 / FR-6 the checks and the report.
- [ ] T5 FR-7 the unit tests; `make unit` against the base.
- [ ] T6 a DRY run against the 349 checkout (every request built, nothing called); the run command, calls and cost.
