# Tasks -- spec 181 (the topics back-test, and the mirror of keel-cloud 307 and 308, contracts 113, 114)

Base: `origin/master` `76455c2` + the spec commit `32ed27b`. Built 2026-12-02 (19:30 ET onward) in the worktree
`/Users/athulrajeev/Documents/projects/wt/keel-eval-181`, branch `spec-181`. keel-cloud read from the sibling worktree
`/Users/athulrajeev/Documents/projects/wt/keel-cloud-308` at `b5303e29` (cloud master `14d61fef` + 307 + 308, contract
114) -- read-only there. Pushed after every commit; not merged.

- [ ] T0 Set up: the worktree (`.git` a file), the main checkout's `.venv` symlinked; the base's `make unit` measured on
  the pristine worktree; this file.
- [ ] T1 FR-1 the fixtures: `fixtures/topics/<case>.json` x 10 -- the nine holdout entries (`quality/cycle.toml` `[film]
  holdout`) and `payroll` (the 29 Nov words) -- person, act, steps, founder {short_answer, rows_expected,
  topics_expected}, strangers (about 45 phrasings tagged by topic / `none` / `cost`).
- [ ] T2 FR-2 / FR-3 the runner: `evals/tools/topics_request/TopicsSeam.java` (keel-cloud's own classes: the requests,
  the contexts, the checks, the repair, the coding's settle), `evals/topics.py`, `make topics` (`K=`, `N=`, `LEG=`,
  `DRY=1`, `CLOUD=`), the sheet `runs/<stamp>-topics/topics.md` and the verdict by leg and rule.
- [ ] T3 FR-4 the mirror of contracts 113 / 114: `harness/story_plan.py` (the topics not hit by k, an asked k never
  again, the board's headings), `evals/story_reads.py` + `StoryReadRequest.java` with the board by topic
  (`fixtures/story-reads/topics.json`, one topic per row), the fake stack's readers (`interviewer_fake`, `film_told`:
  `StoryView.topics`, `limits.yours` by topic, `limits.theirs` as topics, `limits.candidates`), `POST story/topics`
  named, contract 114 pinned; `tests/test_the_topics_back_test_181.py`.
- [ ] T4 FR-5 the film judge's F4 on topics (`quality/FILM-RUBRIC.md`, `quality/film_rubric.py`,
  `quality/film_reader.py`): one scene a topic, the excerpt the line, no two scenes one mechanism, no cost as a
  limitation; older films as before.
- [ ] T5 DRY runs of both, `make unit` on the branch.
- [ ] T6 FR-6 the two paid runs, ONCE each: `make topics` (all legs, N=3) and `make story-reads`, on `b5303e29`; the
  sheets copied beside this file.
- [ ] T7 DRIFT entries, the final `make unit`, this file closed.
