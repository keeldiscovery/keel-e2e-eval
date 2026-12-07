# Spec 182 -- The told scenarios, end to end

The founder tested these by hand on staging on 2026-12-06 and wants them guarded forever: a PERMANENT end-to-end test
that walks one PROBLEM study on a live Keel (the staging twin, `PROFILE=remote`) through six scripted strangers and then
asserts what the founder's results show. Its first run against staging is the verification of the day's batch
(keel-cloud 323-332, contract 124; keel-web 325-329; staging tag `1a4808c`).

## The case

The dock / transload case -- back-test entry `12-transload` (keel-cloud `canon/designs/measured-beliefs/backtest/`):
shipments at an LTL cross-dock go out billed by the declared size because only a sample is re-measured. The founder's
way: a sample through the dimensioning station, the rest billed by the paperwork. The founder's cost: billed short, the
trailer space given away.

## Rules

- **FR-1 The founder on Keel's door.** A stub identity outside `fake-for` (`@keel-backtest.test`, as the film walk's
  paid founder), signed up through `/signup` (`aiPath` KEEL); a PROBLEM project made on the wire; the founder's seven
  beats of keel-cloud 319 told on the wire as the page sends them, led by the served `next` (`StoryWire`,
  `told_scenarios.FOUNDER_BEATS`, the case's words after the entry); the boxes' yes; the build waited
  for; the window, the calibration and the ready page's lock (`film_strangers.lock_project`); the questions READY. No
  second walker: the film walk's founder, the 161 wire helpers for the strangers.
- **FR-2 Six scripted strangers, typed.** Six TEXT links (`invitations/batch`), one a stranger, answered on the wire as
  the page sends them: the interview read, the gate's Yes, the story typed, Frequency's five, Importance, the follow-ups
  asked on the route with the rungs already asked (after Frequency's answer, then at the end, until 204 or three) and
  answered typed, the response posted. Each sounds like a dock supervisor; every story but the fifth is anchored to ONE
  dated occasion (the scripts are `evals/told_scenarios.STRANGERS`, quoted below).
  1. **Reinforce** (Marcus Bell; Most times; the own row): *"Last Tuesday, second shift, the 1st. We ran maybe one
     pallet in ten through the dimensioner down at door one and billed everything else off the bill of lading, same as
     every night. Every skid I sent meant a forklift hauling it clear across the dock and back, so the doors backed up,
     and by nine we just stopped sending freight to the frame. Most of it went out billed at whatever the shipper
     declared, so we billed it short and gave away trailer space we never got paid for."*
     Expect: counted (ANCHORED, boxes not guessed), tellers +1, `wayMatch` same and the founder's way count +1, a
     founder's limitation hit, the same cost (`painMatch` same, the founder's pain count +1), no new topic, way or pain
     of theirs.
  2. **New limitation** (Rosa Delgado; Every time; the own row): *"Thursday night, the 3rd. I sent a handful of skids
     through the frame at door one and billed the rest off the paperwork like always. One shipper's pallet was declared
     at four feet and it was way taller than that, and when I went to rebill it there was no photo and no record of what
     that pallet looked like when it left our dock, so I had nothing to show them. We billed it at the declared size and
     ate the difference."* Expect: a limitation of their own read (`ownLimits` holds *photo* / *record*); new limitations
     found 1 or more -- a topic of theirs (`told.limits.theirs`) new with this stranger, count 1, its phrasings holding
     their key noun (keel-cloud 323 FR-3).
  3. **New cost / pain** (Teresa Okafor; Now and then -- its why answered; the own row): *"Monday the 23rd of November,
     day shift. We measured a sample at the dimensioner and billed the rest by the bill of lading. One we did catch got
     rebilled higher, and three weeks later the customer disputed the charge, it went back and forth with their freight
     payment people, and in the end we issued them a credit for the whole correction. Hours of my time on the phone for
     nothing."* Expect: `painMatch` differs; a new pain row of theirs (`told.pain.theirs`), count 1, holding *credit* /
     *dispute* (323 FR-1, FR-2).
  4. **New way** (Dwayne Pruitt; Most times; the own row): *"Last Wednesday, the 2nd, second shift. We don't go by the
     paperwork at all. There's a dimensioner at door twelve only, so whatever crosses near twelve gets cubed there, and
     everything else my guys size up by eye and write the size on the label themselves. The far doors got slammed and
     nobody walked freight down to twelve, so a lot of it went out sized by eye and billed short."* Expect: `wayMatch`
     differs; an extra line under *How they do it today* (`told.way.theirs`) count 1 holding *eye* / *dimensioner* /
     *twelve*, and the ways panel (`Overview.ways`) a group not the founder's with count 1 of the stories read (*1 of N
     said this way*); still asked Frequency (its answer on the record); the Frequency question names what goes wrong.
  5. **General answer** (Hamid Rahimi; Every time; the own row): *"It happens all the time. We usually run what we can
     through the frame and the rest goes on whatever the shipper wrote. On busy nights it's worse. That's just how
     cross-docks work, every terminal I've been at does it the same."* Expect: GUESSED; `told.guessed` +1; tellers and
     every count unchanged; no new row of theirs.
  6. **Follow-up** (Angela Moretti; Every time; *None of these* on Importance -- the thin answer): *"Friday the 4th,
     night shift. A few skids through the frame at door one and the rest billed off the bill of lading. The forklift run
     to the frame backed up two doors, so we quit sending freight down there by midnight, and the oversized stuff went
     out billed at the declared size."* Why on Importance: *"Honestly, getting the shippers to put the right size on the
     paperwork the first time, so I'm not chasing corrections all week."* Expect: the route serves the Importance
     follow-up; the response holds it answered; the record's `interview.followUps` carries it with the stranger's words;
     no more than three follow-ups asked or recorded (keel-cloud 327).
- **FR-3 Judged on the change.** After each stranger the founder's results are read once settled (the anchoring, the
  boxes, the ways not GROUPING, no limitation of their own left a candidate, no Insights line GROUPING; at most 300 s)
  and kept as a snapshot; a scenario is judged on its snapshot against the one before it, so nothing one stranger said
  is credited to another. Through the API alone (`GET standings` -> `facts.problem.told`, `GET overview` -> `ways`,
  `GET invitations/{id}` -> `experience`, `interview.anchoring`, `interview.followUps`, `interview.items`).
- **FR-4 The link.** Read on the first stranger's link: the story ask holds *Tell me when it was, how you did it, what
  got in your way, and what it cost you* (325, by its four parts, wherever served); the Frequency question opens *How
  often*, ends on its question mark, is neither 269's frame nor the job as a goal, and names what goes wrong -- a stem
  of billing / declared / paperwork / lading / short / bigger (328; by meaning, loosely, never the exact words).
- **FR-5 Robust to model wording.** Structure, counts, the guess flag, and the stranger's key noun inside the new item's
  words; never a model's sentence. A product fault is a finding, never coded around; no assertion weakened to go green.
- **FR-6 The rest of the day's build.** The registry export's `plain_name` (keel-cloud 332, registry 11) is read beside
  `name` (`instructions/registry.Dimension.plain_name`; the parser already accepted it -- invariant 0 refuses only the
  gone keys). keel-web 326's result-card ids: the back-test's card readers read `dimension-count` per row, the line
  under the chart (`dimension-under`, `-needed`, `-expectation`, `-more`), `card-founder-mark` and the people's tone and
  quote; the gone ids read null on a 326 page and fail nothing (no walker asserted them).
- **FR-7 Unit.** `make unit` green against the base: the new rules held without a stack
  (`tests/test_told_scenarios_182.py`), 0 new failures.

- **FR-8 The Insights topics (amendment, 2026-12-06 night; keel-cloud 334, contract 125).** After the six, the
  Insights wire (`GET standings` `insights[]`) read once no card is GROUPING (up to 180 s); per dimension its status,
  state and every topic of `notWorking` (`name`, `what`, `count`, `of`, `source`, the people's quotes), judged
  (`evals/insight_topics.topic_faults`): the name 1 to 8 words, no digit, not a sentence, sharing a word with its
  quotes; `what` ONE sentence ending in a full stop, at most 25 words, no advice or word to the founder (334 W3's list),
  no number its people did not say, sharing a word with its quotes; every topic has people, every person AGAINST.
  Then two more strangers on new links, both *None of these* on Importance: Luis Ortega (*"Getting the shippers to
  write the real size on the bill of lading in the first place, so we're not stuck chasing corrections."*) must JOIN the
  follow-up stranger's topic (the same name and sentence, count + 1, no topic added); Priya Natarajan (*"Getting the
  yard driver to spot the empty trailers at the right doors before the shift starts, instead of hunting for them all
  night."*) must make a NEW topic of one while every earlier topic keeps its exact name and sentence (334 FR-2a). Part
  of `make e2e-182`; `KEEL_182_PROJECT` + `KEEL_182_FOUNDER` run it alone on a study already walked.
- **FR-9 The price wizard's money studies start on a solution (amendment, 2026-12-07; keel-cloud 340, contract 127).**
  `make e2e-339` (`evals/e2e_339_price_wizard.py`, `evals/price_wizard.py`; committed on this spec's branch at
  `e887127` with no eval spec of its own, so it is recorded here, beside the walk whose founder beats it tells) created
  each of its three COMMERCIAL studies name-only: a problem parent plus `offerName` (keel-cloud 263 FR-10). keel-cloud
  340 removes that create (`CreateProjectRequest.offerName` gone; a problem parent is 422 `NEEDS_SOLUTION_PROJECT`).
  The walk now makes each money study the one way left, on the wire, under the study's own founder:
  1. `POST /v2/projects` scope PROBLEM; its story told by `tell_by_next`, `story/confirm`, the build waited for, the
     window stored (`PUT context/window`) -- as before;
  2. `POST /v2/projects` scope SOLUTION, `parentProjectId` the problem (lineage names it); its idea told by
     `story_screens.IdeaWire` in the entry's own words (`film_frames.entry_idea_beats`, the one rule every walk uses):
     `story/confirm` (the stamp), `PUT idea/brand`, the four `PUT idea/turns/{n}`, `POST idea/confirm` (the agreed idea
     keel-cloud 261 FR-1 asks for). Nothing more on the solution: its build is not waited for, no pilot answer, no
     calibration, no lock (keel-cloud's `requireSolutionParent` reads only the idea's `confirmedAt`);
  3. `POST /v2/projects` scope COMMERCIAL, `parentProjectId` the solution, no `offerName` (lineage names both); the
     rest of the walk as before. The idea's name the money study reads (`GET idea`: `shortName`, else `name`, as
     `VectorCorridor.ideaName`) is the name the composed sign-off is held to (`price_wizard.composed_sign_off(...,
     name=)`; no default name).
  One path: no name-only create, no fallback to it, no flag. Three founders still (a Keel's-AI founder's 2,000 credits
  buy one lock and a money study's parent must be the founder's own), so three problems and three solutions, none
  locked, none deleted. Acceptance: `tests/test_price_wizard_339.py` holds the three create bodies (SOLUTION on the
  problem, COMMERCIAL on the solution, no `offerName` key anywhere), the lineage check (a COMMERCIAL lineage that does
  not name the solution, or names the problem with no solution, is a fault), the idea's name as the corridor reads it,
  and the sign-off composed with the served name; `make unit` adds 0 failures. The live run (`make e2e-339
  PROFILE=remote`) reaches the price wizard on all three studies with no 422 on the money create.

## Running it

`make up PROFILE=remote && make e2e-182 PROFILE=remote` with `KEEL_REMOTE_WEB_URL` and the gate pair in the shell
(README's *remote profile*). PAID: Keel's own AI on the twin (the story, the film's pictures, the questions, six readings,
the groupings), about $2; it writes one founder, one project and six answers to the twin and deletes nothing. Never in
`make eval`, `make unit`, the matrix or a schedule (no `test_*.py`, marked `live`). Report: `runs/182/<stamp>/report.md`.

## Out of scope

The orb and the face (the strangers type); the solution link's Compatibility No that ends the questions (`endsOn`);
re-cutting the older mirrors that still pin two follow-ups (`three_surfaces.MAX_FOLLOW_UPS`, specs 075 / 161 / 176) --
a mirror spec of keel-cloud 327 of its own.
