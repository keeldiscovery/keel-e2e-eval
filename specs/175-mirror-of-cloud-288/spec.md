# Spec 175 -- Mirror of keel-cloud 288 (contract 99): registry 9, Commitment retired, the six beats, the links' new lines

keel-cloud 288 (master 37e62aef, 2026-11-28 ~16:35 ET) changed what the harness restates and counts. Its write-up:
`/Users/athulrajeev/Documents/projects/keel-cloud-docs/specs/288-every-pain-every-limitation-the-moment-in-beat-two/tasks.md`
("Every changed fixed line" and "What keel-web must follow"). The web side (keel-web 284, 285, 288) follows in its own
walker specs; this spec mirrors the CLOUD: the registry, the counts, the fixed lines, the beats, the wire.

## Rules
- **FR-1 Registry 9, Commitment retired.** `instructions/registry.py`: `commercial.commitment` is gone from the registry
  the cloud exports (version 9, `REGISTRY_288 = 9`); the invariants read a registry at or past 9 with COMMERCIAL = 5
  (Existing sacrifice, Price, Ability to pay, Buyer and payer, Purchase friction), the way `is_269` / `PER_VECTOR_269`
  read Current solution's retirement (a `PER_VECTOR_288` / `PER_PART_288`; the money study asks five, the person's Part 3
  three); the "none on the gate or Commitment" invariants hold for the gate alone where Commitment is absent; a registry
  before 9 is read as before. Buyer and payer's option rows: at most 9 words (was 4).
- **FR-2 The counts and the scores.** `instructions/score.py`, `brief_facts.py`, `step_cost.py`, `marks.py`,
  `evals/scope_marks.py`, `evals/corpus_scenario.py`, `evals/backtest.py`, `instructions/cloud_corpus.py`: where a
  Commitment row, bar or template is expected, it is expected only on a registry before 9; on 9 the brief has no
  Commitment row, the bars are four, the money verdict counts five. The golden corpus results the cloud now reads
  through the retirement: 05-paidly's decision NOT_YET (was BUILD_BUT_CHANGE), 06-repeatline's money verdict
  TOO_FEW_TO_CALL (was PEOPLE_DISAGREE); the harness's expectations follow where they pin those. No corpus file is
  revised.
- **FR-3 The six beats.** `harness/story_screens.py`, `evals/three_views.py` (and its report): beats are 1..6; beat 6 is
  the role's other tasks (*Besides this, what else do they have to do in their role? Name two or three.*); the old beat 6
  (*When does that come up?*) is gone; beat 2 may answer with *And when does that come up for them?* and stay on 2 (the
  walk answers it with the entry's moment, then goes on); `/turns/7` is refused (422). The checks: "beat 6 asked only
  where owed" becomes "beat 2 asked the moment where the words named none"; beat 7's checks move to beat 6. The boxes:
  `costs` is a list (every cost drawn), `limits` uncapped, no word cap on any row: the box checks count rows, never
  words, and the readbacks' *…; and N more.* form is accepted (beat 3's *I kept the four limitations …* is gone; beat 4's
  *Which one should the strangers be asked about?* is gone: *I heard two: a; b.*).
- **FR-4 The links' lines.** `harness/interviewer_fake.py`, `harness/solution_surfaces.py`, `harness/vectors_screens.py`,
  `evals/three_views_strangers.py` (`SCREEN_CHECKS_260` and the solution/money legs), `evals/interviewer_marks.py`:
  solution link: *{founder} believes {people} have a problem when they {task}.* -> *{founder} has been talking to
  {people} about {doing the task}.* (split past the cap: *{founder} has been talking to {people}. It comes up when they
  {task}.*); *First, one question.* no longer said; *Let us see it.* -> *Let's first see the problem.*; the plate: *Now
  {founder} has built {name}.* -> *{founder} has built {name} for this.*, *and believes it solves this. Let us see.* ->
  *Let's see how it works.*; the copilot's first person follows (*I have been talking to …*, *I have built {name} for
  this.*). Money link where the idea's film is built: the decision-maker's opening (cloud 288 FR-11's words), *First, a
  quick check that this is for you.* where the check comes first, the same person's line *{founder} has been talking to
  {people} about {doing}, and has built {name} for it. Let's see it, then a few questions on the money side.*, the
  plate's two lines, then *Then I'll ask you {n} questions on whether it would be worth paying for.* (*one question* for
  one) in place of the idea paragraph and *Last, the money side. N questions.*; `Idea.belief` not said; the pilot ask
  on the decision-maker's link too. `passages.opening` whole, `passages.toTheFilm` null, `passages.afterTheFilm` the
  count, where `plate` is served. The persona refusal: *… needs that person's job title* / *name their job title, e.g.
  'CFO'*.
- **FR-5 The wire.** `harness/vectors_script.py`, `harness/corpus_script.py` and the money corridor walks: who decides
  sends the title alone (`decider.role` optional; the cloud derives *the {title}*); Buyer and payer is written by
  `PUT calibration/COMMERCIAL/buyer-payer {expectedRevision, text}` -> `{revision, rows, decidesAlone, roles}` where the
  walk goes through the founder's screens as keel-web 284 FR-12 draws them (until then the script's PUT of the list
  stays); `GET calibration/COMMERCIAL/purchase-steps` -> `{proposedSteps}` (4-6, up to 6 words) is read where the walk
  reaches Purchase friction; the calibration PUT takes at most five answers; the Commitment step is not walked.
- **FR-6 Nothing paid.** `make unit` green beside the known reds of 172's line (no new red of this spec's); DRIFT items
  numbered on from 174's; the remote journeys only on the founder's word against staging after both deploys.

## Out of scope
The founder's screens as keel-web 284/285/288 draw them (their walker specs follow each web merge); the film redraw by
one recording (cloud 289 / web 286); the told card's several pains (cloud DRIFT).
