# Plan -- spec 182

- `evals/told_scenarios.py` (pure): the six scripts, the answers built from the served interview, the response body,
  the snapshot of the founder's results, the settle rule, the judgement of each scenario on before / after, the link's
  two checks, the report. Held by `tests/test_told_scenarios_182.py`.
- `evals/e2e_182_told_scenarios.py` (the walk, `make e2e-182`): the founder on Keel's door (`stack.remote.
  register_cell_identity` with a paid-domain email, `harness.browser.Auth.sign_up`), the project on the wire, the
  story (`story_screens.StoryWire` + `film_frames.entry_beats`), the build (`film_frames.wait_built`), the lock
  (`film_strangers.lock_project` + `press_on_the_ready_page`), the links (`three_views_strangers.make_links`), each
  stranger read and answered on the wire (`read_served`, `stranger_call`), the follow-ups walked with a cap of three,
  the results polled until settled, the report written in a `finally`.
- `instructions/registry.py`: `Dimension.plain_name`. `evals/backtest.py`: 326's ids read beside the old.
- `Makefile`: `e2e-182`.
