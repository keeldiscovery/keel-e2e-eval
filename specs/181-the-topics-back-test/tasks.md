# Tasks -- spec 181 (the topics back-test, and the mirror of keel-cloud 307 and 308, contracts 113, 114)

Base: `origin/master` `76455c2` + the spec commit `32ed27b`. Built 2026-12-02 (19:30-20:25 ET) in the worktree
`/Users/athulrajeev/Documents/projects/wt/keel-eval-181`, branch `spec-181`. keel-cloud read from the sibling worktree
`/Users/athulrajeev/Documents/projects/wt/keel-cloud-308` at **`b5303e29`** (cloud master `14d61fef` + 307 + 308,
contract 114, `canon/openapi-v2.yaml` sha256 `6c3cf1b2...0148edac`) -- read-only there, its classes as compiled
(19:13 ET; no source newer). **TWO paid runs** (FR-6, below), plus one paid start stopped by a harness bug ($0.25).
Pushed after every commit; not merged, master untouched, nothing deployed.

- [x] T0 Set up: the worktree (`.git` a file), the main checkout's `.venv` symlinked; the base's `make unit` on the
  pristine worktree (below); this file (`d71ff5f`).
- [x] T1 FR-1 the fixtures (`d1c896c`, corrected before any paid run `d908524`, `fe7c364`).
- [x] T2 FR-2 / FR-3 the runner (`21807a4`): `TopicsSeam.java`, `evals/topics.py`, `make topics`.
- [x] T3 FR-4 the mirror of contracts 113 / 114 (`f4c4ad1`).
- [x] T4 FR-5 the film judge's F4 on topics (`975853d`).
- [x] T5 DRY runs of both (110 and 27 requests built, nothing called), `make unit` on the branch.
- [x] T6 FR-6 the two paid runs: the harness bug the first start found (`cba63b7`), then `make topics` and
  `make story-reads` once each; the sheets beside this file.
- [x] T7 DRIFT #179 / #180, the final `make unit`, this file closed.

## How each FR is met

- **FR-1 The fixtures** -- `fixtures/topics/<case>.json` x 10. **The nine** are `quality/cycle.toml` `[film] holdout`
  (`09-karsa`, `11-issen`, `12-transload`, `14-code-four`, `15-voltair`, `16-pairio`, `18-careforce`, `19-veles`,
  `20-lemma`) -- the founder's own list of 2026-12-01 (*Nine problem studies to try out loud*) names the same nine. Each
  person is the entry's `context` in keel-cloud `canon/designs/measured-beliefs/backtest/<entry>.yaml` (actor,
  actor_plural, job, occasion, circumstance; domain and titles from its roles); the founder's answer is that doc's case
  told as one run-on paragraph with a restated limitation (*like I said ...*), a cost said inside a limitation and a
  consequence of another row's mechanism. **payroll** carries the 29 Nov words verbatim (the test's case D, recovered
  from that session: *So they work out each big difference by hand and the payroll run waits. Payroll processing takes a
  long time and it is prone to errors.*). Each case: `rows_expected` (limit / cost, each with the words it is known by),
  `topics_expected` (the groups by mechanism, a reference heading / definition / excerpt for the match leg's board, two
  or three trade words), an `opening` (the stranger's time and way, no limitation) and 4-5 strangers -- 45 in all, each
  case with a same-mechanism-other-words, an other-mechanism (`none`) and a cost. No trade word is shared by two cases
  (by stem; a test holds it); nothing names a real person.
- **FR-2 The legs** -- `evals/topics.py` (`make topics`, `K=`, `N=`, `LEG=`, `DRY=1`, `CLOUD=`, `MAX_USD=`). The seam:
  `evals/tools/topics_request/TopicsSeam.java`, compiled at run time against the sibling's `build/classes/java/main`
  (plus its `src/main/resources` and the Gradle cache's Jackson 2 / 3, slf4j and Spring jars) into the run's folder, one
  JVM answering JSON lines; placed in the cloud's `application` package so `StoryService.readTurn`'s package-private
  statics (`REQUIRED`, `personInTheMoment`, `longOfferName`, `wayAsked`, `momentAsked`, `draftsTheCost`) and
  `ExperienceReading.boardView` are called as they are. The request is `StoryReader.read`'s (the payload with `repair`
  last, `ExecutorPrompt`, `EnvelopeSchema`, the charge's `maxTokens`); the call is 180's `read_once` (Sonnet 5.5,
  medium, adaptive thinking, the tool offered, 120 s). `atoms`: beat 3's context as `StoryService.turn` builds it after
  beats 1-2, then `readTurn`'s loop verdict (missing slots, the moment, W8, frames, `clauseFaults`) and its one repair
  line. `topics`: `StoryTopics.context` on the expected atoms, `check`, the repair line, the fallback, `read`. `match`:
  `ExperienceReading.board(story)` / `boardView` on the expected topics, the read's context as `context(...)` builds it
  (the prompt `SpokenCap.storyPrompt`, the gate's Yes `StoryGate.wording`), `check` and its repair, then
  `ExperienceCoding.atoms`, the second coding, `differing`, a third, `settle` -- `ExperienceReadings.code`'s order.
- **FR-3 The sheet and the verdict** -- `runs/<stamp>-topics/topics.md` (+ `verdict.json`, every call under `calls/`):
  per leg the rung line, each rule held or broken with its numbers per run, every break naming the case, the run and
  the rule, then every row. Shares are held **on every run** (9 of 10 a run), stability across the runs; *no row holds
  a cost* = a cost atom's words or a wait / delay / *takes long* / *prone to errors* in a limit row; prose 0 and p90 <=
  6 s gate the atoms and topics legs, the match leg's timings are reported only.
- **FR-4 The mirror** -- `harness/story_plan.py` (308 FR-2: the topics not hit by k, an asked k never again, a topic
  board's headings); `make story-reads` on the board by topic (`fixtures/story-reads/topics.json`: one topic per row of
  the five boards, k kept, the person beside them; `StoryReadTopics.java`, compiled only on a cloud at 114+; the
  expectations and the verdict rules unchanged; `CLOUD=`); `interviewer_fake` composes a topic's question from its
  excerpt (308 judgement call 16); `film_told.board_of` reads `StoryView.topics`, `theirs_rows` the strangers' topics
  (`heading` / `phrasings`), `told_by_topic_faults` the told card by topic and `limits.candidates`;
  `story_screens.StoryWire.change_topics` (`POST story/topics`, the three ops), `story_topics_faults`,
  `fake_story_topics`; `three_views` holds the topics after the yes on a stack at 113+. Contract 114 pinned
  (`CONTRACT_181`, with its sha256) -- the harness had no pin at 112 (DRIFT #180 a).
- **FR-5 The film judge** -- `quality/FILM-RUBRIC.md` (`film-problem-f4-topics`: *Every topic* -- one scene a topic,
  its excerpt the line, no mechanism twice, no cost spoken as a limitation; anchors and place kept),
  `film_rubric.has_topics` / `prompt_problem_topics` (F4's row alone replaced), `film_reader.topics_block` handed with the
  persona card. A film without topics as before; `FILM_RUBRIC_VERSION` stays 1. No paid film walk.
- **FR-6 Cost** -- below: $7.03 + $1.79 + the stopped start's $0.25 = **$9.07**.
- **FR-7 Rules** -- no case name in the runner (a test); no keel-cloud file touched; the fixtures quoted nowhere in an
  instruction.

## The acceptance runs (FR-6)

### `make topics` -- FAIL

`runs/20261203T010448Z-topics/topics.md` (copy `topics-sheet.md`), 2026-12-02 20:04-20:09 ET, keel-cloud `b5303e29`,
keel-e2e-eval `cba63b7`, 10 cases x N=3 x 3 legs, 408 calls in 286 s, 2,869,203 in / 128,713 out, **$7.03**.

- **atoms -- FAIL.** Rung n=39, p50 4.1 s, p90 4.7 s, max 5.2 s, prose 0, 9 repair turns (held).
  - *No row holds a cost*: **3 of 135 rows** -- `09-karsa` r1-r3: *On Binance every dollar costs a few percent over the
    real rate* written as a limitation every run.
  - *No clauseFaults after the repair*: **4** -- `09-karsa` r1-r3 (the rationing row with its example, *you go in for
    eight hundred and they'll sell you two hundred*, refused by code's bare *and* before a pronoun, kept after the repair
    turn as 307 FR-1 keeps it; r2 split the example into a row of its own instead), `15-voltair` r2 (the restatement
    *The top is where it fails and that's the part you can't see*, written as a row).
  - *Count*: **r1 5/10, r2 2/10, r3 5/10** (needs 9/10 a run). The misses: a restatement after *like I said* kept as a
    second row of the same atom (`12-transload` x3, `16-pairio` x3, `18-careforce` x3, `19-veles` x3, `20-lemma` r1-r3,
    `15-voltair` r2, `payroll` r2; `09-karsa` r2 split its example off as a second row -- *Each difference could be seasonality or an error* beside *Errors are
    very hard to find*); a cause split off as its own row (*None of the tools talk to each other* `14-code-four` r2-r3;
    *The systems don't talk to each other* `18-careforce` r2-r3; *Every copy of the deal is typed separately* `19-veles`
    x3; *Every fix is a hand tweak* `20-lemma` r3); the consequence row read as a cost (`14-code-four` x3: *the reports
    ... get written the next day from memory* in the costs; `20-lemma` r1, r3: *nobody can say which version ...*).
  - *Stability*: **3/10** cases (`11-issen`, `12-transload`, `19-veles` the same split every run).
  - **payroll, the 29 Nov words**: no row held a cost on any run, no clause fault, no repair needed -- the bare *and*
    code passes (*by hand and the payroll run waits*) was split by the instruction alone, 3 of 3; *Payroll processing
    takes a long time* and *It is prone to errors* went to the costs every run. Its one miss is r2's restatement row.
- **topics -- FAIL.** Rung n=39, p50 3.7 s, p90 6.0 s (held at the bar), max 8.3 s, prose 0, 9 repair turns.
  - *Clean without the fallback*: **2 fallbacks of 30** -- `14-code-four` r3 (TP6: a definition of 23 words after the
    repair), `16-pairio` r2 (TP6: 21 words).
  - *Grouping*: **r1 4/10, r2 4/10, r3 4/10**. A consequence row stays a topic of its own (`11-issen`, `15-voltair`,
    `20-lemma` every run; `14-code-four` and `16-pairio` r2) or joins another mechanism (`12-transload` r1, r3: the busy
    night's stop joined to *only a sample measured* rather than the forklift haul; `18-careforce` x3: the gaps joined to
    the voicemail retries, and r1-r2 the two systems rows kept apart). Held every run: `09-karsa`, `19-veles`, `payroll`.
  - *Stability*: **7/10** (`12-transload`, `16-pairio`, `18-careforce` moved).
  - *The persona's language*: **r1 28/34, r2 29/35, r3 25/33** headings with a trade word of the case and none of
    another's (needs 9/10) -- no heading carried another case's word; the misses carry none of the case's listed words
    (*Same facts typed three times*, *Fixes never written down*, *Fix depends on who is on shift*, *No answering aloud
    at speed*, *Failing examples gathered by hand*, ...).
  - *Spoken form*: **8 of 102 excerpts refused** -- all eight are the two fallback runs' (the fallback's excerpt is the
    row, no full stop); every excerpt of a reading that passed its check held.
- **match -- PASS.** Rung n=330 (reported): p50 2.5 s, p90 3.5 s, max 6.4 s, prose 0, 88 repair turns of the read.
  - *Right*: **r1 42/45, r2 44/45, r3 44/45** -- misses `11-issen` s1 r1 and `20-lemma` s1 r1 (the hit read as their own:
    *didn't say a single word out loud*, *it started refusing a bunch of normal refunds*), `12-transload` s3 r1-r3.
  - *Stable*: **43/45** (`11-issen` s1, `20-lemma` s1). *Cost on a topic*: **0 of 30**. *Other mechanism on none*:
    **r1-r3 9/10 each** -- the one miss `12-transload` s3 every run (*the frame kept misreading the big crated stuff ...
    so those went out on the paper size anyway* coded to *Billing off the paperwork*). *Unsure*: **0/45** each run.
  - *First-and-second coding agreement*: **110 of 112 atoms** (the baseline; no bar); 2 third codings.

### `make story-reads` (on the board by topic) -- FAIL on the rung alone

`runs/20261203T011004Z-story-reads/story-reads.md` (copy `story-reads-sheet.md`), 2026-12-02 20:10 ET, keel-cloud
`b5303e29` (`experience-read.md` sha256 `9b177fb2764a1ce0`, contract 114), 81 reads, 755,649 in / 27,398 out, **$1.79**.

- rung: n=81, p50 3.1 s, **p90 8.2 s** (the gate is 4 s), max 21.4 s, over 8 s 9, prose 0, errors 0 -- the nine slow
  reads are every read of three cases (`lien-carl-missing` 15.7-21.4 s, `dock-teresa-differs` 14.3-15.8 s,
  `lien-denise-same-all` 8.3-15.7 s), their output 285-361 tokens like the rest (median 345): the time is not the
  answer's length. (The run shared the machine with the `make unit` of T5; the reads are network calls.)
- accuracy: way **81/81**, hit **72/81**, own **75/81**, pain **81/81**; plan **72/81**; rule checks **324/324**.
- Against the 2026-11-30 baseline (81 reads, p50 2.1, p90 3.1, max 4.9, way 81, pain 81, hit 72, own 72, plan 69, rules
  81/81, refused 1) and 180's run (p90 2.9, hit 73, own 72, plan 73, refused 6): accuracy at or above, the rules whole;
  the rung slower. Refused by the guard **9**: all the lien board's cost question, Y1 (*their money* beside *you*,
  DRIFT #177 as before). Misses: `dock-dwayne-two-of-four` x3 and `dock-hamid-guess` x3 own; `dock-marcus-same-all`,
  `pay-p1-same-all`, `rest-luis-same-all` x3 each hit and plan.

## `make unit`

- The base (`32ed27b`, pristine, 19:36-19:46 ET): **127 failed, 6426 passed, 192 skipped** (keel-web and older cloud
  pins, none of this spec's).
- The branch (`fe7c364`, `KEEL_CLOUD_DIR` = the 308 worktree so 181's seam tests run; 20:02-20:10 ET): **127 failed,
  6452 passed, 192 skipped** -- the same 127 by name (0 new, 0 gone), +26 green (`tests/test_the_topics_back_test_181.py`
  24 at that commit, the re-cut 180 / 174 / film suites green). Without `KEEL_CLOUD_DIR` (master `14d61fef`, contract
  113) the 181 seam tests skip by name. The final run on `ab5cacd` (20:27-20:35 ET, `KEEL_CLOUD_DIR` set): **127 failed, 6452 passed, 192 skipped in 7m 56s** -- the base's 127 by name, 0 new, 0 gone.

## Judgement calls

1. **The shares are held on every run** (FR-3 *PASS iff, on every run*): a leg's *9 of 10* is 9 of the run's 10 cases
   (or 45 phrasings), each run; stability is across the runs.
2. **Atoms are known by their words** (`rows_expected[].match`, fixed before the run): a read row is mapped to the atoms
   whose words it holds; *no row holds a cost* adds the rule's own words (a wait, a delay, *takes long*, *prone to
   errors*). The split compared across runs is the multiset of atoms per row.
3. **The persona's language** is held by stem against each case's listed trade words (two or three a topic, disjoint
   across cases); a heading in good trade words not on the list counts as a miss -- the lists were not widened after.
4. **The consequence rows are limitations** in `rows_expected` (the spec's topics group *a consequence of another row's
   mechanism* with it); the run read several as costs or as topics of their own -- reported, not corrected.
5. **The opening and three answers were reworded before any paid run** (`d908524`, `fe7c364`): a clause that is no
   shortfall (*and shippers round down*, *the co-op has fifty thousand of them*, the MA *covering* both desks) or that
   a read could take for a limitation of its own; no expectation moved, no fixture touched after.
6. **The match leg's story prompt** is `SpokenCap.storyPrompt` on the case's circumstance and occasion (no occasion stem;
   the cloud builds it from the project's corridor), the gate's Yes the one answer.
7. **The stale-classes check** is now *a source newer than the newest class* (180's compared the HEAD commit's time,
   which a later tasks.md commit would trip); `make story-reads` keeps its `PLAN_CLASS` check.
8. **The one re-run**: the first start (20:04 ET) stopped on a harness bug in the atoms leg after 11 calls ($0.25); fixed
   (`cba63b7`) and run once whole. Nothing else was re-run.

## Commits

| Commit | What |
|---|---|
| `d71ff5f` | T0 this file, the eight tasks |
| `d1c896c` | T1 the ten fixtures |
| `21807a4` | T2 the seam, the runner, `make topics`, 14 tests |
| `f4c4ad1` | T3 the mirror of 113 / 114, 8 tests |
| `975853d` | T4 F4 on topics, 2 tests |
| `d908524`, `fe7c364` | T1 the fixture rewordings before any paid run |
| `cba63b7` | T6 the harness bug the first start found |
| (this) | T6 / T7 the sheets, DRIFT #179 / #180, this file closed |

Tasks: 8 of 8 `[x]`.
