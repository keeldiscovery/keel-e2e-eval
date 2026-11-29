# Spec 177 -- Mirror of keel-cloud 293 (contract 104): the follow-ups' new lines, the cards, and the judge of every follow-up heard

keel-cloud 293 (master 0736daea, 2026-11-29 10:42 ET; record
`/Users/athulrajeev/Documents/projects/keel-cloud-docs/specs/293-the-follow-ups-say-the-answer-back/tasks.md`: "Every line as
filled", "Eval 177 must mirror"). The founder, 2026-11-29: *"ensure that we put a check to ensure that the follow-up question
makes sense."*

## Rules
- **FR-1 The lines.** `instructions/spoken.py` and the corpus mirrors: every follow-up block's `text` = `spoken` with its
  placeholders (`{their_answer}`, `{job}`, `{task_ing}`, `{name}`, `{their_pick}`, `{their_next}`, `{own_short}`,
  `{the_setup}`, `{band}`) and its `fallback` (and `also.fallback`), Importance's `several` / `none`, Adoption friction's
  `shorter`; `named` gone; registry VERSION 10 (`REGISTRY_293 = 10`). What the harness expects on the wire:
  `FollowUpQuestion.text` = the filled line (the fallback where the sense check fails -- Lullaby's Compatibility line
  will), `Interview.followUps[].spoken` = the fallback, the detail's `followUps[].question` and the timeline part = the
  stored filled line, `clip` a `/v2/clips/{id}` clip on the fake stack; the log lines `follow-up spoken:` /
  `follow-up fallback:`.
- **FR-2 The cards.** `quality/readers/dimensions.md` carries section 7 (the follow-up) on the nine cards exactly as the
  cloud's `dimension-cards.md` now does (sha256 `a679faf01cfaafdaa93e4dae1e67ca6a712fc651552a46d9981a02b6c540c9a3`);
  `quality/cards.py`'s digest moved; the cloud re-vendors nothing (the two files equal).
- **FR-3 The judge.** `make follow-ups-judge`: a scripted walk on the local stack (the fake interviewer; Keel's AI for the
  judge alone, Sonnet 5.5 medium, about $1) of a person against on every rung of the three stages -- No at the gate; Yes +
  Now and then + two other rows; No on Compatibility, Relative advantage, Adoption friction; a band below the price, Someone
  else had to agree (against the lock), a long time band -- over the payroll entry and one more (Lullaby); every
  follow-up the person heard (`FollowUpQuestion.text`, and the clip's words where the fake voice keeps them) read by the
  judge against the answer just given, marked on four rules -- one question; says the answer back; every sentence under
  20 words; makes sense as the next thing a person would ask -- pass / fail with the reason, one sheet
  (`runs/<stamp>/follow-ups-judge.md`) the founder reads. A fail is a defect of keel-cloud 293: named in the sheet and in
  the hand-back, never scored around.
- **FR-4 Unit.** `make unit` green against the re-measured base; the mirrors' tests moved; the judge's reader has a test
  on a canned sheet (no model).

## Out of scope
The No-sayer walks (spec 176); the cap of two.
