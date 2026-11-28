# Tasks -- spec 174

Base: `origin/master` `cd49948` (spec 174 committed, amended to keel-web 283 as built). Built 2026-11-28 by a builder
(Claude Opus 5.5) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-174`, branch
`174-the-strangers-conversation-walked`. Nothing paid: no model, no key, no vendor, no stack, no `make eval`, no remote
journey. keel-web read from master `f04f8316` (283 merged; read-only), keel-cloud from keel-cloud-docs master
`37e62aef` (287 + 288 merged, contract 99; read-only).

- [ ] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked), the base's `make unit`, this file.
- [ ] T1 FR-1 the fake interviewer: 287's one opening, the mark, the story prompt's second sentence, the three fixed
  follow-ups and the two frames, `ANYTHING_ELSE` kept for the pre-283 players; `solution_surfaces` follows.
- [ ] T2 FR-2 / FR-6 the walks: the stop (`ai-stop`, after `ai-record[data-sound]`) on every free answer, the story's
  follow-ups answered one by one, the transcribe replies kept, the film's corner and no *Begin*; a pre-283 player as
  before.
- [ ] T3 FR-3 / FR-4 the checks: the opening, the prompt, the follow-ups against the board and the story, the corner, the
  mark, the told card's follow-ups (skip); the dry run serves none.
- [ ] T4 FR-5 the tests on fixtures and fake pages, `make unit` after; this file's sections; DRIFT.
