# AGENTS.md

keel-e2e-eval: the referee. It stands the whole connect stack up locally and proves the four
applications (keel-cloud, keel-web, keel-runtime, keel-connect-skill) agree — with each other,
and with the journey. It never talks to keel-skill or the retired agent-protocol/relay surfaces
(archived 2026-09-03, `runs/DRIFT.md`'s dated retirement note); no Prism, ever.

**No LLM except in four named places** (amended 2026-09-06, spec 009; amended again
2026-09-10, spec 016; the third **widened**, not multiplied, by spec 019; the fourth argued for by spec 048). Naming them is the
point: everything not named here stays deterministic, and a fourth would have to be argued for and
added to this line rather than quietly written — which is exactly how the third arrived.
- **S-004**, *the stranger who gives orders* (`evals/test_s004_stranger_who_gives_orders.py`,
  spec 008) — opt-in through `make eval-live`, deselected from `make eval`/`make eval-all`.
- **The instruction eval** (`instructions/`, spec 009) — `make instruction-eval`, needing no stack
  at all, a dependency of nothing, and collected by no pytest run. It scores keel-cloud's
  inference-instruction prose against a frozen golden corpus, and its rubric is versioned as
  `instructions.marks.MARKS_VERSION`, separately from `evals/policy.py`'s `POLICY_VERSION`, so the
  two can never be confused.
  **It spends the founder's money and runs only for a named event** (keel-cloud
  `canon/designs/model-routing-design.md` §7.1; `instructions/why.py`): `WHY=instruction:…`,
  `prompt:…` or `contract:…` earns one screen, `WHY=new-model:<host>:<model>` and
  `WHY=marks:<version>` earn the full run, and a code change earns nothing. Never run it on a
  schedule, in CI, or "to be sure".
  **`marks:` is the fifth event** (spec 025 FR-023, 2026-09-30), and it is full-run only. The other
  four name a change to the *subject*; this one names a change to the **ruler**. The standing gate
  reads *green at the current `MARKS_VERSION`*, so a rubric that moved has no run of record at all
  until one is spent, and a screen is one entry and cannot be one. The policy widened by one named
  event, in the open, which is the amendment shape this document asks for — it did not loosen.
  **`MARKS_VERSION` 21** (spec `078-question-quality-readers`, 2026-10-28) is the gate as written, and **there is no
  run of record until `WHY=marks:21` is spent -- the certificate is the founder's word only; never run or propose it**.
  It adds the `read` mark kind beside `no_leak` (calls 121-123): the question-quality readers' means, flagged
  count and `score_pct`, read from the latest committed score file under `quality/scores/` at `RUBRIC_VERSION`,
  reported in every scorecard and *not measured* without one -- never a `judge()` row, never gating; no `[marks]`
  number moved and `rescore.py` still re-scores a v20 bundle. What follows is v20's account, history since 2026-10-28.
  **The question-quality readers** (`quality/`, spec 078) widen this place rather than add a fifth: they are the
  judge's own door (`instructions/judge.py`'s argv, `judge_env`) with `--model claude-opus-5-5 --effort medium`
  (`quality/readers.toml`), a ruler and never a subject, and their scores are this rubric's `read` kind. `make
  read-screens RUN=<bundle>` reads one back-test bundle's served screens as text (the founder-reader handed the
  entry's `.sources.md`, the respondent-reader the person the walk took on each link), one bounded call a screen, every
  prompt and answer recorded under `runs/`, the score file written to `quality/scores/` and committed; it refuses on a
  missing `claude` binary or a failed one-word probe and reads no key. **Paid (the founder's plan), run on his word
  only** -- never in `make eval` / `make unit`, the matrix, a checker or a schedule (`quality/` has no `test_*.py`;
  `make read-table` is free and calls nothing).
  **`MARKS_VERSION` 20** (spec `052-report`, 2026-10-17) was the gate as written, and **there was no run of record
  until `WHY=marks:20` was spent -- never run**. keel-cloud
  104 (keel-cloud-docs `9a033fe`, contract 19's standings side) deleted the BRIEF screen, so `brief_answers` and its
  seven reading marks retire (call 116); `brief_facts` gains the price median and 103's two card lines (call 119);
  `report_overview` is born at zero spend (the Overview keel-cloud's facts draw against the corpus's, call 117); four
  journey marks -- `report_insights`, `report_no_repeat`, `report_pilot`, `report_binding` -- are
  `evals/report_marks.py`'s, never rows of `judge()` (call 120). At zero spend against `9a033fe` (a fresh
  `BriefFactsCorpusTest`): `brief_facts` 101 of 101, `report_overview` 49 of 49. Corpus revision 11 unchanged. **Since
  spec `053-corpus-in-dollars`** (keel-cloud 105, keel-cloud-docs `7e64f20`) v20 reads corpus **revision 12** -- the six
  GB entries in the US and in dollars, the same digits, no number moved; a revision-11 file refused by name -- and the
  zero-spend rows hold there: `compare_correctness` 108 of 108, `spoken_form` 109 of 109, `brief_facts` 101 of 101,
  `report_overview` 49 of 49. What follows is v19's account, history since 2026-10-17 (never run).
  **`MARKS_VERSION` 19** (spec `042-contract-14-r11`, 2026-10-14) was the gate as written, and **there was no run
  of record until `WHY=marks:19` was spent -- never run**. keel-cloud 090 / 091 (merged at keel-cloud-docs `c432c1d`: `CONTRACT_VERSION` 14, the lock one
  RESPONDENT_QUESTIONS job of 35, corpus revision 11) moved four calls under unchanged numbers (110-115): the corpus is
  revision 11 (r10 refused by name; DRIFT #77's five words fixed, 05-paidly's Frequency in months out of 3; keel-cloud 092 /
  093 at `7850360` -- contract 15, charge 8 -- moved no screen schema and no instruction, so v19 stands, spec 043 call 135),
  `spoken_form` holds every stem to 20 with `spoken.KNOWN` empty, an `L` refusal is read as the validator's rule
  (DRIFT #76 closed; call 86's reclassification deleted), and `brief_facts` reads 091's `keelBar` and words. At zero
  spend against `c432c1d`: `compare_correctness` 108 of 108, `spoken_form` 109 of 109, `brief_facts` 94 of 94. What
  follows is v18's account, history since 2026-10-14 (never run).
  **`MARKS_VERSION` 18** (spec `040-marks-v18`, 2026-10-14) was the gate as written, and **there was no run
  of record until `WHY=marks:18` was spent -- never run**. keel-cloud 087 / 088 / 089 (merged at keel-cloud-docs `7b151f9`: registry `VERSION` 4,
  document 20, `CONTRACT_VERSION` 13, routing v11 `asked: light`, charge 7) are the October redesign: all
  thirteen dimensions decide (no weight anywhere), corpus revision 10 (lists, fixed answers, one escape, no
  one-unit window -- DRIFT #74 closed), the model writes the founder lists (`founder-lists.md`), the gate's
  clause and, on an **eighth screen**, the stranger's `asked` faces (`asked.md`), and the brief answers over
  cards. Ten marks: v17's eight with `brief_paragraphs` become `brief_answers`, and two deterministic ones
  measured at zero spend -- `spoken_form` (every composed corpus item held to the spoken-question
  guidelines, read from keel-cloud's own `SpokenGuidelinesCorpusTest` output) and `brief_facts` (keel-cloud's
  `BriefFactsCorpusTest` cards and pilot against this repository's reading). `rescore.py` refuses every
  bundle below 18 (calls 77-90). `DRY=1` against `7b151f9` measures `compare_correctness` 108 of 108,
  `spoken_form` 104 of 104 (five corpus wording items named apart, DRIFT #77) and `brief_facts` 94 of 94.
  What follows is v17's account, history since 2026-10-14 (never run).
  **`MARKS_VERSION` 17** (spec `038-advantage-benefit-first`, 2026-10-12) was the gate as written, and
  **there is no run of record until `WHY=marks:17` is spent; never run or propose it**. keel-cloud 085
  (merged at `b8a4eed`; registry `VERSION` 3, document 18, `CONTRACT_VERSION` stays 10) asks Relative advantage benefit
  first: the founder ticks one to four advantages, the respondent's one item is code's whole (the model's
  `RESPONDENT_QUESTIONS` result carries the key alone, as Price does), the corpus is revision 9 (three drifts moved, no
  status), the BRIEF facts carry `solution.benefit`, and `rescore.py` refuses every bundle below 17 (call 76).
  `DRY=1` against keel-cloud 085 measures `compare_correctness` 108 of 108. What follows is v16's account, history
  since 2026-10-12 (never run).
  **`MARKS_VERSION` 16** (spec `037-reveal-three-lines`, 2026-10-12) was the gate as written, and
  **there is no run of record until `WHY=marks:16` is spent; never run or propose it**. keel-cloud 084
  (merged at `fc12b49`; inference `CONTRACT_VERSION` 10, document 17) writes the reveal as three lines with the
  mechanism: `occasion` on CONTEXT_INTERPRET, `idea_what` / `idea_how` / `idea_belief` on SOLUTION_MECHANISM, no
  `reveal` on RESPONDENT_QUESTIONS (R6 gone). The validator owns the new rules; this repository's part-2 reveal W3
  fault retires; `rescore.py` refuses every bundle below 16 (call 75). `DRY=1` against keel-cloud 084 measures
  `compare_correctness` 108 of 108. What follows is v15's account, history since 2026-10-12 (never run).
  **`MARKS_VERSION` 15** (spec `036-direction-aware-verdicts`, 2026-10-12) was the gate as written, and
  **there is no run of record until `WHY=marks:15` is spent; never run or propose it**. keel-cloud 082
  (direction-aware verdicts; merged at `438807d`; registry `VERSION` 2, contract stays 9) makes a dimension
  with a supporting side one-sided: the corpus is revision 8 (drift `stronger` / `short`, 28 rows moved, people
  and picks not), the BRIEF facts carry `decision.split` / `decision.notTested`, `rescore.py` refuses every
  bundle below 15 (call 74). `DRY=1` against keel-cloud 082 measures `compare_correctness` 108 of 108. What
  follows is v14's account, history since 2026-10-12 (never run).
  **`MARKS_VERSION` 14** (spec `034-brief-infer-recommend`, 2026-10-11) was the gate as written, and
  **there was no run of record until `WHY=marks:14` was spent**. keel-cloud 079
  (the brief infers and recommends; merged at `706015c`; inference `CONTRACT_VERSION` 9, project
  document 16) turned the BRIEF result from one `whatThisSays` paragraph into a structured reading
  over code's `facts` (context `project_name, market, context, facts, beliefs, stories`). The ruler
  follows (calls 71-73): five reading marks (`shape`, `cites`, `numbers`, `quotes`, `bans`) restate
  keel-cloud's `BriefReading.check` and are proved equal to the real `screenContracts validate` by
  `tests/test_instruction_brief_reading.py`; the corpus stays revision 7; `rescore.py` refuses every
  bundle below 14. `DRY=1` against keel-cloud 079 measures `compare_correctness` 108 of 108. What
  follows is v13's account, history since 2026-10-11 (never run).
  **`MARKS_VERSION` 13** (spec `033-buyer-cost-total`, 2026-10-10) was the gate as written, and
  **there was no run of record until `WHY=marks:13` was spent** (v12's was on hold by the founder). keel-cloud 077 (the buyer's cost is one total; branch
  `077-buyer-cost-total` at `dc13341`; inference `CONTRACT_VERSION` 8) removed the kinds of cost:
  the respondent answers Existing sacrifice with one number, an amount or hours, over the founder's
  recall period (`cost_total`). The ruler follows (judgement calls 67-70): Existing sacrifice owes
  the model nothing on either screen, as Price does (the calibration entry is its key and note,
  options are `C2`; the respondent item is its key alone), `W10` and `U1` retired, the registry's
  cost carries no `code_rule`, corpus revision 7 (an r6 file refused by name as v12's; no standing
  or verdict moved), the brief's time-only figure reads the B2C `HOURS` totals, and `rescore.py`
  refuses every bundle below 13. `DRY=1` against keel-cloud 077 measures `compare_correctness` 108
  of 108 and prints every other mark's denominator (calibration 80, respondent 81, `no_leak` 109 an
  N: the buyer's Existing sacrifice is no longer swept). What follows is v12's account, history
  since 2026-10-10 (never run).
  **`MARKS_VERSION` 12** (spec `032-cost-first-price`, 2026-10-10) was the gate as written, and
  **there is no run of record until `WHY=marks:12` is spent -- that run is on hold by the
  founder; never run or propose it**. keel-cloud 074 (cost first; branch `074-cost-first-price`,
  merging 075) moved the subjects' words: the founder estimates what the problem costs (Existing
  sacrifice is a `cost_estimate`, read by `interval_contains_median`), prices it for that same period,
  and Ability to pay is **derived** from the two and never asked (`cost_covers_price`,
  `b2b_link_only`). The ruler follows (judgement calls 59-66): the registry at thirteen in its
  cost-first shape (invariants 3, 5, 6), corpus revision 6 (an r5 file refused by name as v11's),
  Existing sacrifice owing its kinds with units and no text, Price its key, Ability to pay out of the
  calibration job (the denominator is the *answered* set), `W10` holding the part-3 Existing sacrifice
  question to the recall words, the brief's cost and ability figures keel-cloud's own with the B2C
  time-only people reported apart, and `rescore.py` refusing every bundle below 12. `DRY=1` against
  keel-cloud 074 measures `compare_correctness` 108 of 108 and prints every other mark's denominator
  (calibration 80, respondent 81, `no_leak` 116 an N). What follows is v11's account, history since
  2026-10-10 (never run).
  **`MARKS_VERSION` 11** (spec `031-window-frame-and-price`, 2026-10-09) was the gate as written,
  and **there is no run of record until `WHY=marks:11` is spent — that run is on hold by the
  founder; never run or propose it**. keel-cloud 072 (the window frame) and 073 (Price), on the
  stacked branch `073-price`, moved the subjects' words; the ruler follows (judgement calls 50-58):
  the registry at thirteen (4 / 3 / 6, Price back as SHAPES over `month · year · one_off`), corpus
  revision 5 (a founder price per entry, amounts by unit; an r4 file refused as v10's), Prevalence
  and the gate read as an `event` clause held to E1-E3 with C7 / R8 retired, Price code's on both
  sides and never swept, W7 / W9 / U1 structural and W3 / W8 held only to a name the corpus records
  (every r5 entry records both since 073 `ed581f8`), S1 / W1 / W2 / W5 / W6 reported and never marked (`instructions/wording.py`
  mirrors keel-cloud's `WindowFrame` and `Wording`), the brief's two commercial figures keel-cloud's
  own, and `rescore.py` refusing every bundle below 11. `DRY=1` against keel-cloud 073 measures
  `compare_correctness` 104 of 104 and prints every other mark's denominator. What follows is v10's
  account, history since 2026-10-09 (never run).
  **`MARKS_VERSION` 10** (spec `030-marks-v10-deal-breakers`, 2026-10-09) was the gate as written,
  and had no run of record before v11 superseded it. keel-cloud 071 cut the registry
  to twelve dimensions (4 / 3 / 5, nine deal-breakers that can each fail, the `b2b_only` pair) and
  the corpus to revision 4; the ruler follows (judgement calls 46-49): eight invariants, every
  denominator read off the registry and the entry's persona (calibration 10 on B2C, 12 on B2B;
  part 3 of a B2B study is the decision-maker's link only), `no_claim_words` retired with
  `BAR_SET` and `NOT_TESTED_BY_DESIGN` (`brief_paragraphs` is all four), the corpus read from
  keel-cloud's canon and nowhere else (`tests/fixtures/corpus-r3/` deleted), and `rescore.py`
  refusing every v8 and v9 bundle by name. `DRY=1` against keel-cloud 071 measures
  `compare_correctness` 97 of 97 and prints every other mark's denominator. What follows is v9's
  account, history since 2026-10-09.
  **`MARKS_VERSION` 9** (spec `029-marks-v9-vectors`, 2026-10-07) was the gate as written until its
  run of record was spent: eight subjects (three interpretation screens rendered and never scored,
  calibration and respondent questions scored by code against keel-cloud's exported dimension
  registry, one read a gate story, `COMPARE` shelled to keel-cloud's engine at zero spend, one brief
  a project), eight marks (`marks.toml`; `golden_belief_recall` retired with `align.py`), the
  corpus at revision 3, `rescore.py` refusing every v8 bundle by name, and `MODELS=exported`
  refusing until the exported table carries `context`, `calibration` and `respondent`. `WHY=marks:9`
  is the run of record's event; nothing here changed `why.py`. **The v9 run of record was
  `runs/20261008T194906Z-instructions`** (2026-10-08, Claude, Sonnet 5.5 medium + Haiku 4.5, 414
  cases, $19.75; history -- v10 refuses to re-score it), re-scored under judgement call 44 and accepted by the founder as the certificate
  (decision 48); every mark met. `runs/` is gitignored: its `scorecard-v9.json` is sha256
  `1cae4bb5b85bfeb47dedfb54b51ea9d06361f79bfecbee78cd21884445e81dea`.
- **S-012**, *the journey through a host* (`evals/test_s012_journey_through_a_host.py`, specs
  `016-copilot-e2e`, `019-journey-through-a-host` and `021-short-journey`) — the third, and here
  is the argument for it. keel-cloud `canon/designs/keel-skill-design.md` §5.5 makes a host "supported" only when four
  things are true, and **two of them are this repository's**: S-001 green *through that host*, and
  the instruction eval's run of record green on it. The second has been measurable since spec 014.
  The first never has: no scenario here had ever let an agent host load the skill and decide for
  itself to run it, and the acceptance bed that writes `copilot -p "keel connect"` has skipped
  itself in all four of its run records for want of a `COPILOT_GITHUB_TOKEN` the founder does not
  use. A gate with a part nobody can measure is not a gate. So S-012 is live for the same reason
  S-004 is — **the thing under referee is a model's behaviour, and no script can stand in
  for it** — and it is opt-in through `make eval-live`, deselected from `make eval`/`make
  eval-all`, and skipped by name with its reason when no usable host CLI is there. It runs the
  host twice as a *host* (the two `<cli> -p "keel connect"` legs) and then as a *thinker* (the
  journey keel-runtime hands it), and every assertion about the host leg is made against the
  **runtime's own artefacts**, never against what the model said.

  **It is one scenario, not two.** Spec 019 parameterised it by host — `make eval-live K=s012
  HOST=claude|copilot`, default `copilot` — because keel-cloud `canon/designs/e2e-matrix-design.md`
  §5.1 makes the host one of the matrix's three axes and *"the scenario each cell runs is S-001,
  the founder's journey, through the host"*. That widens a named place; it does not add one. A
  second live scenario would still have to be argued for here.

  **And it is one scenario at four doors** (spec 024). Three of them are a founder's own agent
  CLI. The fourth is not a host at all: keel-cloud `canon/designs/ai-credits-design.md` §6 --
  *"The door decides the AI"* -- so a founder who signs up with Google at keel-web's `/signup`
  runs on **Keel's** AI, with no CLI to install, no skill to load, no device to approve and no
  runtime anywhere, and keel-cloud answers every job in process on its own Anthropic account.
  `make keels-ai` / `make eval-live K=s012 HOST=keel` walks the same journey through that door:
  leg one is **skipped** (`harness/keel_host.py` raises from every one of its methods, so a
  future edit that reached for it gets a sentence rather than an empty result that would read as
  a pass), and what is asserted instead is the six things only that door shows -- 2,000 credits
  on the shell line and no agent line, `aiPath: "KEEL"` on the wire, a balance that drops when
  the first framing is held, `execution.host: "api"` with a real `actual_cost_micro_usd` on every
  job, the founder's screens reading *Keel*, and a `KEEL_HOME` still empty when the brief is
  written. It is **the only cell in the matrix that spends the company's money** -- Keel's own
  Anthropic account, about $2.44 of inference a journey -- so it is weekly's alone, once, and
  `matrix/cells.py`'s coverage rules refuse it in `per_change` by name. Widening a named place is
  what the amendment rule permits; a fourteenth scenario would have been a fourth place and would
  have had to be argued for.

  **And every one of those doors is now entered the way a founder enters it** (spec 024, the
  second half). keel-cloud decides which AI an account runs on from the door it was *created*
  through -- the stored `return_to` of that first sign-in -- and `/connect` is the only path that
  answers `OWN`. S-012 signed in at the plain `/login` before it installed anything, so on the
  twin (where every cell registers its own founder minutes earlier) every CLI cell was creating a
  **Keel's-AI** account with a 2,000-credit grant. The legs are in the founder's own order now --
  install, *"keel connect"*, the code, and only then `/login?user_code=...` -- and so are the
  corpus riders' and S-013's. Nothing was removed; two assertions were added.

  **And what it asserts about the cards moved when keel-cloud 048 moved it** (spec
  `026-journey-one-questionnaire`). One questionnaire belongs to the project now, written by one
  `QUESTIONS` call after the last framed stage is approved, so a review card is read before any
  pick list exists. The review step asks for numbered lines and a deal-breaker; *every line offers
  a pick list* is made after the third approval, against the project's own questionnaire and the
  slice each approved card carries, once `Overview.questionsState` reads `READY`. **No assertion
  was dropped** — the comment where the old one stood quotes it and says where it went, which is
  the rule this repository works to whenever a product moves under a scenario.

  **And §1.7 moved with keel-web 027** (spec `027-journey-brief-ship`). The overview is **the
  deck** now -- the keel ship as one band per stage, three panels of *Held* and *Did not hold*,
  and *Download the brief* -- so the evidence bar, the four-count legend, the three stage cards
  and the *What this says* paragraph all left that screen, and `Overview.open` waited thirty
  seconds for a class (`.ocards`) that keel-web still draws **on a different screen**. §1.7 reads
  the deck: three bands coloured by the verdict the wire sent, three panels whose count lines are
  compared against `GET /overview` and `GET /standing` number for number, the worst panel open at
  rest, and the download live exactly when a reading exists. The paragraph is asserted on **page 1
  of the brief**, which the journey now opens and reads whole -- five pages, the 16:9 block, and an
  evidence page that carries every line's counts and **nobody's name**. **No assertion was
  dropped**: three moved with the reason written where they stood, and the one whose subject no
  longer exists anywhere -- keel-cloud's own *not yet* note -- was inverted into the download's
  disabled state, which is what a founder actually reads at that moment.

  **And it is still one scenario at two lengths** (spec 021). `LEGS=short` stops it after the host
  leg and the **first** model job, which is what every qualifying change now buys; `LEGS=full` is
  what the weekly set and, since design §16, every per-change cell buy (the nightly is suspended since 2026-09-13). That is a *stopping point* in one story, not a second
  story: the assertion the short run makes about the confirmation card is literally the same
  function the full run calls, and nothing new is asserted from the model's prose because the run
  is shorter. A `test_s013_short_journey.py` would have been a fourth named place and would have
  had to be argued for; this is not one.

  **And the back-test widens it once more, locally** (spec 062, `make backtest ENTRY=<id>`, 2026-10-22). The founder
  asked to *emulate* real funded founders and read what Keel's AI asks them and their people: so a **back-test entry**
  (keel-cloud `canon/designs/measured-beliefs/backtest/NN-slug.yaml`, the corpus schema with no `expected`, a top-level
  `idea_name`, an optional `sources`; `instructions/corpus.load(..., backtest=True)`, the golden refusals all kept) is
  walked by `corpus_scenario.run(..., backtest=evals.backtest.Backtest)` with `strict=False` -- S-012's mode, nothing
  held to the file -- by *Backtest Founder* (`backtest@keel-backtest.test`, outside keel-cloud's `fake-for`) signed up
  through `/signup`, so every job runs on Keel's AI with the routing file's own models, on the local stack, contacts,
  renders and transcriber fakes. It writes `backtest.md` / `backtest.json` (founder screens, served respondent
  questions per link, the brief as served, the readings beside the file's anchoring, cost and time), one full-page
  screenshot a founder screen and a respondent screen (`screens/`), and 060/061's export ungated (`export/`). **It is
  the fourth paid command** beside `instruction-eval`, `eval-live` and `keels-ai`: Keel's own Anthropic key read into
  that one command's environment (`KEEL_ANTHROPIC_API_KEY`; refused by one sentence without it; never logged or
  written), about $0.50 of inference (and 1,700 of the account's credits, 400 of them the recorded interviewer) for a
  twenty-person entry -- `08-fresco`, 30 jobs on Sonnet 5.5 and Haiku 4.5, 6.5 minutes -- run on the founder's word only and never by a schedule, a cell
  or `make eval` / `make unit` (`evals/run_backtest.py` is no `test_*.py`; `matrix/cells.py` never names it). A
  widening of this place, not a fifth: the subject is the same journey on the same model door.

- **The live classifier check** (`evals/test_classifier_live.py`, spec 048 FR-2) -- the fourth, argued here as the
  rule asks. keel-cloud 099 makes a model (Keel's AI, the light tier) decide what a respondent's spoken answer means,
  and the only way to know whether it gives a confident wrong answer on real items is to ask it: the FakeClassifier
  the stack and every eval founder run is guarded on every journey, but it is not the thing a stranger meets. So the
  check is live for the same reason S-004 and S-012 are -- **the thing under referee is a model's behaviour** -- and it
  is the smallest such place there could be: text only (no audio, no browser, no journey), one `classify` call a case
  on a link the founder names (`KEEL_CLASSIFIER_LINK`), refused before the first call over $0.10, `-m live`, the weekly
  macOS x Claude cell's alone (`matrix/cells.toml`), skipped by name without the link. It is not a scenario: the
  scenario set stays thirteen.

- **The noise-capture certificate** (`make noise-check`, spec 074 FR-3) -- argued here as the rule asks. Since keel-web
  115 every spoken answer is recorded and Keel writes it down (gpt-transcribe) and reads it (Haiku), and the founder's
  bar of 2026-10-26 is a claim about that pair in noise -- *every answer in a quiet room, more than 90% down to 5 dB in
  every room* -- which only the vendors' own models can answer. So the check is paid for the same reason the live
  classifier check is (**the thing under referee is a model's behaviour**) and is as small as it can be: no stack, no
  browser, no journey; the 1,260 kept samples of 2026-10-26 (`KEEL_NOISE_SAMPLES`) sent down the product's two calls
  as `OpenAiTranscriber` and `KeelsAiClassifier` make them (max_tokens 400, keel-cloud 137; the cloud checkout's own
  `classify-answer.md`), read by `Classification.validated()` restated (keel-cloud 136's partial pick included), about
  $2 and twenty minutes, both keys from the shell (`KEEL_OPENAI_API_KEY`, `KEEL_ANTHROPIC_API_KEY`) into the request
  headers alone. `evals/noise/` holds it (moved from keel-cloud `canon/designs/noise-capture-check-2026-10-26/`, which
  keeps its README and results as the record); it writes `runs/<stamp>-noise-check/` and a row on
  `runs/noise-check-register.md`, and the certificate line is PASS, FAIL naming the first failing cell, or INCOMPLETE
  for a partial run (`ONLY=`, `SNRS=`, `LIMIT=`). Never in `make eval` / `make unit`, the matrix or a schedule
  (`evals/noise/` has no `test_*.py`); everything that scores is offline and unit-tested on the canon's stored rows
  (`tests/test_noise_check.py`).

- **The copilot call bench** (`make copilot-bench`, spec 151 FR-8) -- argued here beside the noise-capture certificate,
  as the rule asks. The founder's question of 2026-11-10 is whether a copilot can tell, from a founder's own words on a
  call, which of Keel's questions was just asked, read the answer against Keel's options, tag the follow-ups and follow
  the founder -- and which OpenAI model carries it; only the models can answer that, so the bench is paid for the same
  reason (**the thing under referee is a model's behaviour**), and nothing of the copilot is built. Its named model
  places are exactly these: **the script writer** (`evals/copilot/writer.py`, `claude-sonnet-5-5` on
  `instructions/script-writer.md`, its scripts checked offline against `evals/copilot/catalogue.py`'s rules), **the
  matcher instructions** (`evals/copilot/instructions/copilot-match.md`, `copilot-state.md`, `copilot-audio.md`) and
  **the three stacks** (`evals/copilot/stacks/`: gpt-transcribe then Haiku 5.5 turn by turn; gpt-live-transcribe and a
  running state on Haiku 5.5; gpt-audio-mini on the audio), with the voices (`evals/noise/synth.tts`) at the audio
  level. The same key and money rules: both keys from the shell (`KEEL_OPENAI_API_KEY`, `KEEL_ANTHROPIC_API_KEY`) into
  the request headers alone, never logged, echoed or written; on the founder's word per round (R1 text, then audio,
  then R2, R3, R4, each gated by the round before); never in `make eval` / `make unit`, the matrix or a schedule
  (`evals/copilot/` has no `test_*.py`). It writes `runs/<stamp>-copilot-bench-r<round>-<level>/` and a row a stack on
  `runs/copilot-bench-register.md`; the certificate line is PASS, FAIL naming the first failing cell, or INCOMPLETE
  against `evals/copilot/bars.py` (the founder's to change). `DRY=1` needs no key (the fake writer, canned events,
  nothing spent), and everything that scores is offline and unit-tested with no call (`tests/test_copilot_bench.py`).

- **The copilot prototype** (`make copilot-prototype [PORT=8765] [QUESTIONNAIRE=...]`, spec 152 FR-6) -- the founder's
  hand test of the copilot on a real Google Meet, built from the UX page of 2026-11-11 (round 1 of the bench). It is
  **Stack 1 exactly as the bench ran it** (`evals/copilot/stacks/turn_by_turn.py`: gpt-transcribe, then Haiku 5.5 on
  `instructions/copilot-match.md`, `base.event_from` / `base.advance`), called -- not copied -- by a stdlib server on
  127.0.0.1 (`evals/copilot/prototype/server.py`) behind one vanilla page (`copilot.html`, `.js`, `.css`): the
  microphone is the founder, the shared Meet tab the respondent (or one microphone and `T` in rehearsal), turns cut at
  0.7 s of silence, and the UX page's card (Now with the frame pills of `frames.json`, Heard, Filed, every key) in a
  380 x 560 picture-in-picture window. It prints the URL and opens no browser. Its log is
  `runs/<stamp>-copilot-prototype/` (`turns/<seq>-<who>.wav`, `events.jsonl` in the bench's event shape plus `heard`,
  `reply`, `parts`, `seq`, `who`, `wall`, `keys.jsonl`, `session.json`), so a hand call can be scored like a synthetic
  one; no register. **Not product code**: no sign-in, no project, nothing in keel-cloud or keel-web. The same key and
  money rules as the bench: both keys from the shell into the request headers alone, refused in one line (exit 2)
  without them, cents a turn, on the founder's word, never in `make eval` / `make unit`, the matrix or a schedule; its
  tests run the server on `FakeClients` with no key and no call (`tests/test_copilot_prototype.py`).
- **The follow-ups judge** (`make follow-ups-judge`, spec 177 FR-3; keel-cloud 293 FR-6) -- argued here as the rule asks,
  on the founder's standing word for this check (2026-11-29: *"ensure that we put a check to ensure that the follow-up
  question makes sense"*). The walk is unpaid (the local stack, the fakes, nine people on the wire across the three
  stages over two entries); then ONE call through the film reader's door (`quality.film_reader.FilmDoor`, the Messages
  API, `KEEL_ANTHROPIC_API_KEY` from the shell into the header alone) at `quality/readers.toml` `[follow_ups_judge]` --
  Sonnet 5.5 at medium, about $1 at most and cents in practice -- reads every follow-up a person heard against the
  answer just given on the founder's four rules (one question; says the answer back; every sentence under 20 words;
  makes sense as the next thing a person would ask) and marks each pass / fail with its reason
  (`quality/readers/follow-ups-judge.md`, one JSON array back). The sheet is the founder's
  (`runs/<stamp>-follow-ups-judge/follow-ups-judge.md`, a copy committed at
  `specs/177-the-follow-ups-judged/judge-sheet.md`); **a fail is a defect of keel-cloud 293**, named, never scored around,
  and the target goes red on it. Never in `make eval` / `make unit`, the matrix or a schedule; `DRY=1` walks and writes
  the sheet with nothing judged; its tests run on a canned sheet with no model (`tests/test_the_follow_ups_judged_177.py`).

**The canon comes first**: keel-cloud `canon/CANON.md` holds the governing documents,
their precedence, and the ledger this repo's `tests/test_journey_coverage.py` enforces. This
repo deliberately floats at sibling HEADs (a referee pinned to the past can't call the present).

**The runtime is a referee's target, not the referee's tool**: `keel connect` is never launched by
this harness directly (`python3 -m keel_runtime`) — only through `keel-connect-skill`'s own
script (`harness/connect.py`), because that skill is itself one of the four applications under
referee. `make up` ends with the runtime not yet running; S-001 starts it, because starting it is
part of the journey.

**And the runtime that runs is the one that travelled inside the skill** (spec
`012-bundled-runtime`, keel-cloud `canon/designs/keel-skill-design.md` §3.2): the `keel_runtime/`
package `make runtime` puts beside keel-connect-skill's scripts, **not** the `../keel-runtime`
checkout. Nothing here passes `--runtime-path`, and `KEEL_RUNTIME_PATH`, `KEEL_HOME` and
`KEEL_BASE_URL` are scrubbed out of every child this stack launches — a founder is on the skill's
rule 2 and so is the referee. `make up` gates on the package and names
`make -C ../keel-connect-skill runtime` rather than running it: **this repo never writes to a
sibling repository**, and that target refuses on a dirty keel-runtime checkout anyway. `make down`
asks the runtime to `disconnect` (through the skill's own `keel_disconnect.py` when it exists) and
reads the outcome that proves it went; it does not signal a pid. **And S-001 now leaves the same
way a founder does** (spec `011-keel-disconnect`): its tail shells that script and only that
script — never `python3 -m keel_runtime disconnect` — and asserts `GET /v2/me` reads
`agent.connected` false **within two seconds**, which is the one end-to-end proof of
keel-runtime's goodbye in any of the four repositories. `harness.connect.stop_runtime_via_skill`
is that door and has no fallback; `stop_runtime` is `make down`'s and keeps one. The `../keel-runtime` checkout
stays configured for the two places that *read* its source: `harness/canary.py` and
`instructions/prompts.py`.

**And what ships is refereed too** (spec `013-skill-distribution`): **S-009** installs
keel-connect-skill's four `make dist` trees the way their own installers install them — a
plugin's `skills/`, `install.sh --host claude` run for real, a repository's `.github/skills/`, a
Spec Kit extension directory — and asserts the same contract shapes byte for byte out of all
four, which is L1's gate on the far side of an install (A-6). `make acceptance`
(`stack/containers/acceptance/`) takes the same question to Linux: Debian 12 and Debian 11 — the
3.9 floor itself — on `linux/arm64` and `linux/amd64`, against this stack at
`host.docker.internal:18080`. Its **model-driven half** (`claude -p`, `copilot -p`) reads
`ANTHROPIC_API_KEY`/`COPILOT_GITHUB_TOKEN` **from the caller's own shell and nowhere else** (T-5);
with neither set it skips itself by name and the reason goes into the run record. As with
`make dist` and `make runtime`, this repo **gates on the built trees and names the command** —
it never writes to a sibling.

**And there is a fourth service now** (spec `015-stub-oidc-and-two-founders`, keel-cloud
`canon/designs/google-sign-in-design.md` §10.1-§10.3): `stack/stub_oidc/`, a standard-library OIDC
issuer `make up` starts first, on **18090** (eval) / **18091** (playground). keel-cloud's founder
login is becoming Sign in with Google, and §3.6 is the whole test story -- **the issuer is
configuration**. `KEEL_OIDC_ISSUER` defaults to Google and a deployment sets nothing; this stack
names the stub, so the product keeps exactly one login path and the eval walks all of it. The stub
has no password, no bypass header, no test-only route and no second trusted key, and it refuses a
bad PKCE verifier, a reused code, a mismatched `redirect_uri` and an unknown client -- a stub that
accepted anything would prove nothing about keel-cloud's half. Its two identities (**founder A**
*Eval Founder*, **founder B** *Nour Haddad*) live in `stack/oidc.py`, once.

**The second half has landed** (keel-cloud `master` 866a611 carries spec 032). There is no
password anywhere: `harness/browser.py:Auth.sign_in(identity)` clicks the real *Continue with
Google*, clicks the founder's own name on the stub's account picker, and comes back through the
real callback -- and `stack/auth.py`'s one browserless sign-in walks the same three hops on a
`requests.Session`. **Never a transplanted cookie, never a seeded session, and no function
anywhere in this harness that produces a founder session by any other means.** Two scenarios came
with it: **S-010** (two founders on one instance -- every one of another founder's routes a bare
404) and **S-011** (the callback's own refusals, each with the founder-voiced line the design
names). The scenario set is **seventeen** (spec 052 added S-014, the healthy project; spec 071 S-015 and S-016, the
two study-scope journeys; spec 092 S-017, one open link for a group).

**Study scopes** (spec `071-study-scopes`, 2026-10-25; keel-cloud 133, contract 38; keel-web 109 / 110 / 111): a
project is one of four configurations chosen on *What do you want to validate?* -- PROBLEM, SOLUTION,
SOLUTION_COMMERCIAL, COMMERCIAL -- or **ALL**, the harness's own (accepted on the wire, never offered by the web). Every
golden journey and back-test creates its project as ALL: `Landing.name_project` walks the choose screen by picking
nothing and `ScopeChoose` carries the one create request with `scope: ALL` (`ScopeRewrite`, a one-shot route on
`/v2/projects`); `Journey.scope` is held on the overview and the list. `Entry.scope` (ALL; the corpus records none,
REVISION 16) and `harness/vectors_script`'s scope rules (the scope's vectors, the parts each link serves, the gate's
clock, the calibration and part-1 jobs) return today's answers under ALL -- the seven's scripts and the back-test
entries' people, founder inputs and plans are byte-identical to master's. **S-015** (`evals/test_s015_problem_only.py`)
and **S-016** (`evals/test_s016_money_only.py`) walk `evals/scope_journey.py` on seeds derived from 01-countly: the
problem study (Countly's own four problem standings held) and money alone on a B2B persona (the restaurant owner
decides; only the decision-maker's link; the problem in one spoken sentence before the idea card), each scored by
`evals/scope_marks.py` (SC1-SC7, `SCOPE_MARKS_VERSION` 2 since spec 073, a journey ruler; `MARKS_VERSION` stays 20). `make backtest
SCOPE=` / `scripts/backtest-host.sh --scope` walks an entry as a study of that scope (`strict=False`, the marks as
findings) and records it in `backtest.json` and the register row's Door cell; the gallery's index rows carry `scope`.
DRIFT #95 (a scoped study's *Lock and approve* never lights: `PlanView.complete`), #96 (money alone's hidden recall
window sent as 7 nights) and #97 (`ScreenChain` chains out-of-scope calibrations) are **closed** (spec 072; keel-cloud
134 / 135, contract 39; keel-web 112): the plan is held complete over the scope and the lock pressed on the page, money
alone sends, draws and reads back no window, the script carries the scope's calibrations alone, and a lock receipt may
name no job (money alone). Each is a failing guard should it come back.

**The founder's staging review of 2026-10-26** (spec `073-founder-feedback-2026-10-26`; keel-web 113 / 114, keel-cloud
unchanged, contract 39): the context step is one state at a time (`[data-testid=context-step][data-context-state]`) --
every walk holds form -> Save -> the wait in the form's place (the counter, the phase bar, the truth card; no field, no
Save) -> the *Keel understands* card in the wait's place with *Edit* (`Corridor.context_states`, a MutationObserver
installed before Save), and S-005 alone (`run(..., context_edit=True)`) re-opens the confirmed context and presses
*Edit*: the form back, filled with what was confirmed, nothing saved. *A word from you* is hidden: the last step starts
on its first visible screen (the pilot 1 of 2, who asks 2 of 2; the problem study's who asks alone, no counter), the
word's address redirects there, the interviewer leg writes no founder's word, and every text link's last screen is the
thank-you's default words as served (the exit screen owes none). SC2 (`SCOPE_MARKS_VERSION` 2) and IM5
(`INTERVIEWER_MARKS_VERSION` 8: no word stored, every THANKS clip the default thank-you) are re-pinned. The full
Overview draws no panel lead (`rp-plead`); the brief's page one keeps it and `report_binding` counts it as the sheet's
own (`REPORT_MARKS_VERSION` 2). The welcome per scope: `guide_marks.welcome_clip` -- `welcome` under ALL on S-005/006/
007/014, `welcome-problem` on S-015, `welcome-money` on S-016 (read off the welcome passed by), the four new clips
counted with the manifest's 42 (G12 reads them; `GUIDE_MARKS_VERSION` stays 3). The AI player's crop is read by its own
classes and recorded (`record["ai_band"]`), never scored. `MARKS_VERSION` 20 and corpus REVISION 16 unchanged.

**One recorded path, and the noise-capture certificate** (spec `074-recorded-path-and-noise-certificate`; keel-web 115
-- 120, keel-cloud 136 -- 138, contract 40): keel-web 115 retired the browser's recogniser, so the AI walks drive the
recorder. `ivs.SPEECH_SEAM` restates keel-web 115 FR-5's `installFakeSpeech` -- the fake recorder and the always-granted
microphone; `__say(text, final=True)` pulses the level for three ticks and goes quiet, and the next `stop()` hands back
the said words' UTF-8 zero-padded to 20 KiB as `audio/webm`, which keel-cloud 136's `FakeTranscriber` trims and hears
through the real `/interview/answer` (no stand-in on the seam). `__listening()` is the recorder running; `ear()` /
`wait_ear`, the recogniser's counts and the `not-allowed` leg are gone (`recorder()` / `wait_listening`); every spoken
answer is `how` RECORDED and no `classify` is sent; the text box's seam (`text_seam`) drives the same recorder by a
level, its recording the zeros alone (the stack's fake still hears `FAKE_TRANSCRIPT`). S-005's follow-up says the line
into both windows (the pause, then *Save and next*) and presses *End* in that hold: the pilot ask after *End* records
on the kept stream (keel-web 116 FR-2); S-006's makes a sound and leaves the second window silent to its cap. Keel-web
116 FR-1: *Microphone off* is read once the done screen shows it, the release after the thank-you's end (never while it
plays; StrictMode's release at load read for not moving). Re-pinned (`INTERVIEWER_MARKS_VERSION` 9): IM9 (RECORDED,
SPOKEN retired), IM19 (*Recording your answer.* and *Hearing you…*, one recording, one read), IM21 (no recording in a
beat) and IM25 (every follow-up window recorded: the pause, Save, the cap). Keel-web 117: the occasion is read through
the card's *I'll ask about* line's *Change* (Esc puts it back, nothing edited); the scripted card carries no stem, so it
draws no line (117 J-4) and the noun is held on the confirmed view; Edit's form draws no occasion block. Keel-web 119:
Send more's row is picked by its name (the AI row carries *Hear it*). `make noise-check` (above): the certificate.
`MARKS_VERSION` 20 and corpus REVISION 16 unchanged (keel-cloud's corpus is at revision 16).

**Follow-ups at once, the morning's fixes, and One more thing** (spec `075-follow-ups-at-once-and-the-morning-fixes`;
keel-cloud 139 -- 142 and 144, keel-web 122 -- 124 and 126, contracts 41 and 42): up to two follow-ups, each asked right
after the item it hangs on, the end's only for a rung still owed (`interviewer_fake.asks`, `vs.follow_up_plan`); every
route call carries `asked`, the response `followUps[]`, the stored and the stage rows read the list. The text walk
answers every follow-up screen it meets (after an item's *Next* and after *Send my answers*), and since keel-web 126
tells the one asked on the spot after Send from the end's by its rung (the last item's) -- every screen, the AI sheet's
kicker and its where-word say one kicker, *One more thing*, and every FOLLOW_UP clip opens on *One more thing.*
(`fake.ONE_MORE_THING`; *One last thing.* is `RETIRED_LEAD_IN`, re-rendered once by keel-cloud 144 on a recording that
still says it); the answers line under a person is *One more thing · {rung}: "…"*. The money-only walk holds one kind
(139); every Price step reads its cost box in 140's words; the chain cost step reads *Per* / *of* pre-filled and the
rate row (123); Ability to pay's said line is Keel's reading with the counting sentence (141). Contract 42 (keel-cloud
144): S-006's Try it yourself walks on to the story and holds the hello and the story written down through the
founder's own `interviewer/transcribe` (`dry_run_written_down`: on the gate's id, taken, no miss words), and the wire
checks the route beside the follow-up twin (`_dry_run_transcribe`: the story, the follow-up at 120 and the mic test
written down; an unknown id and a link's gate 422 `ITEM_NOT_ON_FORM`, 90 s 422 `SHAPE_MISMATCH`; nothing stored) -- the
stack's fake transcriber serves it unchanged. Keel-web 126 FR-4: the story's speaker holds the permission sheet through
the seam (`text_seam(held=True)`, keel-web's `installHeldMic` restated; `SpeakBox.grant`), reads the box `asking`
(*Allow the microphone…*, *Cancel*, no waveform, no clock, nothing recorded, Continue off) before T2, and holds the
microphone kept through the take and let go on the done screen. Re-pinned (`INTERVIEWER_MARKS_VERSION` 10, then 11):
IM23 (the order, `asked`, `followUps[]`; one kicker), IM24 (a skip not sent, the step after it), IM25 (every follow-up's
windows), IM26 (asking, the microphone kept) and IM27 (*One more thing.*). Keel-web 122's public pages: no check here
reads Plans' numbers or the legal pages' sentences, and the matrix smokes neither `/terms` nor `/privacy`, so nothing
moved. `MARKS_VERSION` 20, corpus REVISION 16 and every other ruler unchanged. **The light gate** (the founder's word,
2026-10-27): `make unit` and S-005 on the local stack; the other five journeys are the thorough pass's. A journey that
fails mid-way leaves the scripted runtime it started connected, its script moved on: `make down` and `make up` before
the next run (spec 075 D-02).

**The quality cycle** (spec `079-quality-cycle`, 2026-10-28; built on 078's readers and 063's gallery). **A session told
*"kick off the instruction set"* reads `quality/CYCLE.md` and nothing else**: the runbook of the six steps -- the
kick-off (`make quality-walk ENTRIES=<ids|default> [SCOPES=] [DOOR=keel|host] WHY="<the founder's words>"`, paid: per
entry and per scope `make backtest`, then `make read-screens` on the new bundle, then `make read-table BASELINE=1
CYCLE=`; the record `quality/cycles/<yyyymmdd>-<cloud7>.md`), the comparison (`quality/TABLE.md`'s head: this cycle, the
baseline, the bar), the adviser (`make quality-advise CYCLE=`, paid, one call per weak row, `quality/readers/adviser.md`,
proposals in `<record>-advice.md`, **never applied** -- a taken one is a keel-cloud spec), the rerun, the acceptance
(`make quality-accept CYCLE=`, free, on his word only: a new `quality/BASELINE.md`, the old one under
`quality/baselines/`, and `make gallery SCORES=quality/scores` from that cycle's bundles -- a bundle the readers did not
pass refused by name -- with the keel-web refresh sentence printed) and the cadence (`make quality-due`, free). Its
settings are `quality/cycle.toml` (entries, scopes, door, the bar, the weak rule, reader and adviser), held equal to
`quality/rubric.py` and `quality/readers.toml`. The adviser is the readers' door again (the judge's argv, a pinned
model, no key), so the LLM places stay four. No target of it is a dependency of anything; none runs from `make eval`,
`make unit`, the matrix, a checker or a schedule. The thirteen bundles of 2026-10-24 are never scored.

**The back-test under a scope** (spec `082-backtest-under-a-scope`, 2026-10-28; after cycle 1 stopped 13 of its 15
walks). A walk under `SCOPE=PROBLEM` or `SOLUTION` sends the entry's PRIMARY people alone (`vectors_script.study_people`:
the B2B people are the money study's, keel-cloud 133, and those projects have no `COMMERCIAL_B2B` kind -- cycle 1's
KeyError); COMMERCIAL and ALL send everyone, and the follow-up lines, the themes screen and `inputs.json` read the list
that comes back. The chain cost step reads *of* (`chain-base`, its helper, the rate on hours) after the period pill, once
`chain-equation` is drawn (keel-web 123 FR-1). The cycle record's head and `TABLE.md`'s say under the score how many
walks reached their end and which stopped (study -- the step), and a keel-cloud or keel-web sha that moved mid-cycle
(each study's own sha recorded; named, never refused). Cycle 1's record is not rewritten; `make read-table
CYCLE=quality/cycles/20261028-88bfce8.md` reads the same facts from its studies and score files. Readers, rubric,
weak rule, adviser, journeys, `MARKS_VERSION` 21 and `REVISION` 17 unchanged.

**The two studio faces in the harness** (spec `083-two-studio-faces-in-the-harness`, 2026-10-28; keel-cloud 143,
contract 44, + keel-web 125). `harness/interviewer_fake` mirrors 143: `FACES` DAPHNE, SASKIA (the enum's constants whose
offered flag is true, in order), `PRESELECTED` DAPHNE; `RETIRED` = `RETIRED_110` (094's JUDY, JIN, ANNA, TITO: no
constant, no hello on keel-web) + `RETIRED_143` (LIVIA, JIA, MARIEKE, CHUKWU: still constants, keel-web keeps their
files), a pick of any 422 FACE_UNKNOWN; `served_hello` is null for a retired face, as 143 FR-4 serves a recording of
one. The interviewer leg's first recording is the face that is not the preselected one (SASKIA) and the change goes to
the preselected one (DAPHNE), every face word read from the fake; `test_the_faces_are_keel_clouds_own` reads keel-cloud's
enum on the offered flag. The marks only read the data: `INTERVIEWER_MARKS_VERSION` holds at 12. The interviewer's
hellos are heard unmuted: on a machine whose audio output stalls, headless Chromium fires `playing` and never advances
(any face; muted or `--disable-audio-output` plays to the end), so IM28 / IM30 fail for the machine, not the product.

**The card's condition is the settled one** (spec `084-card-condition-settled`, 2026-10-28; keel-cloud 148 FR-1,
contract 44 unchanged). The context card's *Only people who:* line reads the condition the confirmed context stores
(`vectors_script.card_condition` = `segment_of(entry)["condition"]`), so on a `DRAWN` row (07-mulchrun) it is code's
*are based in the Dallas-Fort Worth suburbs* although the scripted result (`scripted_segment`) writes none; spec 077's
"none on 07-mulchrun" no longer holds. S-007 red on staging `f48f256` + keel-web `786d4c3` until this.

**Decided before** (spec `087-decided-before`, 2026-10-29; the founder, after deciding every proposal of cycle
`20261028-f48f256`'s advice: *"whatever the agent found and we decided not to go ahead should be recorded, so that
it's kind of snoozed next time"*). `quality/decisions.toml` is the file of record, one `[[decision]]` per decision
(`id`, `cycle`, `proposals`, `row` = scope / audience / dimension / screen, `fix`, `decision` taken | declined | held,
`spec` on taken, `until` spec-merged | never | a cycle id, `why`, and `merged` when the coordinator writes it);
`quality/decisions.py` reads it and `make unit` refuses a file whose entry lacks a field, says another word, or names a
scope, audience or screen the cycle does not score. A weak row whose `row` and `fix` match a decision is **snoozed**
while its `until` holds: listed under *Decided before* in the cycle record and at the end of the advice page, never
sent to the adviser, not counted. The adviser's prompt carries the declined decisions on its row (`{{declined}}`),
and a proposal that names one in `reopens` is refused by row, naming it (as 081 FR-6 refuses a special case). **The
coordinator's duty** (`quality/CYCLE.md` step 3): after a walk-through with the founder, add his decisions before
the next advise; after a merge of a spec a decision names, write `merged = "<sha>"` on it so the row competes again.
`make quality-advise CYCLE=quality/cycles/20261028-f48f256.md DRY=1` listed all 62 weak rows under the decisions of
2026-10-29 and sent nothing; with the eight `merged` marks of 2026-10-29/30 it lists 15 and would send 47 (spec 085). No model, no new LLM place; readers, rubric, weak rule, `REVISION` and the marks
unchanged.

**The read-back in two sentences** (spec `085-read-back-mirror`, 2026-10-29; keel-cloud 149, merged `73426a67`,
contract 44 unchanged). `vectors_script.sentence` mirrors 149's `ReadBack.sentence`: *{Segment}. When {when}, they want
to {what}. We'll ask about the last {window}.* (since spec 103 / keel-cloud 168 the window its own sentence; 149 wrote
*, counting the last {window}.* on the job) -- the segment whole (`qualifiers.segment`, 148's own *whose* / *that* /
*which* kept, said once by `in_core`), a full stop, the circumstance with its first letter raised, and the job on the
people's verb (`qualifiers.they`: *they {job}* where it already opens *want to* / *need to* / *try to* / *have to* /
*must*, *they are trying to* on *trying to*). The harness's draw (`vectors_script.condition_from(part, before)`,
`drawn_condition`) follows 149 FR-3 through `qualifiers`: a list *A, B or C* is one part (`parts`), a participle is its
verb (`bare`), *whose jobs run on ...* draws *have jobs that run on ...* (`thing_of_theirs`), an organisation's
participle or relative clause draws *work at a {head} that {verb}s ...* (`organisations_clause`, 131's frame before it),
so the tool branch draws only where the people are the subject. `leg_context`'s strict compare reads the mirror, so the
journeys moved with it; 17-expanse's *have 100 or more GPUs* is 145's amount branch, which neither 149 nor the harness
draws. `make unit` on a keel-cloud-docs snapshot at `73426a67`; `make eval K=s005` / `K=s007` owed on a stack at 149+.

**Corpus revision 18 and the follow-ups that name the thing** (spec `086-revision-18-and-the-gate`, 2026-10-29; keel-cloud
152, merged `21395ab0`, and 154, `9f78b765`, contract 44 unchanged). The reader reads **revision 18** and refuses 17 by
name: seven belief templates and the Prevalence phrases in the founder's words, the rate cost's belief *The problem
already costs the payer about ...: {loss}.* (`chain.cost_belief`, rule C), no standing moved -- rule D18
(`tests/test_corpus_r18.py`) holds every entry to its `corpus-r17/` / `backtest-r17/` record (the revision; on the golden
seven the eight belief fields; on the eleven rate back-tests the cost's sentence; `expected` whole), D17 and D16 kept as
mirror-against-mirror records. Invariant 4 reads `{value}` once on every template; the harness's Prevalence phrases are
the bin's share; the Importance Check box reads *Of these {n}, ...*. `MARKS_VERSION` 21 stands (no mark scores a belief
sentence) with the seven r18 digests in its header. The follow-up ladder is 154's (`interviewer_fake.LADDER`, `ALSO`,
`FILL_DEFAULTS`): every rung fills `{job}` (`vectors_script.job_gerund`), `{solution_name}` (*it* where none), `{step}`
and `{effort}` as -ing phrases, the spoken line filled from the project (`lock_values`, `follow_up_clip` =
`FollowUpComposer.clip`), Price, would-not-pay, Buyer and payer and Purchase friction naming the idea; IM27 reads the
leg's filled clip words (`INTERVIEWER_MARKS_VERSION` 13). The gate keeps its two chips (keel-cloud 153 as merged): FR-4
was struck, no gate pin moved. `make unit` gated on keel-cloud-docs snapshots at `21395ab0` and `1602f8b4` (153 + 154);
the ladder's registry reads skip by name on a keel-cloud before 154. `make eval K=s005` / `s006` / `s007` owed on a stack
at 154+.

**One charge per interview, at Begin** (spec `088-credits-at-begin`, 2026-10-29; keel-cloud 156, merged `68ff142a`,
contract 45, `InferenceCharge.VERSION` 12). `PRICE_VERSION` is **12** in both fakes; `harness/interview_charge.py`
mirrors 156 -- `INTERVIEW` 30 at Begin, `INTERPRET` and `THEMES` 0, §6.3's five-participant journey **1,355** credits
(was 1,250), the Begin key `interview:<invitationId>`, the INACTIVE body *This link is no longer active.* -- held to
keel-cloud's `InferenceCharge` and `InterviewController` (skipped by name before 156). The scripted person posts
`interview/begin` before the response (`vectors_script.PersonInputs.scripted_posts`): S-006's interviewer leg Begins
the Let-them-choose link twice (one INTERVIEW row of -30, none on the second) and the recorded link before its first
window; the full leg walks the link's gate (`_inactive_link`: INACTIVE at 29 on the wire, served at 30, the begun link
still served at 0 while a never-begun one is INACTIVE), its balance moved by labelled stand-ins
(`stand_in_balance(label=...)`). Every reading and themes HOLD is held at 0, and both legs' *no other row* sweeps let a
Begin's row through. **What keel-web 131 owns waits behind one marker**, `interview_charge.WEB_131_BUILT` (or
`KEEL_WEB_131=1`): the screens' Begin row (S-005 and S-006's AI and chip links, S-006's decision-maker) and the
inactive page are recorded as *SKIPPED -- keel-web 131 not yet built* until it is set. `make unit` gated on a
keel-cloud-docs snapshot at `68ff142a`; `make eval K=s006` owed on a stack at 156+, and `K=s005` / `K=s006` with the
marker on after 131.

**Corpus revision 19 and the three moved controls** (spec `089-revision-19-and-the-controls`, 2026-10-30; keel-cloud 158,
merged `e3d34831`, contract 46; 159, `1cf2ebc3`, contract 47; 160 at `ad5f6441`). The reader reads **revision 19** and
refuses 18 by name: Relative advantage is **one scale**, `scale_four` (*A lot better · A little better · No difference ·
Worse*, *I can't tell* apart), every recorded answer moved by the one rule (`registry.from_three`), the golden row
recording `optionCounts` on the four; rule D19 (`tests/test_corpus_r19.py`) holds every entry to its `corpus-r18/` /
`backtest-r18/` record (D18, D17, D16 kept mirror against mirror). The corpus's Frequency and Importance rows still record
`segmented_0_to_7` / `pick_two`, read as 158's `segmented_1_to_n` / `pick_one_then_one` (`registry.RECORDED_CONTROLS`).
`MARKS_VERSION` 21 stands with the seven r19 digests; **`INTERVIEWER_MARKS_VERSION` 14** (IM20 reads one tap, the item's
*And one more?* clip, then the second). On the wire and the screens: **Frequency counts from 1**, and the five recorded
0s after a yes (04-linerly Bruno Costa, Dmitri Volkov, Gwen Price; 05-paidly Petra Novak, Talia Ben-David) are sent as
*I can't recall* (`vectors_script.ZERO_AS_CANT_RECALL`), each named in `PersonInputs.notes` and the journey's findings --
the corpus untouched, the founder's call held as `D-2026-10-30-01`; **Importance asks one, then one more**
(`vectors_screens.Interview._one_then_one`, `interviewer_leg._Walk.tap_one_then_one`; one pick with `NOTHING_ELSE` a whole
answer; `interviewer_fake.MORE` *And one more?*; the classifier's `ask: second`; S7 never says *; pick two*);
**Relative advantage is one tap** (no `advantageIds`, no benefit ticks, no advantages ask, `yes_no_per_benefit` retired;
the question *... have made it go better for you, or not?*, the plain frame past 20 words; the follow-up rung on
`no_difference` / `worse`; the brief's line *said it would have gone better, K of them a lot*, `brief_facts.benefit_view`).
160's frames: the served Frequency opens with the window (`vectors_script.frequency_served`, `frequency_held`: the unit said
once, then the cut), E4 still measured on the frame before 160 (`frequency_question`, `wording.frequency_measured`). A
keel-cloud `build/brief-facts/` or `build/spoken-corpus.txt` written before 159 is skipped by name. The screen and
AI-link walks are written to keel-web 135's spec, which is not built: `make unit` green against the live keel-cloud-docs
checkout at `ad5f6441` (3,768 / 0 / 63); `make eval K=s005` / `s006` / `s007` owed on a stack at 160+ with web at 135.

**The money screens, the three controls and the founder screens as drawn** (spec `090-the-money-screens-and-the-controls-as-drawn`,
2026-10-30; keel-web 134, 135's build, 130). The cost box asks the mode first and alone (`Corridor._chain_cost`: the
line `chain-cost-line` read, *Per* and the period chips read only after the pick -- `before_mode` held at none by
`corpus_scenario._hold_the_mode_first` -- the line held to `costHowLine`'s shape, `vectors_screens.cost_how_line` /
`cost_line_parts`: *the buyer's organisation* on B2B, else the context's people, *each {occasion}*, never the
circumstance); RATE is *A share they lose*; the price is six named choices, one click on its own id
(`chain_price_choice`; `chain-share-COST_BASE` is gone). The three controls are walked as 135 **builds** them (its
harness list H-1 to H-16): the AI sheet's second ask read from `[data-testid=ai-sheet] [data-testid=second-ask]`
(`Player.second_ask`), IM20's `one` read after the `more` clip, Importance with picks taken before the escape (one pick +
*Nothing else*, never *None of these*; one pick by speech then *Nothing else*), *Pick one.* held over Importance and the
scale, the text page's second ask by its test id, `pick_two` retired from the walks, no `advantages` read off a
contract-47 wire. **The five recorded 0s are sent as the count 1** (`vectors_script.ZERO_SENT_AS_ONE`, the founder's
D-2026-10-30-01), each still named in `PersonInputs.notes` and the findings. Send more's ways are *People I know by
name* / *People I found with Keel*; the persona question and L1's title are matched by their shape (130's
`personaQuestion`, `beforeInterviewerTitle`); *Lock and record {face}*, *Lock and write the questions*, *Offer a pilot?*.
IM2 / the L1 *no price* assertion meet 130 / 132's *uses ... credits* on L1 -- named for the coordinator, not moved.
`make unit` green against keel-cloud-docs `a396fe9f` and keel-web `02b952c`; the journeys owed after the merge.

**The phrase is the people's: the harness mirrors keel-cloud 161 and 163** (spec `093-the-phrase-is-the-peoples-mirror`,
2026-10-30). The scripted Current solution draft writes the act bare (`vectors_script.bare_phrase` / `said_phrase`,
`ItemFrames.bare` / `said`; the saved list and the Check screen's corpus list too; the corpus still records *your way of
...* and is never edited); the rung is *You said {phrase} works for you. What keeps it working?* (`{phrase}` filled at
the lock, default *the way you do it*; `LADDER_SHA` `b009fac8`; the ladder's registry tests, silently skipped on a 161
registry, run again). **`MARKS_VERSION` 22** (calls 124-126): `L1` in 161's words (a drafted *your way of* faults), `L5`
admits one `suggested` on Purchase friction and Compatibility (keel-cloud 121 FR-3), never elsewhere; an Adoption friction
face is framed as `ItemFrames.adoptionFriction` frames it (`spoken.adoption_frame`: *would you ...* said *You'd ...*), so
K2 counts the cloud's words, and K3 reads the framed line (a base-form clause passes, a third-person subject faults).
`OLDEST` stays 20. Re-scored at v22, the founder-lists screen of 2026-10-30 keeps only spec 091's Importance L1s (its
L5 and K3 faults gone); the 2026-10-29 one loses its L5s.

**A drafted list is held to the draft's rule, not the save's** (spec `091-the-draft-list-minimum`, 2026-10-30).
**`MARKS_VERSION` 23** (calls 127-128): `option_validity`'s `L1` counts Importance's draft (`rival_list`) as
`founder-lists.md` asks it -- with the job's `answers` `{}` the problem itself alone (one item), with the founder's Answer
the problem itself and the N difficulties it names (1 + N, at most `saves.max_items`; `score.named_difficulties`);
`saves.min_items` is the save's rule, read only where a saved list is checked (`corpus._check_list`). `OLDEST` stays 20.
Re-scored at v23, the 2026-10-30 founder-lists screen reads 33/33 and the 2026-10-29 one 27/33 (Importance valid on every
run). **`INTERVIEWER_MARKS_VERSION` 15**: IM2 (and the journey's *L1 revisited ... no price*) reads L1's one served
credits sentence (keel-web 130 / 132: *... which uses 400 credits.*) as the screen's own words -- once, at the served
`changePrice`, no currency (`interviewer_marks.price_words_on`). FR-3a: `models.CLASSES` ends on `example_match` (keel-cloud
routing v13, dormant), and a unit test reads the live `model-routing.json`'s classes against `CLASSES`.

**One open link for a group: three strangers sign in with Google** (spec `092-one-open-link-for-a-group`, 2026-10-30;
keel-cloud 162, contract 48; keel-web 136). **S-017** (`evals/test_s017_open_link.py`, the walk `evals/open_link_leg.py`):
01-countly locked on the scripted runtime, the founder stood on Keel's door with a fresh grant (stand-in keyed
`e2e-eval:092:`, reversed in a `finally`) and the interviewer recorded (`POST interviewer/face`, the fake renderer); Send
more's third way (*A group, with one open link*, `Interviews.send_group`) makes one *Let them choose* link; four strangers
registered on the stub issuer (`stack.auth.register_stranger`: `POST /identities`, the `sub` the stub's, addresses under
`strangers.keel-e2e-eval.test` -- never a real person's) meet it. A and B sign in through the browser (`harness/browser.py`
`Arrival`: the card, *Continue with Google*, the stranger's own button on the picker, keel-cloud's participant callback,
their own `/i/{token}`); C on the wire (`stack.auth.sign_in_arrival`: start, the stub's `/authorize` with `identity=`, the
callback, each hop by hand, the `keel_arrival_` cookie kept). A begins with *Answer in writing* (`walk(begin=
"choice-write")`), answers and opts in; B stops after the gate and resumes there on a second sign-in; A's second sign-in
is ALREADY_ANSWERED; Sent's *By group* tab (`study_line`, `tabs`, `groups`, `group_rows` with the email under the name,
`close_group` / `reopen_group`) is held to the wire; a closed link serves D the inactive line; the ledger carries exactly
two INTERVIEW rows; the Pilot view carries A's email. `stack/oidc.py` `cloud_env` sets
`KEEL_GOOGLE_PARTICIPANT_REDIRECT_URI` on the cloud's origin beside the founder's (a stack booted before this needs `make
down && make up`). Local only: the remote profile refuses S-017 by name. FR-4a: Send more's one credits note is keel-web
131's `FORMAT_CREDITS_NOTE` (`interviewer_screens.FORMAT_CREDITS_NOTE`, read by `format-credits` apart from the state line;
S3 holds no greyed word on any row). No mark moves; `MARKS_VERSION` 22 and corpus REVISION 16 unchanged.

**IM2 knows the staging switch** (spec `094-im2-knows-the-staging-switch`, 2026-10-30; keel-web 132 FR-2). Where the
server serves `recordOnSend: true` (staging's `KEEL_V2_INTERVIEWER_LOCK_RECORD_OPTIONAL`) the lock card's first child is
one switch, *Record {face} at lock · 400 credits* (`data-testid=record-at-lock`, `role=switch`, on by default).
**`INTERVIEWER_MARKS_VERSION` 16**: IM2 reads its label on L1 as the screen's own words beside 091's credits sentence --
once, its one number the served `changePrice`, no currency (`interviewer_marks.LOCK_SWITCH_LABEL`, `price_words_on`; the
detail names `L1 switch`); a second switch or another number faults; with no switch drawn (the local stack, production) IM2
reads as v15. `Corridor.l1()` reads the switch at the lock (`Corridor.lock_switch`: drawn, label, role, on, disabled;
never pressed), and the interviewer leg's first step `_lock_switch` (both profiles) records `record["lock"]` and asserts
at most one switch, a drawn one on, and no `recordOnSend` in the lock body (`lock_flags`). Held by unit tests from
keel-web's source words and static frames of 132's card; no stack sets the variable. FR-1a (journey s006): IM2 reads S3's
one credits note, keel-web 131's *Each person who answers uses 30 credits, whichever way they answer.*
(`interviewer_marks.FORMAT_CREDITS_NOTE`, its one number `interview_charge.INTERVIEW_CREDITS`), as S3's own words; a
second credits line or any other price word still faults. FR-2a (journey s017): the open-link leg reads keel-web 140
(contract 49) -- the card's row names the served face (`arrival_interviewer(minutes, name)`: *Daphne, Keel's interviewer,
asks the questions · about 10 minutes*; 136's words on `interviewer: null`), the intro's who line is the served email
(`arrival_signed_in(email)`) and *not you?* the served absolute `groupUrl`; no press is needed for the greeting. No other
mark moves.

**Three stops of the walk that were the harness's** (spec `096-three-stops-of-the-walk`, 2026-10-30; keel-web 109 FR-3,
keel-cloud 165). After a refused lock `Corridor.edit_idea_lines` waits for the scope's next screen -- the solution's first
question or, in the money-only study, who decides (`vectors_screens.IDEA_SAVE_LANDS`, `/define/solution/q/\d+$` or
`/define/persona$`) -- and returns which (`landed`, `idea_save_landing`). The chain cost step's rate box is held to the
view **as it was before the screen's own save** (`leg_calibrate` passes its before-walk read's `hourlyRate` through
`_hold_the_chain_screen`; `corpus_scenario.cost_fill_rate_faults`: the amount, Keel's note iff `defaulted`, the order),
and the entry's own rate is a second step after the save (`saved_rate_faults`: the amount the entry's, `defaulted:
false`). `lock_refusal` reads 165's *the idea card's decision-maker's how line* as `howDecider`; `LOCK_EDITS` edits each
named line alone (`how` no longer drags `howDecider`). No mark moves. `make unit` 4,003 / 0 / 53 (master `dafb23d`
3,970 / 0 / 53); the paid walk (`make quality-walk ENTRIES=10-palus,08-fresco SCOPES=SOLUTION,COMMERCIAL`) owed after the
merge, on a cloud at 165+.

**The money study's people** (spec `101-the-money-studys-people`, 2026-10-30; keel-cloud 133 FR-4 / 139 / 166, keel-web
145). The screens before a link's first item are `vectors_screens.first_screens` (keel-web `screensOf`'s head): the
screener wherever `Interview.condition` is served, any kind; the idea card on a COMMERCIAL_LINK; the gate; and on money
alone's person link (kind FULL, no gate) the card served as `reveal` with `afterPart` 0, walked before part 3
(`reveal_opens`, `Interview._items`, recorded as the `reveal` screen with its problem line). Nobody is read on money
alone (`vs.read_owed`: no gate, no story). On a B2B entry money alone sends the decision-makers alone
(`vs.study_people`'s `DECIDERS_ONLY_SCOPES`; keel-cloud 133: the register serves COMMERCIAL_B2B only), so `j.people`,
`inputs.json`, the follow-up lines, the interview leg and SC3 read the deciders; `leg_invite` sends through
`not_on_this_study` / `people_to_send`, one step records the PRIMARY people as not on this study, and a kind the register
does not serve is a named fault, never a KeyError. A B2C money study and every other scope send as before. No mark
moves (SC4 still reads `idea` on a B2C money study's FULL link: findings until a scope-marks spec). `make unit` 4,048 /
0 / 53 (master `705c7a5` 4,003 / 0 / 53); the paid walks (`ENTRIES=08-fresco,13-aircaps,17-expanse SCOPES=COMMERCIAL`,
`ENTRIES=10-palus,21-codyco SCOPES=SOLUTION,COMMERCIAL`, `DOOR=host`) owed after the merge.

**The money link's body on a consumer entry** (spec `102-the-money-links-body-on-a-consumer-entry`, 2026-10-30;
keel-cloud 133 FR-4, keel-web 145). `PersonInputs.gate` (`vs.person_inputs`: `serves_gate`) -- off the gate, money
alone's FULL link, the expected body is `{answers}` as on the decision-maker's link: no `recency`, `story` or
`anchorChip` (the file's stay its record, never sent), `ends_on_chip` false, `walks_rungs` true for every inside person,
`_speak_for` None. `vs.not_walked_off_the_gate`: a file gate No has no money answers (`response` refuses it by name,
`NO_ANSWERS_OFF_THE_GATE`) and a person outside the segment meets no screener until the interview serves `condition`
(keel-cloud 166 / keel-web 145; `OUTSIDE_OFF_THE_GATE`); `_answer_one` names either in one finding and walks neither --
every consumer entry has two to five gate Noes (13-aircaps: 17 of 20 answer, `_await_standings` waits its 60 s). Every
gated body and the B2B body unchanged; no mark moves. `quality/decisions.py` lists `condition` (the walk's screener) among
the respondent screens, the stop `083fc9a`'s score files left on master. `make unit` 4,076 / 0 / 53 (master `374694d`
4,047 / 1 / 53); the paid walk (`ENTRIES=13-aircaps SCOPES=COMMERCIAL DOOR=host`) owed after the merge.

**The window is its own sentence** (spec `103-the-window-sentence-in-the-mirror`, 2026-10-30; keel-cloud 168, merged
`9ba42382`, contract 49 unchanged). `vectors_script.sentence` closes the job with its full stop and says the window as a
third sentence, *... they want to {job}. We'll ask about the last {window}.*; with no window (none stored, or money
alone, spec 135) the two sentences as before, byte for byte. Every pin of the old *, counting the last {window}.* moved
with why (168), and `test_read_back_mirror_085` holds the new joins and the window line to `ReadBack.java`.
`_drift_96_guard`'s non-strict money-alone check now asks for no *we'll ask about* (*counting the last* could no longer
be drawn, so it tested nothing). Not moved: the web's muted *Counting the last {window}.* under the card
(`corpus_scenario.py:679`, `test_drifts_95_97_closed.py:150`) -- keel-web 147 drops it, its pins move with it. A project
confirmed before 168 keeps the old sentence in its stored `understands`; the walk and every journey make fresh projects.
`test_founder_walk_076` re-pinned to keel-cloud 166's reworded `Interview.condition` description (master's other
failure). `make unit` 4,077 / 0 / 53 (master `a2c76e0` 4,074 / 2 / 53 against keel-cloud-docs at 168+); no paid walk owed
by this spec.

**Choose picks the founder's own row, by its label** (spec `104-choose-picks-the-founders-own-row`, 2026-10-30; the
re-walk of 21-codyco, 17-expanse and 08-fresco). The corpus's `pickedIndex` indexes the entry's TYPED items; Keel's list
writer may draft rows of its own ahead of them (21-codyco: *Forward unanswered calls to Codyco* before the founder's *Let
an AI answer guests in the hotel's voice*), so off the golden walk `corpus_scenario._choose_label` finds the typed item's
label on the drafted rows, for every `vs.PICKED` dimension, and a label not drafted stops the walk by name
(`VectorsScriptError`, recorded in its own step) -- never row 0, never the old clamp to the last row. One finding per
picked dimension names the rows Keel added (*Adoption friction: Keel added: '...', '...'*), no fault. The golden walk
(`strict`) is unchanged: the typed label and index, no finding. Not foreseen: Keel does not always keep the founder's
labels word for word -- the same 21-codyco bundle's compatibility draft moved *could* to *can*, so that walk now stops at
compatibility (pinned in `tests/test_choose_by_label_104.py`); 13-aircaps adoption friction and 08-fresco purchase
friction were drafted without the founder's picked label too, on 2026-10-30. `make unit` 4,093 / 1 / 53 (master `92c0b75` 4,076 / 1 / 53; the one failure is
`test_credits_at_begin_088`'s price version, keel-cloud 169's VERSION 13, spec 105 FR-2's); the paid re-walk is the
coordinator's.

**The harness reads the frontier tier, price version 13, and screens back-test and probe entries** (spec
`105-the-harness-reads-the-frontier-tier`, 2026-10-30; keel-cloud 169: routing v14, `InferenceCharge.VERSION` 13).
`instructions/models.py` mirrors `ModelRouting.FALLBACK`: a class on a tier a host has no row for stands one rung down
(`frontier` on `standard`, nothing else), model and effort together (`ModelTable.standing_tier`), so on v14 a codex or
copilot frame job is `gpt-5.6-terra` at `medium` and claude's is `claude-opus-5-5` at `medium`; the file is still read
as the file, and S-012's per-job model check follows through `resolve_screen`. `PRICE_VERSION` is 13 in
`harness/interview_charge.py` and both fakes (no row they mirror moved; no corridor sum is mirrored; the gate would be
300). **A screen needle that names a back-test entry or a probe now screens it beside the golden corpus**
(`instructions/screen_entries.py`): `K=08-fresco/PROBLEM_INTERPRET` reads keel-cloud's
`canon/designs/measured-beliefs/backtest/08-fresco.yaml` (the three interpretation screens; no golden expectations, so
nothing else) and `K=169-banking-gaming` reads `probes/169-banking-gaming.yaml` (its two frame screens), only the named
files, hashed before and after; a kind word (`K=frame`), a screen word (`K=PROBLEM_INTERPRET`) and the full eval build
what they built. A probe case is marked on its first turn: NEEDS_INPUT with one question that names the planted term (as
typed or inflected) and offers two readings (an *or*), else a fault -- a COMPLETED statement or card named for keeping or
rewriting the term; the marks sit in each case's `diff.json` and the scorecard's `probes`, the extras in its
`screen_entries` (back-test apart from probes), and move no marks row. `make unit` 4,143 / 0 / 53 (master
`8221cf8` 4,093 / 1 / 53; the one failure, the price version, cleared); the screens themselves are the coordinator's,
paid, on the founder's word (`specs/105-.../tasks.md` lists the seven commands).

**The harness reads the founder's own words as never jargon** (spec `107-the-harness-reads-the-founders-own-words`,
2026-10-30; keel-cloud 175). `instructions/corpus.py` `founder_texts(entry, audience_words)` mirrors
`VectorCorridor.founderTexts()` (the four typed context fields, the problem seed, the solution seed, the audience words;
never Keel's interpretations) and `typed_in` mirrors `Vocabulary.typedIn` (whole, case aside, a hyphen joins, no
stemming). J1: `vectors_script.expected_j1` leaves out every typed word, so 05-paidly -- whose own seed says *A platform
that ...* -- owes no *platform* note and the golden walk's strict J1 check expects none. M5: `m5_faults(...,
founder_texts=...)` skips a typed word (the parenthesis and design-note rules still read the line alone), `plain_line`
never moves one, and a `LOCK_PLAIN_WORDS` row fires only where no M5 word it carries is typed (16-pairio's name-list
rows carry none and stand); `scope_marks.sentence_faults` (SC4) the same over the record's `founder_texts`.
`test_after_131`'s refusals of founder-typed words are re-pinned on seeds without them (the words Keel's); fewer
`lock_refused` findings on a back-test walk are the point, not a regression. Not foreseen: 105's `8147930` tracked a
`.venv` symlink that replaced the main checkout's venv on its fast-forward; 107 untracks it (`.gitignore` reads `.venv`)
and the main checkout needs `make venv`. `make unit` 4,166 / 0 / 53 (master `a0ddf77` 4,143 / 0 / 53); the
coordinator's `make eval K=s005` is the acceptance.

**A reworded founder row is picked by its nearest label and named as a drift** (spec
`108-a-reworded-row-is-a-finding-not-a-stop`, 2026-10-30; keel-cloud-docs 177 written for the product's half). Off the
golden walk, where no drafted row equals the founder's typed label, `corpus_scenario._choose_label` picks the one row
`nearest_rows` finds in the nearest tier that has any -- the same words once case, punctuation, a possessive, *-s / -ed
/ -ing* and *could / can / would / will* are folded; else a row carrying every content word of the typed label; else one
whose content words are all the typed label's, at least half (13-aircaps's *Pair the glasses to their phone* for *Wear
the glasses, paired to the phone* needs this third tier: the spec's two do not reach it) -- never another typed row, never
one whose negations differ; it writes **DRIFT: Keel reworded the founder's row '{typed}' as '{drafted}' (spec 081)** into
`findings` and walks on. None near, or more than one, is 104's stop by name; where none is, *{Dimension}: Keel left out:
'...'* is written beside 104's *Keel added* (08-fresco's *A trial on one live job*). `runs/DRIFT.md` #101 files the three
cases of the day as keel-cloud's. Strict is unchanged. `make unit` 4,186 / 1 / 53 (master `554bb03` 4,166 / 0 / 53; the one failure is
`test_open_link_092`'s `group-link` pin against keel-web 142, merged during the build -- eval 098's, not built).

**The harness reads a group's url off the section's `data-url`** (spec `098-the-group-url-off-data-url`, 2026-10-30;
keel-web 142). keel-web no longer draws the shortened `group-link` under a group's name on Sent's *By group*; the url
(the whole served `/i/<token>`) stays on the `sent-group` section's root as `data-url`, open or closed. So
`interviews_screens.GROUP_LINK` is gone, `Interviews.groups()` reads `"url"` off `data-url` and keeps no `"link"` key,
and `test_open_link_092`'s GroupSection pins read `data-url=` (master's one failure, cleared), with two tests beside it:
keel-web draws no `group-link` and keeps `data-url` on the root, and a closed section's url is read. Send more's *Link
made* (`GROUP_LINK_MADE`) and every other S-017 read are unchanged. `make unit` 4,186 / 3 / 53 (master `075b9e1` fails
the same three plus the 092 pin against keel-cloud-docs `8c53497f`: keel-cloud 170, price version 14 and *I can't
recall*, merged during the build -- eval 110's, not built); `make eval K=s017` is the coordinator's acceptance.

**The harness reads keel-cloud 170: price version 14, the gate's No, the chips, the cost frame, the screen** (spec
`110-the-harness-reads-the-lock-jobs-frontier-tier`, 2026-10-30; keel-cloud-docs `8c53497f`). `PRICE_VERSION` 14 in the
mirror and both fakes (`RESPONDENT_QUESTIONS` 70, the lock's job on the frontier tier). The gate's No: the attempt's *I
didn't get to* is retired, so `corpus_scenario.gate_no_faults` wants the served want's *I didn't* or the page's own
*No*, and a served retired label is a fault; `interviewer_fake.story_escape` says the two chips as served, in order.
S6 already read the registry: master's two spoken failures were keel-cloud's `build/spoken-corpus.txt` written before
170 (*I don't know* against the registry's *I can't recall*), skipped by name (`fx.skip_a_spoken_record_before_170`)
and proved clean with the one moved line -- the coordinator reruns `SpokenGuidelinesCorpusTest`. `wording.gate()` and
the Frequency frames frame through `subject_led` (`WindowFrame.subjectLed`, *any* / *some* since 170). The stranger's
cost item had no mirror: `harness/loss_line.py` ports `LossLine` and `vectors_script.cost_question` /
`stranger_cost_label` / `value_box_answer_line` / `cost_item` port `CommercialChain`, held to keel-cloud's seventeen
worked cases and the Palus, Expanse and Codyco lines; a served value box's chip words (*None*, *I can't recall*) are a
screen fault and a cost item that parts from the mirror a finding. The screen reader: back-test entries gain
`<id>/RESPONDENT_PART1`, a probe may carry `job_context` (170's `170-judgement-verb`, marked by
`respondent_probe_mark`: COMPLETED, part 1, no verdict word, the object kept), `build_respondent` hands `problem` and
`condition` as `ScreenContextBuilder` does (never before), and an extra is never scored. `make unit` 4,238 / 0 / 56
(master `20ac3e8` 4,186 / 3 / 53); the 170 screens are the coordinator's, paid, on the founder's word.

**The harness's M5 mirror lets the parenthesis, list and design note yield to the seed** (spec
`111-the-harness-mirrors-m5s-other-rules`, 2026-10-30; keel-cloud 176, keel-cloud-docs `2edd98bf`). `instructions/corpus.py`
`m5_faults(..., founder_texts=...)` reads every parenthesis of a line and skips one whose every name (`names_of`: commas,
*or* / *and*) is `typed_in` the founder's texts -- Codyco's *(OPERA Cloud, Sihot, Apaleo)* -- and skips a design note
whose phrase to its clause's end (`to_clause_end`) is typed (Karsa's *no jargon*, Careforce's *without an integration
project*; a lone *use* never); the mirror still carries no list rule. `plain_line` keeps a typed parenthesis, list or
note, and `_row_fires` stands 16-pairio's three list rows down on its own *SAP, Maximo or SharePoint* (its *CMMS* / *ERP*
fire). The reveal said aloud: `instructions/spoken.py` `reveal_aloud` ports `RevealWords.aloud` (a parenthesis of names
*, such as A, B or C,*; past `SPOKEN_NAMES_MAX` = `MAX_OPTIONS` = 5, *A, B and others*), read by the fake's SOLUTION
mirror (`reveal_said`, `idea_passage`, the problem sentence in `solution_opening`), IM4 and the quality readers' reveal
screen; the written card keeps the founder's punctuation. 107's Codyco pin is `["design note"]` only and Pairio's fires
`["CMMS", "ERP"]`; five `test_after_131` walks re-pinned with why. Fewer `lock_refused` findings (Codyco, Pairio,
Careforce) are the spec working. `make unit` 4,255 / 1 / 56 (master `6fd5c7f` 4,238 / 0 / 56); the one failure is
`test_interviewer_screens`' `ai-mic-on` pin against keel-web 143 (`31b7a13`, merged during the build), not this spec's.

**The interviewer marks read the ear's states** (spec `099-the-marks-read-writing-down`, 2026-10-30; keel-web 143,
keel-web `1d83a28`). The AI sheet's heard line carries `data-heard` (`listening | hearing | writing | words | nothing`):
`FLOW_TIMELINE` samples it on every change with the status (`window.__keelHeard()`, `Player.heard_lines()`) and the
stranger's walk keeps it on `hear_out.heard_lines`; `interviewer_marks.heard_windows` cuts it into recorded windows, and
IM19 owes at least one read and, in every one, *Writing down what you said…* (`HEARD_WRITING_DOWN`; `WRITING_DOWN`
stays the status line's *Writing it down…*) between the pause and the words, never *Heard so far: nothing yet* there --
`nothing` only after an empty transcript. IM17: `Player.mic_test` reads *Test your mic*'s wave (`ai-mic-level` holding
`ai-mic-wave`, five bars, no `.aiv__level`) and, with the seam's stop held (`__holdStop` / `__releaseStop`), the
`writing` block (`ai-mic-writing`, `ai-mic-writing-line`, *Say hello* kept, Start disabled) before *Heard: hello*.
`INTERVIEWER_MARKS_VERSION` 16 -> 17. The selector pin accepts a test id built as an expression or a `testId` prop.
`make unit` 4,294 / 0 / 56 (master `cd03a7e` 4,255 / 1 / 56); `make eval K=s005` at keel-web 143 and the paid s012
re-run are the coordinator's and the founder's.
Spec 170 (keel-web 266, 2026-11-25): the entry screen passes on sound -- *Test your mic* -> the wave and *Say anything.*
(`ai-mic-say`) -> *Your mic works.* (`ai-mic-heard`) -> **Begin** (`ai-start`); no writing state, no *Heard: hello*, the
held stop no longer used by `mic_test`; IM17 v19 reads that; 256's words on a screen are a DRIFT capture note
(`interviewer_screens.entry_drift`, `film_strangers.entry_faults`).
Spec 172 (keel-web 274, 2026-11-26): the story and a follow-up are long windows -- a pause never closes them; the walk's
strangers say the story in two parts across a pause under 8 s and end on *That's it.* (`Player.say_story`), the close
read as *Got it. Thank you.* (`ai-story-got-it`, `Player.long_close`), never the short answers' hold; IM22 v20 reads that.
Spec 174 (keel-cloud 287, keel-web 283, 2026-11-28): the stranger's conversation -- the one opening on every route
(`interviewer_fake.opening`, `spoken_opening`), the mark *Keel · AI research assistant*, the story prompt's *Tell me how
you did it, what got in your way, and what it cost you.*; on a player that draws the record control every free answer
is closed by the stop after `ai-record[data-sound]` (`Player.press_stop`, pressed by `Player.say` after a final), the
story's follow-ups (`Transcript.storyFollowUps`, `Player.transcripts`) answered one window each (`story_follow_ups`) and
held to 287's plan (`interviewer_fake.story_follow_up_faults`); the film has no *Begin* and goes on by itself
(`watch_film`); the dry run serves none; IM22 v21 reads the stop. A player with no `ai-stop` walks as before.
Spec 175 (keel-cloud 288, contract 99, 2026-11-28): registry 9 -- Commitment retired (`registry.is_288`, 3 / 3 / 5;
its card gone from `quality/readers/dimensions.md`, Buyer and payer at 9 words), the corpus read through it on a
registry at 9 (`corpus.through_288_on`, `SPEC_288_COMMERCIAL`; a registry before 9 as before); the six beats (the
moment asked on beat 2, `story_screens.moment_answer`, the other tasks beat 6); the links' *has been talking to* lines
and the money link's own opening, plate and count (`solution_surfaces.money_link_faults`); the title alone where the page
draws one box (`vectors_script.role_from_title`), the Commitment step not walked, `purchase-steps` read
(`corpus_scenario._read_purchase_steps`). DRIFT #156-#161.
Spec 176 (keel-cloud 292 / keel-web 291, contract 103, 2026-11-29): the No-sayer walked -- every `transcribe` read with
its `window` and held to 292's rule (`interviewer_fake.WINDOWS`, `window_faults`; `three_views_strangers.window_checks` on
every orb and face walk; the harness's own dry-run and recorded-link transcribes say it), the answers block
(`three_surfaces.follow_ups_of`, `answers_block_faults`, `timeline_faults`, `cap_faults`, `insights_quotes_faults`), the
founder's popup read on keel-web 291's selectors (`three_views.founder_popup`), a why's rung read by its phrase
(`three_surfaces.rung_of_why`; keel-cloud 293 fills the line), `make e2e-176` (the payroll problem on the wire, the two
walks of 292, `runs/176/<cloud>-<web>/report.md` naming `MAX_FOLLOW_UPS` = 2); `three_views.CONTRACT` 103. DRIFT
#162-#166.
Spec 177 (keel-cloud 293, registry 10, contract 104, 2026-11-29): the follow-ups say the answer back -- the ladder of record
`interviewer_fake.LADDER_293` with its `FALLBACKS`, `FORMS`, `ALSO_293` and `compose` / `sense` (keel-cloud 293's
`FollowUpComposer`; the pre-293 `LADDER` kept as the back-test walk's table, #167), `spoken.follow_up_lines`, the
solution whys by phrase (`solution_surfaces.why_matches`, #168), section 7 on the nine cards (`CARDS_SHA256` 479c10ae;
the cloud's copy owes the 162 / 175 re-vendor, #170 a), and **the judge of every follow-up heard** -- `make
follow-ups-judge` (`evals/e2e_177_follow_ups.py`, `harness/follow_ups.py`): the three stages told on the wire over
the payroll entry and 03-lullaby, nine people against on every rung, one paid call (Sonnet 5.5 at medium,
`quality/readers.toml` `[follow_ups_judge]`, about $1 -- **named among the LLM places above, argued as the rule
asks**) marking each line on the founder's four rules; the sheet
`runs/<stamp>-follow-ups-judge/follow-ups-judge.md` and `specs/177-the-follow-ups-judged/judge-sheet.md`; a fail is
a defect of keel-cloud 293 (#169); the run of record (28 heard, 18 pass, 10 fail, $0.0351) is #171. DRIFT #167-#171.

**The context walker turns two pages** (spec `097-the-context-walker-turns-two-pages`, 2026-10-30; keel-web 141,
keel-web `1d83a28`). Where a gate is served step 1 is two screens on one route: `Corridor.context` types the four fields
on 1 of 2, presses *Continue* (`context-continue`), waits for 2 of 2 at `define/context/window` (`context-window-page`),
reads it as drawn and shoots it (`context-window`), picks the entry's window -- the chip whose words are the window's,
else the count and the unit -- and presses *Save and continue* (`context-save`); `Corridor.window_page` keeps what was
drawn and how it was picked, and the leg's `window_page_faults` owes *2 of 2* with nothing pre-filled and the entry's
window after the pick. Money alone keeps the one screen. `window_drawn` tests *Continue*; the 113 tracker is installed
on 1 of 2 so one `form` row spans both screens (`fields_screen`, `window_screen`). `context_confirmed` presses
*Continue* after Edit and reads the saved window on 2 of 2. The back-test's founder screens and the readers' kinds gain
`context-window`; no mark or rubric read the form, so no version moved. `make unit` 4,327 / 0 / 56 (master `1fdad29`
4,294 / 0 / 56); `make eval K=s005 / s015 / s016` at keel-web 141 are the coordinator's.

**The harness reads the adoption steps** (spec `112-the-harness-reads-the-adoption-steps`, 2026-10-30; keel-cloud 171,
keel-cloud-docs `f4ca175f`). Adoption friction's stranger frame is the cloud's *To use {name}, you'd {step}. Would you
do that, or not?* (*To use it, ...*): `spoken.step` ports `SpokenCap.step` (the clause in base form after *you'd*),
`spoken.adoption_friction` the lock's give-way (whole, without a comma phrase, a question's step; named, then *it*) and
the *it* swap where the founder's row does not name the idea; `K2` measures the whole step in the unnamed frame
(`AskedRules.framed`, so an 11-word clause is 21 and a fault) and the asked job is handed that frame;
`vectors_script.adoption_statement` is the served stem, giving way to the founder's row in the same frame. Keel's one
suggested Adoption friction step is admitted by `L5` with its `suggested_why` (a missing why faults), outside `L1`'s 1
to 4; the walk names it off the `suggested` flag (*Keel suggested: '...' -- why*) and Choose never lands on it unless
the entry picked it. A named back-test entry is now screened on the founder-lists redraft of every list it typed,
handed its typed Answer (`answers` was always `{}`), `<id>/CALIBRATION_<VECTOR>/<DIMENSION>`; Adoption friction's is
marked by 171 (the founder's efforts first and as typed, at most one suggested row, last, with a why, no brand in any
`asked`). **`MARKS_VERSION` 24** (calls 129-130; no v24 run of record until `WHY=marks:24`, the founder's word only):
the corpus did not move, so five golden adoption faces are now `K2`s and `spoken_form` reads 104 of 109 at zero spend.
`make unit` 4,383 / 0 / 56 (master `0ee35ef` 4,327 / 0 / 56); the paid 171 screens are the founder's.

**The money link is screened** (spec `100-the-money-link-is-screened`, 2026-10-30; keel-cloud 166, keel-web 145 -- built
before 145 merged, on its branch's ids). A money-only consumer study's person link (FULL, no gate) serves the WHICH
PEOPLE screener as a top-level `Interview.condition` before the reveal: `vectors_script.chip_from` / `money_condition`
mirror code's chip (part 3 is code's at the lock), `vectors_screens.screener_of` is keel-web's `conditionOf` (the gate's
chip where a gate is served, else the link's own), and `_answer_one` reads it wherever served -- its 067 FR-6 fallback
read `gate.condition` alone and would have walked an outside person inside. S-016 gains `test_s016_money_only_consumer`
(`scope_journey.consumer_money_entry`: Countly on its own persona under COMMERCIAL, its ten inside and `OUTSIDE_PERSON`
outside; `leg_money_screener`), and every scoped reading first holds anyone walked outside counted apart
(`corpus_scenario.hold_outside_apart`: `outsideSegment`, `people.answered`, the People row, the Pilot tile's served
`notCounted` -- keel-web draws none -- and Sent's `OUTSIDE_SEGMENT_MARK`). **`SCOPE_MARKS_VERSION` 3**: SC8 *the money
link screens*, and SC4 reads the FULL link's `reveal` (it read `idea`, which only the decision-maker's link serves).
Beside it, **spec 112's addendum (keel-cloud 172)**: Current solution's escape is read off the SERVED item
(`spoken.handed_off_of`; *I can't recall*, said *Or say you can't recall.*, where the list's `handed_off` call was false,
*Someone else did it* otherwise and with nothing served) and the walk sends the code served
(`vectors_script.served_escape_picks`). `make unit` 4,480 / 1 / 56 (master `88c603d` 4,383 / 0 / 56): the one failure is
keel-cloud 173's (`ScaleFour.FRAME` moved, `test_controls_089`), merged into keel-cloud-docs mid-build, not this spec's;
`make eval K=s016` / `K=s006` on keel-web 145 are the coordinator's.

**The harness reads the advantage belief** (spec `113-the-harness-reads-the-advantage-belief`, 2026-10-30; keel-cloud
173, keel-cloud-docs `1acc3791`). Relative advantage's belief is *For most, their last {occasion} would have gone better
with it: {value}.* (`corpus.advantage_belief`: the first benefit whole, its capital and a typed full stop dropped; *the
last time* with no noun), its drift clause *you said it would have gone better: {benefit} · ...*; corpus revision 19
keeps 152's words and is never rewritten -- the journeys hold the wire to it read through **one rule**,
`corpus.spec173_reads` (`engine_belief`; the cloud's `VectorCorpusFixture.spec173Reads`). The stranger's question is
`vectors_script.benefit_question`: *Would {idea} have made your last {occasion} go better for you, or not?*, past 20
words *Would it have made your last {occasion} ...* (the occasion never dropped); an item stored before 173 is read in
159's frame (`served_benefit_question`, `benefit_frame_of`; the gallery's Fresco run stays). The registry slice says 173's
words, and a named back-test entry's Relative advantage redraft is marked by 173 (`screen_entries.benefits_mark`: one
row per typed benefit, as typed, never split, none added; `K=10-palus/CALIBRATION_SOLUTION/RELATIVE_ADVANTAGE` expects
the one row *Higher yield without hiring for treasury*). `MARKS_VERSION` 24 stands. `make unit` 4,543 / 0 / 56 (master
`ffbddfe` 4,480 / 1 / 56, the one failure 173's `ScaleFour.FRAME`, fixed); the paid 173 screen is the coordinator's.

**The gallery holds three studies per example, with seven people** (spec `106-the-gallery-holds-three-studies-per-example`,
2026-10-30; the founder: *"reduce it to three toggles -- problem, solution and commercial ... instead of twenty, seven
agents answer it"*; keel-web 151 draws it). `evals/gallery.py` exports each entry's three studies of one cycle --
`problem` / `solution` / `money` (PROBLEM, SOLUTION, COMMERCIAL) -- under `OUT/<slug>/<study>/` (the 060 file set,
`interview.json`, `manifest.json`); the index row's top-level fields are the problem study's (`scope` PROBLEM) and
`studies: {problem, solution, money}` carries each study's `decision`, `howSure`, `pilot`, `price`, `answered` and
`invited`. An entry lacking a study, given one twice, or a run of another scope is refused by name and nothing is written
for it (`three_studies`); 079's `--scope-order` / `one_per_entry` are retired. The disclaimer says the study's own people
in words (`people_words`: *seven people answered, all simulated*), never twenty. **The gate is the gallery's own last
score** (FR-3; **retired by spec 129**, an information line since): `--scores` refuses a study with no score file or a flagged screen; the cycle's score_pct below the last
accepted one (the newest `runs/gallery/provenance-*.json` recording `accepted`) refused the export, nothing written;
equal or above passes whatever the 90% bar says, the first passes, `--bar` is optional. `make quality-accept` holds that
gate before it cuts the baseline and calls `gallery.promote` with the scores alone. Provenance is `{exportedAt,
accepted, examples: [{slug, entry, cycle, studies: {study: {scope, run, cloud, web}}, renamed}]}`; keel-web's
`cover.jpg` and the row's `title`, `image`, `tests` are kept. The walk sends seven people a study (`quality/cycle.toml`
`people = 7`, `make quality-walk PEOPLE=`, `make backtest PEOPLE=` = `KEEL_BACKTEST_PEOPLE`, `Entry.people_cap`):
`vectors_script.study_people` keeps the first seven on the person's own link in corpus order, the decision-makers whole
(eight on 08-fresco, 10-palus, 21-codyco; seven on 17-expanse). No mark moves. `make unit` 4,582 / 0 / 56 (master `9f06e2f`
4,543 / 0 / 56); cycle 4's walk and `make quality-accept` are the founder's word (read through 106's gate, cycle 3
would have published Fresco alone: tasks.md).

**The gallery admits an entry on its mean** (spec `127-the-gallery-admits-an-entry-on-its-mean`, 2026-11-01; the
founder: *"If it's above 84%, we can accept it ... let it be the entry mean rather than a single project"*). `quality/cycle.toml`
`[gallery] entry_mean_pct = 80.0` (84.0 on 2026-11-01, 80.0 from 2026-11-02 on the founder's word) (checked by `cycle.load_config`; `gallery.entry_mean_line()` for `make gallery`,
`--entry-mean` / `ENTRY_MEAN=` for one export). With `--scores`, `gallery.entry_gate` admits an entry whose three
studies each have a score file when the mean of their three `score_pct` (exact, in decimals) is at or above the line,
and refuses the rest by name, *10-palus 83.0 < 84.0*; a flagged screen no longer refuses (`score_gate(refuse_flagged=)`
off by default), a missing score file still does. **FR-5, the gallery grows by new entries only** (the founder's
standing rule, 2026-11-01; it supersedes 106's *left out of the index*): an export rewrites only the slugs it builds --
every row already in `index.json` stays whole and in its place, its folder untouched (a refused entry's older example
with them; a slug with none stays absent), a rewritten slug replaced in place, a new one appended. The provenance's
example rows gain `studies[<study>].score_pct`, `mean` and `flagged: [{study, screen, criterion, n, audience}]`,
`accepted` gains `entry_mean_pct`, the file `kept`; `promote` says *N entries accepted on a mean of at least 84.0, M
refused (names and means)*. Spec 106 FR-3's cycle gate (retired by spec 129), the baseline cut, `[bar]` and the weak rule are unchanged. On
cycle 7's score files: Expanse 86.9 accepted; Fresco 83.9, AirCaps 83.3, Palus 83.0, Codyco 83.9 refused.

**One gate: the entry's line, and the referee follows keel-web 162-164 and keel-cloud 200 / 202** (spec
`129-one-gate-the-entrys-line`, 2026-11-03; the founder 2026-11-02: *"if it passes 80 threshold, promote it to
staging"*). **FR-1..FR-3**: the entry's line (127 FR-1, `[gallery] entry_mean_pct` 80.0) is the only gate of `make
quality-accept` / `make gallery --scores`; 106 FR-3's cycle gate is retired (`gallery.gate` gone): `promote` says
`gallery.against_last` -- *the cycle: 84.5% against 84.8% last time (cycle ..., provenance-....json) -- information,
never a refusal* -- and the acceptance cuts the baseline with no gate before it; the provenance still records
`accepted.score_pct`, informational (`last_accepted`), so a record of fewer entries (Code Four alone) sets no bar.
**The mirrors** (one commit each): keel-web 164 -- `CARD_JS` reads the legend chip by chip (joined with *·*), the
median's word apart from the tick row (`midwords`, the drawing's words without it and without the strips), the strip's
own line (`bar-strip-people`); `STAGE_JS` the kicker by `stage-kicker`; `READ_JS` an option's `.fmt__name` and
`.fmt__d` apart (*name -- line*); the walker presses `duration-unsure` (a button, `aria-pressed`; *not drawn, default
typed* the fallback); `said_faults` holds Purchase friction's Choose bar in the card's framing
(`vs_screens.purchase_friction_choose_bar`: *under your time*, *under {time}*, *quick or not needed*) and a single
question's intro naming the escape only where the chip is drawn. keel-web 162 -- the window page's question *How far
back should {actor_plural} look for {occasion clause}?* (`window_page_faults`), the market question, placeholder and
hint (`vs_screens`; S-001). keel-web 163's amendments -- *no Share* counts `share` + `tab-share`; `share-line` and the
stepper read nowhere (`sharing.RETIRED`). keel-cloud 202 -- the gate's occasion clause cut by its trailing phrases past
the spoken cap (`vs.fitted`, `possessive_time`; Careforce *did you have to call the day's list of patients?*); the
readers told the tally counts beliefs. keel-cloud 200 -- the named follow-up wordings (`interviewer_fake.NAMED` /
`ALSO_NAMED`, Importance by the count of picks, its clip count-free), `ShortName.fault` restated
(`harness/short_names.py`), the scripted writer's hidden short names on the drafts and faced ASKED rows and a
face-less ASKED job for the founder's typed Importance rows, today's wording where a row has none (a back-test's
model-written names read by `named_pattern`, no finding), `L29` / `K9` in `backtest.LOCK_NOTES`. **`RUBRIC_VERSION` 4**:
the respondent-reader's R2 on a follow-up screen alone reads whether the reference back is said as the persona would
say it (RUBRIC.md's `prompt-f` line); version-3 files (cycles 4-8) are set aside, never compared; the next walk of the
fourteen is the first at 4. `MARKS_VERSION` stands.

**The lock walk picks Yes or No on the pilot screen** (spec `114-the-lock-walk-picks-the-pilot`, 2026-10-31; keel-web 146
FR-2 made the pilot screen a pick, so a plain *Continue* there is disabled). `Corridor.word_pilot_and_lock(pilot_yes=,
step=)` reads the screen as it opens (`_pilot_opened`: the quoted *Your first step: {step}* where the money is in scope,
the `pilot-yes` / `pilot-no` radio cards both `aria-checked="false"`, `before-continue` *Continue* and disabled, no text
box, no checkbox), shoots `ready-pilot`, then `_pilot_pick` taps *Yes, ask them* (`vectors_script.founder_pilot`: Yes on
every entry, since no entry records a founder opt-out) or *No pilot*, keeps the `PUT /word` it sent and presses
*Continue · Yes* / *Continue · No*. `corpus_scenario.pilot_pick_faults` holds all of it in `leg_lock`, with the PUT
asserted on *No* only (`pilotEnabled: false`) and the step held to the stored Commitment step (`commitment_step`, 146's
`commitmentStep`). The back-test's `ready-pilot` founder answer is `{pilot: {step, picked}, pressed}`. **The window line
(FR-2):** keel-web 147 merged during the build (web `d6dc5a9`), so `WEB_147_BUILT = True`: the context card owes no
*Counting the last ...* line under a sentence ending *We'll ask about the last ...* (`vs.read_back_says_window`, 147's
regex), and the line on an old sentence (`window_line_owed` / `window_line_faults`; `KEEL_WEB_147=0` restores the old
pin). Money alone's no-line guard stands either way. `make unit` 4,604 passed / 6 failed / 5 errors / 54 skipped
(+31 tests, all `tests/test_lock_walk_pilot_114.py`). The 11 are keel-cloud-docs 174's (the registry's Purchase friction
escape `cant_tell` against the corpus's `cant_recall`), the same on master, not this spec's.

**The harness reads keel-cloud 174's seven template and frame rules** (spec `115-the-harness-reads-the-seven-templates`,
2026-10-31; keel-cloud-docs `e68c0de4`). **FR-0 first**: 174 gave Purchase friction the escape `cant_tell`; revision 19
records `cant_recall` there (19 entries, Transload's one chip) and is never rewritten -- the reader reads it through
**one rule**, `corpus.spec174_escape` (`recorded_escape_is` holds rules R and A; a registry before 174 still reads its
own `cant_recall`), the walk reads its chip through it and `vectors_script.served_escape_picks` sends the code served
(172's pattern, named where a build before 174 serves `CANT_RECALL`). The slice says 174's words (Frequency's *a typical
{actor}*, the Importance / Compatibility / Purchase friction templates, the escape, Commitment's
`belief_template_decider`, held to one `{value}`); `corpus.spec174_reads` is `VectorCorpusFixture.spec174Reads` after
173's rule (*In most cases the {role} would {step} now.* where someone else decides, Importance's two sentences, *For
most {actor_plural}, ...*, *... can slow or stop the purchase.*) and `engine_belief` reads every row through it -- the
Keel-will-test box, the review rows and Importance's own list saved again; the box counts *have {n} things that are
hard*. A fact is served the registry's four (`spoken.FACT_ANSWERS`; 128's `FACT_ANSWERS_128` on stored items) and said
back by its condition (`spoken.is_fact`, `ItemFrames.fact`): *You said only with help or approval: {fact}.* Frequency
keeps its unit (`window_first`: *in how many* weeks and months, a two-word unit said short; `frequency_held` never drops
it) and the voice says *Say a number from 1 to N.* past five (`spoken.count_answer_line`); Adoption friction's *Only
if* yes is said back *... What would have to happen for that to be true?* (`interviewer_fake.only_if_said_back`, read by
`follow_up_question`). The gallery's Fresco run stays in its recorded frame. `MARKS_VERSION` 24 stands. `make unit`
4,682 passed / 0 failed / 0 errors / 63 skipped (master `6549dfb` 4,604 / 6 / 5 / 54, the eleven 174's; +76, all
`tests/test_seven_templates_115.py`) against keel-cloud-docs `ab5b15ef` (177 merged) and keel-web `7ac4d71` (148);
keel-cloud-docs' checkout has a fresh spoken record and no `build/brief-facts`, so the record's tests skip by name
(`v9_fixtures.skip_without_brief_facts`) -- with both files, `test_the_corpus_record_keeps_every_rule_...` fails on spec
112's five Adoption `K2`s (104 of 109), not 174's (tasks.md).

**After everyone has answered, the reader judges the stage page and the Insights screen** (spec
`109-the-reader-judges-the-stage-page-and-insights`, 2026-10-31; the founder: *"after everyone has answered, go back to
the problem screen and the insight screen, per project, and ask: does it make sense?"*). **The answers leg** (FR-1):
`Backtest.after`, once the THEMES jobs have settled and before the export, runs `backtest.answers_leg` -- per stage of
the study's scope `/p/{id}/s/{STAGE}` shot `founder-after-NN-stage.png`, every card that opens pressed and shot
`founder-after-NN-dimension-<key>.png` with the chart's own words (`STAGE_JS`, `CARD_JS`: title, verdict, the count,
the bar line, the chart's kind and words, the people), then `/p/{id}#insights` shot once and once more per fold pressed
(`insights-more`; `insights-open` is an example drawer's link, never a fold) -- nothing else; never raises. The bundle
carries `after_screens` (kinds `stage`, `dimension`, `insights-screen`; the folds nested) and `answers_leg`. **The
rubric is at `RUBRIC_VERSION` 3** (FR-2): §B (`quality/RUBRIC.md`'s `prompt-b` part) -- B1 I know the answer and why, B2
the chart reads at a glance, B3 about my belief in my words, B4 I know what to do next, B5 nothing misleads on the stage
page and each card; B1, B3, B4, B5 and B6 teaches me something I did not type on the Insights screen -- read by the
founder-reader (`readers.after_screens`, `checked_beliefs`, `readers/founder.md`'s `after` / `after-insights`), a §B
score `b1`..`b6` with no R (`AFTER_SCORE_KEYS`), B1 0 out of place, B2 or B5 0 looks stupid, folded into the founder's
`score_pct` with `after_pct` beside. Version 2 is set aside, never refused and never compared: cycles 1-3 stay of
record, cycle 4 is the first at 3 (a previous cycle at another version is named and not compared; the committed
`TABLE.md` stays cycle 3's until cycle 4 rebuilds it; the `read` mark kind reads *not measured* until then). `TABLE.md`
rows per (scope, kind, dimension) under the three kinds (`table.AFTER_FIX`: the stage page's and chart's words and
keel-cloud's BriefFacts / verdict lines; themes.md and the Insights tab); `decisions.FOUNDER_SCREENS` gains the three;
`quality/CYCLE.md` says the cost (about 4 to 6 more screens a study, +40% of its reading). The stage page draws no test
id: the leg reads the golden journeys' classes and tasks.md lists six ids keel-web owes. Re-pinned in its own commit:
`test_instruction_spoken.py::test_the_corpus_record_keeps_every_rule_...` names spec 112's five Adoption `K2`s (104 of
109). `MARKS_VERSION` 24 stands. `make unit` 4,718 passed / 0 failed / 0 errors / 53 skipped (+26 tests, `tests/test_after_answers_109.py`; master
`5d6963c` read 4,691 / 1 / 0 / 53 against the fresh keel-cloud-docs `build/`, the one red the re-pin) against
keel-cloud-docs `ab5b15ef` and keel-web `7a3105f`; the acceptance
walk (one back-test, about $0.50) is the coordinator's.

**The walk reads keel-web 149's Choose and 150's two boxes** (spec `116-the-walk-reads-the-reworded-founder-screens`,
2026-10-31). **Choose (FR-1, 149 merged)**: Buyer and payer's title is *Which one do you want to test?*
(`vs_screens.BUYER_PAYER_CHOOSE_PROMPT`) and its radios draw the roles first and *Nobody else* LAST, so a position in
`seen["options"]` is no longer the served `pickedIndex`: `list_choose` picks by label (104) and records `drawn_index`
and `served_index` -- the `pickedIndex` of the `PUT calibration/{vector}` the press sent (`writes`) -- with the recall
line (`choose-recall`) and the belief under each radio (`choose-belief`); `corpus_scenario.choose_faults` holds the
served index to the drafted row the label was found at (`_choose_label`), the title, Nobody else last, the recall's
roles, one belief a row and the bar's case (`vs_screens.buyer_payer_bar`: *the one you pick* before a pick, the role
in a sentence, *nobody else*). **The two boxes (FR-2, 150 NOT merged at the build's end; ids read from its branch
`34740c1`)**: where `answer-how` is drawn `list_answer` types the corpus Answer as 150 splits a stored one
(`split_answer`, the first full stop; today every corpus Answer has none, so the first box takes it whole), reads both
back and keeps the `POST calibration/{vector}/draft`; `answer_boxes_faults` holds its one text (`join_answer`), the
heading and the question *How do {actor_plural} {job} today?*. One `leg_calibrate` step asserts both; the `answer`
screen of record carries both boxes' text and the `choose` one the label, where it was drawn and the served index. No
old title or bar pin existed to move (tasks.md). `make unit` 4,741 passed / 0 failed / 0 errors / 53 skipped (+23,
`tests/test_reworded_founder_screens_116.py`; master `f893808` 4,718 / 0 / 0 / 53) against keel-cloud-docs `ab5b15ef`
and keel-web `7a3105f`.

**S-003 and S-010 on the remote profile** (spec `095-every-door-and-two-founders-on-the-remote-profile`, 2026-10-31).
**FR-1**: S-003 signs in as `remote.identity_to_sign_in_as(stack, <cell · every-door · day>, fallback=founder_one)` and
S-010 as two founders it registers on remote (labels *two-founders A* / *B*, names `founder_name(builtin)`: the
built-in's first word, the day and the cell, so the greeting's word and the participant page's name still tell them
apart); the built-ins with no I/O on the local profiles, as before. The other browser-path callers of the built-ins
(S-001, S-002, S-004, S-008, S-009, S-011, `curated_proof_run`, `Auth.log_in`) are listed in tasks.md, not moved.
**FR-2**: `Auth.sign_in` (so `sign_in_with_code` and `sign_up`) reads the issuer's base off the URL the stub's picker is
served at (`{issuer}/authorize`, i.e. `config.oidc_base_url`; `Auth` carries no config) and treats a final URL under it
as a refusal: `signed_in_at` is *under the web base, off `/login`, and not under the issuer*, and an issuer page other
than the picker raises `SignInRefused` with the page's one line (M6's *'harness' may not sign in as 'founder-a'*), the
step `ok: false`. The stub, the local profiles and the corpus journeys are untouched. `make unit` 4,755 passed / 0
failed / 0 errors / 53 skipped (+14, `tests/test_sign_in_on_the_issuer_095.py`; master `78497a0` 4,741 / 0 / 0 / 53)
against keel-cloud-docs `ab5b15ef` and keel-web `7a3105f`; the remote acceptance (`make eval K=s003|s010
PROFILE=remote`) is the coordinator's.

**The mirrors follow keel-cloud 178/179 and keel-web 152/153/154** (spec `117-the-mirror-follows-178-179-and-153`,
2026-10-31). **FR-1 (179)**: `instructions/brief_facts.py` says Purchase friction in the question's tense -- the bar
*holds if at least 2 in 3 say it would be needed and would take a long time* (the page's Choose bar in the brief's
shape), held *Yes, {step} would slow it. Plan for it.*, not held *... said it would be quick or not needed. Not the
blocker you expected.*, the card *would need {step}, and it would take a long time*; Compare's lines have no mirror
here. The DRY reader (`cloud_facts_at_104`) moves a `build/brief-facts/` written before 179 by 179's own table on the
friction card alone (`retense_179`) until a fresh `BriefFactsCorpusTest` rewrites it; `s006-reads.json` stays as
recorded (re-record it) and a test says its old tense still exports. **FR-2 (178)**: `vs.ANSWERS_VIEW_NOTHING` *None*.
**FR-3 (153)**: `vs_screens` mirrors the Answer hints (Importance's words, Compatibility's pattern), the Choose titles
(*Which one do you want to test?* on Purchase friction and Compatibility -- 179's served prompt -- beside 116's Buyer and
payer), Purchase friction's intro and bar, Commitment's decider bar on B2B (`commitment_bar`), the box's
`keeltest-note`, `frequency-range-hint` and the count-free Importance box; `list_choose` reads `intro`, `note_before`,
`note`, `single` reads `range_hint`; one `leg_calibrate` step holds them (`said_faults`). **FR-4 (152 / 154)**: the
story sheet's `chips` (the first still *can't recall*), a scripted `RATHER_NOT_SAY` tapped by its words, a story that
IS the refusal said stops the walk by name (`fake.story_chip_said`, 152's `chipSaid`; no corpus story is one); the
after-answers leg reads `stage-page`, `stage-verdict`, `stage-dimension[data-dim][data-opens]`, `stage-dimension-open`,
`dimension-chart`, `dimension-verdict`, `dimension-count` first, 109's classes as the fallback (`by_ids` recorded).
`make unit` 4,799 passed / 0 failed / 0 errors / 53 skipped (+44, 43 in `tests/test_mirror_follows_117.py`; master `88772e4` 4,755 / 0 / 0 / 53) against keel-cloud-docs `2f147fe7` and keel-web `7243de7`; the acceptance walk is the coordinator's.

**The harness reads the money cards redrawn and the question screens** (spec `118-the-harness-reads-the-money-cards-redrawn`,
2026-10-31; keel-cloud-docs `f3f0d99e` = keel-cloud 180-185, contract 55; keel-web `3c0db0c` = 155 and 156). **Corpus
revision 21** (the spec's *20* read 21: 182 took it to 20, 185 to 21): `corpus.REVISION` 21, revisions 19 and 20 refused by
name; rule C holds the chain's beliefs to keel-cloud 180 / 181's words (`chain.cost_belief`, `price_belief`,
`ability_belief`, `deciders`, `plural_words`: *{Deciders} already spend ...*, *... would think {name} worth ...*, *...
who would pay {price} could find the money for it.*); Ability to pay's row points back to the price
(`chain.POINTS_BACK`, escape `cant_say`) and its pick is refused from a person whose Price answer is not at or above the
founder's (`chain.reached`); Purchase friction's row is code's six around the founder's time (`instructions/friction.py`,
182's ladder) or, with no time, the fixed three; a fact's Compatibility row is three (`spoken.condition_kind`, 185's
`conditionKind`); `screeners.decider` is read (`Entry.screeners`). `tests/test_corpus_r19.py`'s D19 is the record now
(mirror against mirror); D20 and D21 are `tests/test_money_cards_redrawn_118.py`'s. **FR-1**: `brief_facts` -- every yes
the number, the conditional *· k of them ...* beside it (180's no neutral), Purchase friction the number those against
with *expect {step} to take longer than {duration}* / *said {step} would take a long time* and 182's bar, *Not reached*;
117's `retense_179` tolerance removed. **FR-2**: the walk types the founder's time on Choose (`duration-count` /
`duration-unit`, sent as `SavedList.duration`), the loss line in its own box (`chain-loss`), no hourly rate (180 FR-9);
the text and AI walks skip an `askedAfter` item and show its pointed-back question (`vs.asked_after`). **FR-3**:
`spoken` S8 reads step one's *or more*, S11 holds Price's second step (`ComposedItem.under` / `over`). **FR-4**: the
after-answers leg reads `stage-tally`, `bar-strip` (mode, counted, bar, label, marker, axis, cells by side and kind),
`dimension-asked` / `-rule` / `-count-line` / `-so`, `li.dimbar[data-side]`, the marks (`founder-range`, `most-often`,
...), `price-part`, `dimension-person[data-side]` / `-why` / `-band`, and Insights' `insights-status-line` / `-belief` /
`-count-line` / `-also`; the readers' screens name them (FR-5). **FR-4c**: the reader's `{{screen}}` says every served
spoken line, Price's second step and the plan's too (and §16 / §17 pasted where the guidelines carry them); the AI walk
answers Price and the plan in two steps (`vs.step_one`, `Player.wait_ask`); *Yes, most of the time* and a fact's three;
the idea card *Imagine {name}, {what it is}.* (`vs.idea_card`, `idea-what-it-is` read); the decision-maker's screener is
the writer's (`vs.decider_screener`, scripted as `decider_condition`; 145's *you decide for* retired); 156's interviewer
screens and *Read and tap*. **FR-4d**: one scripted line per follow-up (`vs_screens.distinct_follow_up`,
`cs.follow_up_lines_owed`). Keel-cloud 183's fewest-first rule is mirrored (`fake.fewest_first`, the walk's
`_failing_now` / `_whys_now`), 184's *you* on a loss and its headings. Current solution's Answer is typed as keel-web 150's
two boxes (`vs.current_solution_boxes`). DRIFT #102 (keel-web's Purchase friction Choose bar). `MARKS_VERSION` 24 stands. `make unit` 4,838 passed / 0 failed / 0 errors / 53 skipped (master `82fae86` against the same siblings 4,345 / 193 / 59 / 255: the corpus at 21 and the registry it refused) against keel-cloud-docs `f3f0d99e` and keel-web `3c0db0c`; the acceptance back-test is the coordinator's.

**The harness walks cycle 5's studies to the end** (spec `119-the-harness-walks-cycle-5-to-the-end`, 2026-11-01;
keel-cloud-docs `bc172359` = keel-cloud 187 + 188, contract 56, corpus revision 22; keel-web `f02595c` = 158 + 159).
**Corpus revision 22** (FR-6): `corpus.REVISION` 22, 21 refused by name; every B2B back-test entry names the founder's
time (typed on Choose, sent on the save) and 08-21 record `current_solution: {today}` (`Entry.today()`, one sentence of
at most 25 words), which `vs.current_solution_boxes` types into the Answer's first box -- the rungs the second within the
Answer's 25 words joined (keel-cloud's cap), so none fit and the Check screen types them back. **FR-1**: the strangers'
idea line is the served one (`cs.idea_line_faults`: it names the idea, it is the founder's `IdeaView.line`, every card
opens with it; money alone keeps `whatItIs` / `line`). **FR-2**: an `askedAfter` item's drawn question is the written one
for the person's Price answer (`cs.pointed_back_question`, the walk's `pointed_back`). **FR-3**: Choose stops by name
where the time box is drawn and the entry names none; `bt.READ_JS` reads a Choose's title, intro, time box and
Keel-will-test box, and the founder-reader is handed them. **FR-4**: `served_items` records every item's served `spoken`
(and the plan's, `askedAfter`'s written questions, the screener's `condition`) on either link, so the reader's
`{{screen}}` says the served lines; §18 pasted for R6. **FR-5**: the guard reads Ability to pay's escape where it points
back as Price's row's in the export (`CommercialChain.side`), a percent ladder's first step to §3's shape, and the
duration bands as Price's (S3 / S7 / S8 / S9 / S11 on the first step's four and the two lines). **FR-8**: a refused job's
page is evidence (`Camera.evidence`, `failure_screens`), never a founder screen; a recorded `failed-*` screen is never
scored; the idea step is captured once its how and belief are drawn; DRIFT #97's step holds the applied jobs and names
the refused-and-retried ones. Owed by 158 / 159: the Check cap the served `saves.maxWords` (Compatibility's 16), the send
heading in the plural of the kind's label. `MARKS_VERSION` 24 and `RUBRIC_VERSION` 3 stand. `make unit` 4,866 passed / 0
failed / 0 errors / 53 skipped (+26, 25 in `tests/test_cycle_5_to_the_end_119.py`; master `082dc9e` against the same
siblings 4,404 / 186 / 59 / 244: the corpus at 22) against keel-cloud-docs `bc172359` and keel-web `f02595c`; the next
cycle's fifteen walks are the coordinator's.

**The referee follows keel-cloud 193** (spec `123-the-referee-follows-193`, 2026-11-01; keel-cloud-docs `2d848360`).
**FR-1**: `chain.cost_belief` names who really spends -- money the deciders', hours the context's `actor_plural` (*per
{unit}* dropped on their own noun, *on {base}* on a lack), a rate with a loss said of its base (*About ... : {loss}.*, the
loss its predicate when it opens on a verb); revision 22 amended in place (17 back-test sentences), no revision 23.
**FR-2**: E4 (`wording.framed_fault`, `vectors_script.e4_fault`) measures the gate and the Frequency question **served**,
window first; an overrun asks the writer to shorten (never cut), so five golden scripted gate clauses are the scripted
writer's shorter ones. **FR-3**: P2 is the cloud validator's (no copy here). **FR-4**: no written `screeners.decider`, no
decision-maker's condition (`decider_condition` None); S-006 / S-007 walk the idea first, the outside-decider leg is not
owed. Beside it keel-cloud 192 FR-1's stage verdict (`brief_facts.stage_verdict`). `MARKS_VERSION` stands.

**The referee follows keel-cloud 194** (spec `124-the-referee-follows-194`, 2026-11-01; contract 57). `fake.KINDS` gains
`CONDITION` (*{question} Yes or no.*, `condition_clip`, `condition_of`); IM3 and the framing step expect it before the
gate's ITEM on a gated link and after the OPENING where the condition precedes the idea, and hold a lock from before 194
without it; the gated problem passage says *First a quick check or two that this is for you.* and counts the items alone,
and a condition before the idea opens on *First a quick check that this is for you. Then the idea, and a few questions on
the money side.* (`PassageComposer` as built). Contract 57 is read from keel-cloud's yaml (no snapshot here).

**The referee follows keel-cloud 195 and keel-web 160 / 161** (spec `125-the-referee-follows-195-160-161`, 2026-11-01;
keel-cloud-docs `2d848360`, keel-web `2b84758`). **FR-1**: `instructions/spelling.py` ports `Spelling.sameWord` / `inText` /
`runIn` (the first letter the same; OSA 1 at four letters, 2 from five; under four, or a digit, exact); `no_leak`'s
vocabulary also subtracts the stems that are a typed problem word spelt right (`Entry.typed_problem_texts`), and the two
other mirrors 195 routed follow (`chain._same_words`, `qualifiers.dropped_as_spelt` under `same_qualifier`).
`MARKS_VERSION` 24 stands. **FR-2**: the AI walk waits for `clips.condition` before the condition's Yes / No
(`wait_condition_clip`; none on a lock before 194), the decision-maker's AI link asks its screener, and the intro's
heading is held to `ai_question_count` (the condition counted). **FR-3**: S2's brand plate is read (`Corridor.brand_plate`)
and held (`brand_plate_faults`: none before the name, the mark as typed, the stranger's line); the stranger's line is
read whole (`_line_text`, `textContent`) around `idea-mark`. `make unit` 4,917 passed / 0 failed / 0 errors / 54 skipped
against keel-cloud-docs `2d848360` and keel-web `2b84758` (master `39a9ccb`: 4,717 / 154 / 2 / 55).

**Sharing, and the referee follows keel-cloud 197-199 and 201** (spec `130-sharing-journeys`, 2026-11-02; keel-cloud-docs
`cd0d736d`, keel-web `cdd99d0d`). **The mirrors** (one commit each): 201's contract 58 and document version 36
(`harness/sharing.py`: the owner's six sharing routes, `GET /v2/me/projects`, the public `/v2/s/{token}` reads,
`Overview.access` / `credits` / `sharedBy`, keel-web 163's words and selectors; `tests/test_sharing_130.py`); 197's
short name at most eight words and never an outcome (`vs.SHORT_NAME_MAX_WORDS`, `is_an_outcome`, `what_it_is_faults`,
a finding on the served idea card; the founder's own name keeps five); 198's options -- Ability to pay's five sources
and Buyer and payer alone first read off revision 22 through **one rule** (`corpus.spec198_codes`, `spec198_pick`: a
recorded `no_budget` is `outside_funding`; `spec198_chip`: the value box's `rather_not_say` is `dont_know`), the budget
supports with `charged_to_users`, Buyer and payer's words with no Yes or No (`spoken.buyer_answers`; 128's kept as
`buyer_answers_128`), Commitment's *Probably yes* / *Probably, after ... first* (the brief's *said probably*), *Or say:
I can't say.* (`spoken.escape_line`, S6), the value box's one escape and unit-alone line, Adoption friction's
`condition` (screen response contract 25, the scripted ASKED result's field) and *Only if {condition}*; 199's beliefs --
the recorded sentences read through `corpus.spec199_reads` (keel-cloud's `spec199Reads`; `engine_belief` reads it):
every role, every benefit, no *now*, Compatibility subjectless, Importance at the moment, no *quickly*, the B2B payer
*the buyer's organisation*, the base said once (`chain.unit_beside`); the rule names `L25`-`L28` and `W11` in
`backtest.LOCK_NOTES`; the walker answers the Purchase friction time box *not sure* where the entry's sources give no
time (`vs.walker_duration`, `time_sourced`: every timed back-test entry's time is an author's choice) -- the Choose
screen ticks `duration-unsure` where drawn, else types the recorded time and records `duration_unsure: "not drawn"`
(keel-web owes the control), and a person's band is read back to the fixed three where those are served
(`served_friction_picks`). **No corpus revision 23**: the record lives in keel-cloud-docs and is read through the rules,
never rewritten (spec 141's pattern). A spoken record or a `build/brief-facts` written before 198 is skipped by name.
**The journeys**: S-018 (the link), S-019 (a viewer), S-020 (a co-founder) -- `evals/sharing_leg.py` on S-016's
money-alone walk from a fresh owner (`scope_journey.run(..., after=, before_lock=, label=)`), FR-3's pager (six own,
*Page 1 of 2*) in S-018 and the search's narrowing in S-019; marked `remote` with the remote six, run by `make remote`
(`make remote K=s018`); the coordinator's, on the twin.

**The founder types like a person** (spec `126-the-founder-types-like-a-person`, 2026-11-01; the founder: *"ensure the
agent emulates a human by making small typos in their statements"*). **FR-1**: `harness/typist.py` `typos(text, seed)`
-> `(typed, [Typo(meant, typed, kind)])`, seeded `<entry id>:<field>` through sha256 (no `random`): about one typo every
twelve words, at least one from four; an adjacent transposition, a dropped inner letter, a doubled consonant, the ie /
ei swap where a word has one; only a plain lower-case word of five letters or more, never its first letter, never a
unit or currency, a word of the idea name, the offer name or the short name (the corpus records no `product_words`),
and never a typed form that is a word of the entry's own yaml; every typo `spelling.same_word` its word. **FR-2**: on the
quality walk alone -- `--typos on|off` (default on; `make quality-walk TYPOS=0` is off) rides on each back-test as
`TYPOS=1` (`KEEL_BACKTEST_TYPOS`, `backtest.typos`), and `corpus_scenario.run` types `FounderInputs`' four context
fields and two seeds through `typist.type_founder` only when `backtest.typos is True`; `backtest.json` and `inputs.json`
carry `typos` only when one was typed, so a golden journey, `make gallery` (which reads `typist.as_meant`) and a plain
`make backtest` are byte for byte as before. `DRY=1` prints every field as typed, `withot[without]`. **FR-3**:
`typist.leaks` searches every served text the bundle captured (the founder's screens less his `answer`, each link's
served interview and drawn screens, the screens after the answers, the report) for each typed form as a whole word,
case-insensitively, on the fields the walk reached (`walked`: no solution seed on a PROBLEM study); `cycle.walk_one`
writes `typos` and `typo_leaks` into the score file only when typos were typed, the head says `typos: N typed on M
fields; K leaked` and *Typo leaks* lists a defect line a leak under its study. Never a stop, never a retype.
`RUBRIC_VERSION` and `MARKS_VERSION` stand; no reader prompt moved.

**The referee follows the light tier to Claude Haiku 5.5** (spec `121-the-referee-follows-haiku-5-5`, 2026-11-01;
keel-cloud 190 on its branch `190-the-light-tier-on-haiku-5-5`, `ddb691f0`: routing v16, `InferenceCharge.VERSION` 15,
contract 56 unchanged). **FR-1**: `instructions/models.py` reads the table as the file, so no code moved -- on v16 the
`claude` light row is `claude-haiku-5-5` at effort `medium` (the 2026-11-01 light certificate's pick over `low`) and there is no `sampling` block (the reader never read one), so
a claude light case (context, reading, asked) now carries the wire's seventh key `effort: {claude: medium}`; Codex and
Copilot light cases carry none. The docstrings that said a light case carries no effort (Haiku 4.5 refused one) say v16;
every fixture's light id is `claude-haiku-5-5`; `specs/029-.../contracts/models-screen.json` pins Haiku 5.5 at `medium`
(still refused for naming no `asked`); S-012's per-job model check reads the same table. **FR-2**: the noise check's
classifier (`evals/noise/pipeline.py` `request_body`) is keel-cloud 190's request -- `claude-haiku-5-5`, `max_tokens`
1,024, `thinking: {type: adaptive}`, `output_config.effort` `medium`, no `temperature`, one user message -- with the answer
read from text blocks by type (`answer_text`) and the cost at Haiku 5.5's first card ($0.10 / $0.50); held to 190's
`build/haiku-5-5-requests.txt`; never run here (paid, the founder's word). The canon's `page_template.html` still says
*Haiku 4.5 at temperature 0* (byte-pinned to keel-cloud's canon copy; owed there). **FR-3**: `PRICE_VERSION` 15 in
`harness/interview_charge.py` and both fakes; `LIGHT_PRICES` (CONTEXT_INTERPRET and ASKED at 1, were 3) and
`NEW_PROJECT_PRICE` 298 (1 + 26 + 28 + 3 x 81, was 300) mirrored and pinned against the enum at 15; no mark summed the
3s. **FR-4**: no cost note here reads keel-cloud's settled log (`cache_read=`): the coordinator's log check.
`MARKS_VERSION` 24, contract 56 and corpus revision 22 stand. `make unit` 4,887 passed / 0 failed / 53 skipped (+19, in
`tests/test_haiku_5_5_121.py`) against keel-cloud-docs-190 `ddb691f0` and keel-web `f02595c` (master `edb3c92` against
keel-cloud-docs `cbc3ef8f` 4,868 / 0 / 53; this branch against `cbc3ef8f`, before 190, fails the price version alone);
the next quality cycle on the five catalog entries is the switch's run of record (cycle 6: 85.4%).

**The harness waits as the founder does** (spec `155-the-harness-waits-as-the-founder-does`, 2026-11-17; the founder,
after a back-test at scope ALL stopped on *who decides to pay* while the solution's calibration and review were still
running: *"the harness should wait just like our founder does"*). **FR-1**: every press of a corridor primary goes
through `Corridor._wait_for_the_gate` -- while the screen draws keel-web 083's gate line (`GATE_LINE`, keel-web's
`CORRIDOR_WAITING`, *Keel is finishing the previous step…*, read by its text) the walk waits, looking every
`GATE_POLL_MS` (3 s, the overview poll that lifts it), up to the step budget (`SAVE_BUDGET_S * patience`, 660 s on a
back-test); a primary disabled **without** the line is a screen waiting for input and keeps today's limit
(`PRIMARY_ENABLED_MS` 30 s; the lock's 15 s and the pilot's 10 s kept) and today's Playwright timeout, naming the press.
Sixteen sites (tasks.md lists them): `_press_primary`'s press and its DRIFT #80 second press, `_save_holding`'s two, who
decides (the line waited out before the pick as well -- keel-web re-keys that screen on the persona's revision, so the
gate's re-read drops a pick made under it -- and a dropped pick made again), the lock, the pilot's Continue, the relock,
and the context, seed and card forward buttons. **FR-2**: a wait past `SLOW_SAVE_S` is a `Corridor.gate_waits` row
(`{screen, label, seconds, budget_s}`) and a transcript note; `backtest.json` carries `gate_waits` (`[]` where none) and
`backtest.md` says *Gate waits: N, the longest S s on `<path>`* under the Stack line; past the budget `GateStillDrawn`
(an `AssertionError`) names the screen and the line. **FR-3**: `_wait_steps_landed` keeps guarding the wire's writes;
the respondent pages are not corridor screens. **FR-5**: the lock screen's `ready-interviewer` shot is taken after
`l1()` has waited for `lock-problem` and `lock-plan-row` (`LOCK_PARTS_WAIT_MS`), in both branches. **FR-4**:
`tests/test_harness_waits_155.py`, real chromium on static pages, the limits scaled down. No mark, rubric or contract
moved; the proof on a live walk is one paid back-test on the founder's word after the merge.

**The three views, end to end** (spec `157-the-three-views-end-to-end`, 2026-11-21; keel-cloud 259 / 260 / 261 at
keel-cloud-docs `78237f87`, contract 81; keel-web 241 / 242 / 243). `make e2e-157` -- the lot, once, on the current
profile: `evals/e2e_157_three_views.py` (no `test_` prefix: `make eval` never collects it, the scenario set is unchanged)
over `evals/three_views.py` (FR-1, the founder's legs), `evals/three_views_strangers.py` (FR-2, the nine stranger's legs)
and `evals/three_views_report.py` (FR-3, `runs/157/<cloud sha>-<web sha>/report.md` and the log scan). The page objects
are `harness/story_screens.py`: 241's opening, seven turns (typed by *I would rather type the answers*, spoken through
the AI page's own seam -- `interviewer_screens.SPEECH_SEAM` drives the founder's hands-free mic too, and keel-cloud's
FakeTranscriber hears the recording's bytes as said), boxes, building screen and story; 242's solution start, still the
problem, three turns with the brand, boxes and the day with the idea; 243's money start; the stranger's text page on a
story link (`StoryLinkText`, every card read for its voice bar, still and lettered bubbles). **No trade word is written
here**: the founder says keel-cloud's own `fake-readings.json` (and the runtime's Prevalence is its
`example-prevalence.json`), read off the checkout the stack runs. **The runtime answers a story-defined project** from the
01-countly study of its scope (`vectors_script.generate`) with three answers made the story's
(`story_screens.story_runtime_script`: CONTEXT_INTERPRET, the PROBLEM calibration's Prevalence fields, part 1's screener),
reloaded per scope (`Run.load_runtime`, the chain's answer skipped where the project already took it), and the existing
legs calibrate it (`corpus_scenario.leg_calibrate`, `strict=False`). The founder is a fresh stub identity on her own AI;
Keel's door is a stand-in (`e2e-eval:157:`) only around a lock (the product writes the one PROJECT row; the lock's questions
are then written on the own door, `questionnaire/retry`) and the avatar's recording. What the run found is runs/DRIFT.md
#103 (the window screen never drawn after the story's yes, the forward press opening the seed chat, the defined project
resuming on Prevalence), #104 (a link's first read without every card's clip), #105 (the scale cards unlettered on a story
link) and #106 (no `ideaStory` on the decision-maker's link): each a failed check by name, walked past (`stop=False`).

**The conversation, walked** (spec `158-the-conversation-walked`, 2026-11-22; keel-cloud 263 (+263b) at keel-cloud-docs
master, contract 83; keel-web 245 at `1397c55e`). `make e2e-157` keeps its name and its nine stranger's legs; the founder's
legs walk keel-web 245's conversation: **nothing is pressed but the orb**. `harness/story_screens.wake` passes the stage's
opener (the guide sheet's Skip is the first tap) or taps the orb on the begin screen; `FounderVoice.say` speaks through the
seam with no *Tap to talk*; `Conversation.silence` polls the test build's `window.__keelSilence()` (it answers the quiet
wait after every readback at once -- never poll it while an answer is being formed: it answers whatever quiet wait stands);
`ORB_WATCH` (an init script beside `SPEECH_SEAM`) logs the orb's `data-state`, the screen's `data-voice` and the board's
`data-lit` change by change, and `await_quiet` reads it to know Keel has said its line back and listens again. The words are
still keel-cloud's `fake-readings.json` (now the beats: 1-4, and 5 where beat 2 named no moment); beat 3's long telling is
`long_beat_3` (the script's three limitations, two more in its own words, its cost, over 1,500 characters; four sentences
first because the fake reader reads an unscripted beat 3 a sentence a row). The stored words are read off the database
(`stack/ledger.story_turns`: no route serves them). The report's last section is *The beats*.

Rules of this repo: it owns no product code and never fixes the product — cross-repo defects go
to `runs/DRIFT.md` with evidence and get fixed in the owning repo. The **seventeen** scenarios are
deterministic (keel-runtime's `--executor scripted`, never an LLM, except S-004 and S-012 above;
the participants' typed answers are fixture or corpus data, never generated) and every assertion
enforcing a journey moment cites it (`§n.m`).

**The corpus has a second job now** (spec 010): keel-cloud's frozen golden set
(`canon/designs/measured-beliefs/corpus/*.yaml`) is not only what the instruction eval scores the
instructions against — it is also **the script three browser scenarios run on**. **Since spec
`039-vectors-journey` (2026-10-13) the corpus journeys are vectors journeys**: S-005 (`01-countly`,
B2C), S-006 (`05-paidly`, B2B) and S-007 (`07-mulchrun`, US, B2B) walk keel-cloud's **vector
corridor** on revision 9 -- context, the problem and the mechanism, three calibrations, the persona,
the lock and its three parts' questions, one link per corpus person (the decision-makers on their
commercial link), the real interview, the readings, the board, the three vector pages and the brief
-- through keel-web's own screens, one function per leg in `evals/corpus_scenario.py`, every job
answered by the scripted executor from the entry's own stored texts (`harness/vectors_script.py`,
which also derives the four RESPONDENT_QUESTIONS key sets the executor matches on from keel-cloud's
own export). Each asserts the entry's `expected.standings` (status, drift, `n`, counts) and
`expected.vector_verdicts` on the wire and on the rendered pages; where revision 9 and the wire
disagree (Frequency's 0-to-7 axis on the entries' own windows, the cost totals' recorded quarter,
Purchase friction's labels) the spec's *Disagreements* say so and the corpus is not edited. They are
the journey coverage that survives classic's deletion; S-012's leg two walks the same legs live
(`strict=False`). `make up` needs keel-web's framework plugin and `KEEL_VECTORS_ENABLED=true`, both
in `stack/` now. `make unit` after 039: **1,705 passed / 53 skipped** (was 1,764 / 75: classic-only
S-012 tests deleted, 33 vectors tests added). **Since spec `040-marks-v18` the canon is revision 10 and
the contract 13; since spec `041-vectors-journey-r10` (2026-10-14) the three journeys walk it** on keel-web 063's
founder screens and 064's stranger's screens: one dimension a screen -- each list dimension's *Answer* (the founder's
words, which `POST calibration/{vector}/draft` redrafts the list from), *Check and save* (the entry's own list, saved
untouched) and *Choose* (the entry's picked item) -- with every screen's *Stage · k of n*, dots and locked nav held; the
idea as the solution's first question (S2, Save approving it); step 5's two screens; the lock holding every saved list;
each person through the decision-maker's idea screen, the gate's one chip, two picks on Importance, the fixed answers,
one escape last and "nothing" typed as 0; the standings on the wire (each `optionCounts` code mapped onto the wire's
positional codes), the board and the three stage pages (one row's per-person list read); and the brief **on the wire**
(the scripted headline and three answers, a card per dimension equal to `instructions/brief_facts.py`'s reading, what
broke, the pilot on the brief and on `StandingsView`) and **keel-web 065's two pages held to that wire** (page one's
answers, cards, pilot tile and bans; page two's blocks and *What broke*; the download's tab; the board's pilot tile).
The script answers contract 13 (`CALIBRATION_QUESTIONS` lists, one
redraft entry per list in corridor order; `RESPONDENT_QUESTIONS` the gate's clause; `ASKED` the corpus's faces; `BRIEF`
headline + three answers citing what broke); the DRIFT #74 wire step is gone. Product defects met on the way are DRIFT
#78-#81, each stepped round in a step named for the entry. Green locally against keel-cloud-docs `7b151f9` + keel-web
`844ea36`. `make unit` after 041: **1,846 passed / 53 skipped** (the 24 call-89 skips gone; was 1,818 / 77). **Since spec
`042-contract-14-r11` (2026-10-14) they walk corpus revision 11 and contract 14** (keel-cloud 090 / 091 at
keel-cloud-docs `c432c1d`): the lock starts ONE RESPONDENT_QUESTIONS job (part 1; parts 2 and 3 are code's), which the
script answers alone and `leg_lock` asserts on the receipt and the job list; every interview's idea card and Relative
advantage question carry the idea's current name, and on S-006 the founder renames the idea on S2 (*Invoice payout
service*); Paidly's Frequency is asked (r11's months out of 3); the brief's `keelBar`, `notAsked` and quotes are held
on the wire. DRIFT #76 / #77 / #80 / #81 are closed by 091 and the #80 / #81 steps are failing guards; #78 / #79 still
stepped round keel-web `844ea36` until 066 closed them. **Since spec 042's second commit the journeys run keel-web
`c14d513` (066 + 067)**: the board's two tiles (people asked, pilot sign-ups or *None yet*) and people line, S2's
*n / 5 words* counter, page two's *Keel's bar* and quote credits held to the wire (DRIFT #82: the bar is never drawn
live, stepped round in a named step), and #78 / #79 closed with failing guards in their place. Green locally twice
against `c432c1d` + keel-web `c14d513` (and twice before that against `844ea36`). `make unit` after 042:
**1,857 passed / 53 skipped** (was 1,729 / 28 failed / 142 skipped on the same checkouts). **Since spec
`043-contacts-journey` (2026-10-15) they run keel-cloud 092 / 093 (keel-cloud-docs `7850360`: contract 15, `InferenceCharge`
8, document 21)** on keel-web `da0b9eb`, whose pages took contract 15's additive register (newest first) unchanged; **S-006
ends with the contacts leg on the wire** (`evals/contacts_leg.py`): the own-AI refusal, then the founder stood on Keel's door
with a fresh grant (a stand-in, `stack/ledger.py` -- **the one module here that writes to the database**: three named rows'
worth, reversed in a `finally`, local profiles only), Keel's base query, a dataset sized free to the fake's 27, a page of 25
for 150, three emails for 36, links in one Text batch, one found person through FOUND -> LINK_MADE -> OPENED -> ANSWERED,
*Make a new link* (the old link 404), a second page and a second dataset that repeat nobody, `FORMAT_NOT_AVAILABLE`, both
422 credit refusals at 20 and the ledger's HOLD / SPEND pairs at `price_version` 8; S-005 asserts `NOT_B2B`. They are scored
by `evals/contacts_marks.py` (CM1-CM14, `CONTACTS_MARKS_VERSION` 1, a journey ruler apart from `MARKS_VERSION`) -- **all of
it past since spec `150-the-journeys-without-the-contacts-leg` (2026-11-09; keel-web 185, Interviews is Sent alone)**: the
leg, its marks and their version, the fake contact source and the Contacts page object are removed; S-006 makes its links
past the twenty on Sent's *Send more* by name (`leg_sent_more`: *New link*, G16 past ten), S-005 holds the old addresses'
redirect to Sent (`leg_old_addresses`); guide marks v4 (G14 Sent's half alone), feedback marks v2 (FM3 retired). **Since spec
043's second commit they run keel-cloud-docs `a4f2c95` (DRIFT #83 closed) on keel-web `752a8c4` (068: People became
Interviews)**: every journey's links are made on Sent's *Send more* (W1 held once per account), the contacts leg runs on
068's own screens (`harness/interviews_screens.py`) with every wire assertion kept, and the readings 068 no longer
starts are started on the wire in a step named DRIFT #84.
`make unit` after 043: **1,912 passed / 53 skipped**. **Since spec `044-ai-interviewer-journey` (2026-10-15) they run
keel-cloud 094 + 095 (keel-cloud-docs `a0b3759`: contract 16, `InferenceCharge` 9 -- `price_version` 9 on every HOLD --
document 22, read on arrival) on keel-web `d23895f` (069: the AI interviewer), served `vite --mode test` for the speech
seam.** Step 5 is three screens (L1 *Who asks the questions*; on the own door one line and *Lock and approve*). S-006 ends
with **the interviewer leg** (`evals/interviewer_leg.py`) after the contacts leg: the own-AI refusals, the founder stood
on Keel's door (spec 043's stand-in, keyed `e2e-eval:044:`), Saskia (Chukwu before spec 083, Tito before 058) recorded from Sent's persona line (NOT_RECORDED ->
RECORDING -> READY on keel-cloud's fake renderer), S1 / S2 / S3, W1 replayed, Try it yourself writing nothing, an AI link
answered on the stranger's own stage through `window.__keelSpeech` (`harness/interviewer_screens.py`), a Let-them-choose
link, Daphne for 400 (Livia before 083, Judy before 058), the refusal at 100, the readings on arrival and nothing left unread; S-005 the short form with its AI
link answered. Scored by `evals/interviewer_marks.py` (IM1-IM13, `INTERVIEWER_MARKS_VERSION` 1; IM12 unmeasured, DRIFT
#86). The journeys' readings: on Keel's door nothing is pressed (095); on the own door with the agent connected first the
founder's session asks, as before. `stack/ledger.py` also reads the stored recording (the scripts are on no route). DRIFT
#84 resolved; #85-#89 new. `make unit` after 044: **2,035 passed / 53 skipped**. **Since spec `045-brief-on-return`
(2026-10-16) they run keel-cloud 096 (keel-cloud-docs `7b1e4f6`, document 23)**: no batch writes the brief; after every
answer is read each journey holds no BRIEF, comes back as the founder (`GET overview`) and sees exactly one land
(`_brief_on_return`); IM13 reads `brief:on-return` and fails `brief:after-batch`. **Since spec `046-founder-feedback-2026-10-16`
(2026-10-16) they run keel-cloud 097 (contract 17, keel-cloud-docs `3002978`) and keel-web 070 (`752e873`)**: Importance's
first draft is the own item alone and its Answer names the others (01-countly one, 05-paidly two, the founder typing the
rest on the Check screen -- *yours + n*, the one-more ask, 422 `ONE_MORE_NEEDED`); a first draft leaves a role the
founder has not written to the Answer's redraft (`L6`); the idea arrives unnamed (approve 422 `IDEA_NAME_REQUIRED`) and
every founder types its name on S2; own + 1 / own + 2 on the wire; the own-AI batch 422 `INTERVIEWER_NEEDS_CREDITS`; the
AI flow with no *Next question*; Select all / Clear and no Copy on Contacts. Scored by `evals/feedback_marks.py`
(FM1-FM6, `FEEDBACK_MARKS_VERSION` 1, owed where the record carries the subject) at the end of every journey. DRIFT
#85, #87-#89 resolved, #90 new. `make unit` after 046: **2,074 passed / 57 skipped**. **Since spec `048-answer-path` (2026-10-16) they run keel-cloud 099
(contract 18, keel-cloud-docs `0f582b2`) and keel-web 072**: no *That's my answer*; the AI link's intro tests the mic;
every spoken answer is read by the cloud's classifier (the stack's FakeClassifier -- the eval's seam puts no `classify`
on the page) and held, asked *Is that right?*, or missed; Back once, "no" in a hold once; the classifier guard
(`harness/classifier_guard.py`) sends the canon's 152 spoken-answer cases carried onto the link's own items before it is
answered, and through Try it yourself's founder route; S-006 answers one link from the recorded path on the wire (`how`
RECORDED); IM14-IM18 (`INTERVIEWER_MARKS_VERSION` 2). `MARKS_VERSION` stays 19 and the corpus revision 11 (099 moved no
screen and no corpus item; its `classify-answer.md` is guarded here, not by the instruction eval). **Since spec
`049-hear-them-out` (2026-10-16) they run keel-cloud 100 (keel-cloud-docs `d2f00d4`) and keel-web 073 (`baf934f`)**:
nothing lit while they speak, the utterance read after a quiet gap (the walk encodes no length: 1.5 s at 073, 4.0 s
from 074); the cases copy carries 100's 18 `readaloud` cases (170); one question read aloud, then answered (IM19); a
pick-two by taps and *Save and next* (IM20); the pilot's yes held and on by itself; `INTERVIEWER_MARKS_VERSION` 3,
`MARKS_VERSION` 19 and corpus r11 unchanged; DRIFT #91 (the recorded pilot ask refused on an answered link). **Since spec
`051-follow-up` (2026-10-17) they run keel-cloud 103 (contract 19, the interview side, keel-cloud-docs `4cda99a`) and
keel-web 076 (`c9ce17c`)**: the one follow-up on the first rung against -- the cloud walks and composes
(`POST .../interview/follow-up`), the harness's `LADDER` copy and `first_rung` (`harness/interviewer_fake.py`, held to the
registry export) are the independent check; every text walk meets it where owed; the story's box spoken (T1 -> T4) and
refused (T6) through `text_seam`; the AI links' two windows by way of Back (S-005 pause then Save; S-006 recorded 4 s
then silent to the seam's cap); the FOLLOW_UP clips and their backfill; the consent line with names; IM23-IM27,
`INTERVIEWER_MARKS_VERSION` 5. **Since spec `054-guide-welcome` (2026-10-17) they hold keel-web 080's welcome over
keel-cloud 106 (contract 20, keel-cloud-docs `7c4d9a9`)** right after the project (`leg_welcome`): once per project,
Skip the one control at both sizes, `guide-seen {what: WELCOME}` 204 and idempotent, the revision unmoved; S-005 local
walks the cues and replays it; G1-G5 in `evals/guide_marks.py` (`GUIDE_MARKS_VERSION` 1); every other journey passes it
by (`MarketStep.start(welcome="pass")`). **Since spec `059-sent-rework-marks` (2026-10-20) they hold keel-web 088's
Interviews › Sent over keel-cloud 111 (contract 24, keel-cloud-docs `096cecc`)**: every open of Sent goes through one
helper, `harness/interviews_screens.pass_interviews_sheet` (`Interviews.land`, `Contacts.go_to_send_more`,
`interviewer_screens.Persona.sent`), which skips the first-open sheet (`guide-interviews`, a lazy chunk, 30 s) when it is
drawn and keeps the pass in `j.guide["interviews"]`; only S-005 holds it up and judges it (`land(sheet="hold")`, G13).
`register()` walks the TanStack table page by page with Next (never the search box) and puts it back on page 1; the row
actions are *See answers, {name}* / *New link, {name}*; each role card's count is `role-count`. G13-G17 in
`evals/guide_marks.py` (`GUIDE_MARKS_VERSION` 3): S-005 measures all five (the sheet once, Sent's pill's two chapters in
place and no pill on the consumer Contacts card, the order, the table at 12 links, the counts before and after the
answers); S-006 measures G14's Contacts pill and G16's paging (23 links). IM30 (`INTERVIEWER_MARKS_VERSION` 7): the
who-asks band's *Hear <name> · 5 s* plays her hello in the band, on both legs; W1's replay reading retired with *How it
works*. `MARKS_VERSION` stays 20 (spec 059 judgement call 3). **Since spec `060-sample-snapshot` (2026-10-21) `make sample` runs S-006 with `KEEL_SAMPLE_EXPORT` set** (`evals/sample_export.py`): at its twenty answers, before the contacts leg, the founder's reads of the finished project (overview, plan, standings, roles, people, readings and every batch, invitations and every link) are written as static JSON with a `manifest.json` into keel-web's `public/sample/` (or the directory the variable names), the people's names kept as served (spec `061-sample-names-kept`, 2026-10-22; 060's *Person n* retired), emails and the founder gone, tokens `withheld`; it refuses (exit 1, after S-006's own marks) unless the decision is `BUILD_BUT_CHANGE`, the three verdicts and every dimension's n are the entry's own, and the pilot and the price line are there. Unset, S-006 is unchanged; committing the snapshot is the operator's step, in keel-web. **Nothing generated is committed** -- the script, the
keys table and the typed inputs go into the run bundle, and `Corpus.verify_unchanged()` is called at
the end of every run.

throughout; S-002 (`evals/test_s002_agent_optional.py`, spec 006-agent-optional) starts from a
project S-001 already built (in the same stack session) or its own prelude, then stops the
runtime and proves everything a founder owns keeps working with no agent except creating a
project and reading answers — it found the product offering the read action anyway, refused only
on the wire and never explained on the screen (`runs/DRIFT.md` #17). The evidence bundle
(`runs/<id>/`, report.html) is the product of a run; the scoring policy (`evals/policy.py`,
versioned) is the yardstick. `make up / eval K=s001|s002|s003|s005|s006|s007|s014|s015|s016|s017 / down`; quickstarts in
`specs/*/quickstart.md`.

**Two referee sessions never share the eval profile.** The stack's ports (55432/18080/5173/18090)
and
runtime home are fixed per profile, not per process — a second `make up`/`make eval`/`make down`
against the default (eval) profile while another is mid-run restarts keel-cloud and drops the
database out from under it (live-confirmed: two sessions racing the same checkout, 2026-09-03).
If a stack session is already running S-001 on eval, use the split-stacks playground profile for
your own instead (relay-design.md §12.5) — its own ports, its own Postgres project, and (spec
005) its own runtime home (`runs/.stack/keel-home-playground/`, never the eval profile's
`keel-home/`):

```bash
make up PROFILE=playground
make eval K=s001 PROFILE=playground
make down PROFILE=playground
```

`make eval`/`make eval-all` read `PROFILE` via the `KEEL_EVAL_PROFILE` env var they set for
pytest (`evals/conftest.py`'s `stack_config` fixture); nothing here defaults to guessing which
profile a running stack is on, so a mismatched `PROFILE` just attaches to (or boots) the wrong
one's own three ports.

**There is a third profile, and it starts nothing** (spec `017-remote-profile`).
`PROFILE=remote` names three URLs read from `KEEL_REMOTE_WEB_URL` and its two optional companions
instead of booting anything: `make up PROFILE=remote` asks whether they answer and `make down
PROFILE=remote` is a no-op. It exists for the staging twin the matrix runs against (keel-cloud
`canon/designs/e2e-matrix-design.md`), and the invariant it is written around is that the eval and
playground profiles behave exactly as they did — if you are changing something in `stack/` or
`harness/browser.py`, that is the property to keep. README's *remote profile* section has the
variable table.
