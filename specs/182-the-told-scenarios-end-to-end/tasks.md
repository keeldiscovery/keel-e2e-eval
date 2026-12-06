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
- [ ] T4 the live run on staging `1a4808c`, the report below.
- [ ] T5 FR-7 `make unit`, this file closed.
