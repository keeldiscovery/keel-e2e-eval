# Spec 181 -- The topics back-test, and the mirror of keel-cloud 307 and 308 (contracts 113, 114)

The founder, 2026-12-02: *"the same limitation, multiple, but said in a different way ... read all the limitations,
extract key topics, and then add limitations underneath that"*; *"when they talk the limitation ... match it against
the topic rather than the sentence"*; *"we should be aware of the persona and the job they are doing, to ensure that
the topics are the same ubiquitous language which the person would use."* keel-cloud 307 (the atoms rule, the topics
reading at the confirm, one frame per topic; contract 113) and 308 (the board by topic, matched by mechanism, coded
twice, new topics from candidates, the told card by topic, the founder's Change; contract 114) leave their
instructions' back-test to this spec. The plan of record: https://claude.ai/artifact/ELAbBqgGFXQPQdKoDTTevo; the gate
agreed with him: about 40 phrasings from the nine holdout cases, at least 9 in 10 matched right, at least 9 in 10
stable over three runs, never a cost fused into a limitation. The model is spec 180 (`make story-reads`): requests
built exactly as the cloud builds them, rules as the gate, a sheet per run.

## Rules

- **FR-1 The fixtures.** `fixtures/topics/<case>.json`, one per holdout case (the nine: the gallery entries the
  holdout names, `quality/` is the source of each case's persona and trade) plus `payroll` (the 29 Nov words that
  showed the fault). Each holds: `person` (as 307 hands it: actor, actor_plural, job, occasion, circumstance, domain,
  titles), `act`, `steps`, `founder` {`short_answer`: the founder's spoken answer to *where does it fall short* as one
  run-on paragraph, with at least one restated limitation, one cost said inside a limitation and one consequence of
  another row's mechanism; `rows_expected`: the atoms a careful reader would write, each tagged `limit` | `cost`;
  `topics_expected`: the groups of atoms by mechanism, each with the words the heading must be made of -- two or three
  acceptable trade words, not a fixed heading}, and `strangers` (four to five phrasings a person in that trade would
  say, each tagged with the expected topic index, `none` (a limitation of their own), or `cost`; at least one per case
  is the same mechanism in quite other words, one is the same consequence of a different mechanism (expected `none`),
  one is a cost). About 40 to 45 stranger phrasings in all. Every line sounds like a person in that trade (the realism
  rule); no fixture carries a rule per trade; a fixture is never edited to pass -- a wrong expectation is corrected
  with a note in the sheet's head, once, before the acceptance run.
- **FR-2 The three legs, built as the cloud builds them.** `evals/topics.py`, `make topics` (`K=` a case needle, `N=`
  runs, default 3; `LEG=atoms|topics|match|all`; `DRY=1` prints every request and calls nothing), through the seam 180
  uses (keel-cloud's own classes at the sibling's sha; the instruction files read from the sibling; the charge row's
  `maxTokens`; Sonnet 5.5 medium, adaptive thinking, the tool offered, 120 s):
  - `atoms`: `story-turn.md` beat 3 on `founder.short_answer`, then `StoryChecks.clauseFaults` and the one repair turn
    as 307 FR-1 runs it. Result: the `limits` and `costs`.
  - `topics`: `STORY_TOPICS` on the case's `rows_expected` (the legs are scored apart: an atoms miss must not hide a
    grouping miss), then `StoryTopics.check`, the repair, the fallback.
  - `match`: `EXPERIENCE_READ` with the board by topic (308 FR-1) on each stranger phrasing set as a short story of
    that person, then `EXPERIENCE_CODE` twice and the third on a difference (308 FR-3), from the case's expected
    topics (again apart from the leg before).
- **FR-3 The sheet and the verdict.** `runs/<stamp>/topics.md`: per leg the rung line (n, p50, p90, max, prose), the
  marks, and per case per run the row (what was read, the mark, any fault or fallback). PASS iff, on every run:
  - atoms: **no row holds a cost** (a wait, a delay, *takes long*, *prone to errors*) -- 0 allowed; no row fails
    `clauseFaults` after the repair; the count of rows equals `rows_expected`'s limits in at least 9 of 10 case-runs;
    the same split across the three runs in at least 9 of 10 cases (stable = the same atoms by meaning, judged by the
    `rows_expected` tags, not by wording).
  - topics: `StoryTopics.check` clean without the fallback in every run (a fallback is a FAIL of that run); the
    grouping equals `topics_expected` (every atom with its expected fellows) in at least 9 of 10 case-runs; the same
    grouping across three runs in at least 9 of 10 cases; **the persona's language**: every heading carries one of the
    case's trade words and no word of another case's list -- at least 9 of 10 headings; every excerpt passes the
    spoken-form guard (the harness's Python model of the respondent-question refusals: one sentence, at most 20 words,
    no number the founder did not say, none of the refused characters).
  - match: the coded topic equals the expected one for at least 9 of 10 phrasings; the same answer across three runs
    for at least 9 of 10; **never a `cost` phrasing counted on a topic**; the *same consequence, other mechanism*
    phrasings land on `none` in at least 8 of 10; `unsure` at most 1 in 10; first-and-second coding agreement reported
    (no bar: the first number is the baseline).
  A FAIL names the case, the leg and the rule; nothing is scored around. Prose 0 and p90 <= 6 s on the two confirm-time
  legs (the founder waits on them), reported only on the match leg.
- **FR-4 The mirror of contracts 113 and 114.** The fake stack and the walkers follow the wire: `StoryView.topics`
  (`id, heading, definition, excerpt, rows`, then `theirs`, `tellers`); the told card's `limits.yours` by topic with
  `phrasings` and `unsure`, `limits.theirs` as new topics, `limits.candidates`; `POST story/topics`. The stub stories
  with a confirmed story gain topics; `harness/story_plan.py` asks the topics not hit by heading (`limitK` = the
  topic's index); `story-reads` (180) runs with the board by topic: its 27 cases' boards gain topics (one per row
  where the rows are already atoms), its expectations unchanged, its verdict rules unchanged -- a regression there is
  this spec's FAIL too. The contract pinned where 112 is (`grep -rn 112`). `make unit` green; DRIFT entries for
  anything the cloud's records (`specs/307-.../tasks.md`, `specs/308-.../tasks.md`: "Eval 181 must mirror") say that
  the harness could not hold.
- **FR-5 The film judge.** The film judge's read of a problem film (the criterion on the limitations) takes the
  topics where the story has them: one scene per topic, the spoken line is the topic's excerpt, **no two scenes say
  one mechanism** (the duplicate the founder saw), no scene speaks a cost as a limitation. The card's wording changes
  for that criterion alone; older films without topics are judged as before. No paid film walk in this spec.
- **FR-6 Cost.** The acceptance is ONE run of `make topics` (10 cases x 3 runs x the three legs, about 400 small
  Sonnet 5.5 calls, about $6) and ONE run of `make story-reads` (about $2) on the cloud master that carries 307 and
  308; the builder runs each once after that master exists, attaches the two sheets, and runs nothing else paid.
  Before that master exists the builder builds with `DRY=1` and the unit tests only.
- **FR-7 Rules.** No fixture, check or instruction change that names a trade as a special case: the persona is in the
  fixture, the rule is one. The nine are the holdout: nothing in keel-cloud's instructions may be tuned on these
  fixtures -- a FAIL goes back as a rule, and the fixtures' texts are never quoted into an instruction. Nothing names
  a real person.

## Out of scope

The told-personas matrix (memory `told-personas-matrix-2026-11-25`). A paid film walk. The slides' file gate
(keel-web 312). Embedding-based matching (declined in the design: meaning is read, not measured by distance).
