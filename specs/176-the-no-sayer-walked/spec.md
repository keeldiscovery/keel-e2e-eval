# Spec 176 -- Mirror of keel-cloud 292 / keel-web 291 (contract 103): the window said, every follow-up in the answers, the No-sayer walked

keel-cloud 292 (master 1840b36f, 2026-11-29 09:16 ET; record `/Users/athulrajeev/Documents/projects/keel-cloud-docs/specs/292-the-no-sayer-heard-whole/tasks.md`)
and keel-web 291 (master 4ea4dacb, 10:14 ET; record `/Users/athulrajeev/Documents/projects/keel-web/specs/291-the-no-sayer-heard-whole/tasks.md`).
The founder, 2026-11-29: *"test like the person saying no for all the dimensions, and the audio has it, and the answers have it."*

## Rules
- **FR-1 The window on the wire.** Wherever the harness transcribes on a free window (`harness/story_screens.py` wire
  tellings, `harness/interviewer_fake.py`, the respondent walks): `window` = `story` on the story after the gate's Yes
  (itemId the gate's, maxSeconds 120), `story_follow_up` on a story follow-up (itemId the follow-up's), `follow_up` on a
  rung's why; NOTHING else sends one (the mic test, the pilot ask, the screener, the check). The wire checks assert it
  (`windowsSaid`); a page that forgets the window loses the story -- a check names it.
- **FR-2 The answers block.** `InvitationDetail.interview.followUps` `[{dimension, question, text, apart}]`: read by the
  three surfaces' checks (`three_surfaces.py`, the told card, the Insights quotes); the audio timeline's `story` part
  only where a story was told; a No-sayer's parts are `[gate, follow_up, question, follow_up]`.
- **FR-3 The two walks (the founder's acceptance).** `evals/three_views.py` on the local stack with the fake interviewer,
  Keel's AI off (fake readings; nothing paid), a problem study of the payroll entry: (1) a person who says No at the gate
  and *None of these* on Importance; (2) a person who says Yes, tells the story, *Now and then* on Frequency, two other
  rows on Importance. For each: the audio tab (`[data-testid=player-chips] button`) carries every follow-up asked, in the
  order walked, with its question (the timeline part's) and one recording with words; (1) has no *Their story* chip and
  no story part; the answers tab lists every follow-up under its row -- `[data-testid=answer-gate] +
  [data-testid=answer-follow-up][data-dimension="problem.prevalence"]`, Importance's inside its `answer-item` block, each
  `Keel asked{question}They said{text}` with a `play-mark` where audio is kept; the mark press moves `data-tab` to
  `audio` and plays `/v2/clips/{clipId}` of the matching part. Walk (2) asserts the two owed follow-ups asked and the
  third stored `notSent`, and the report names `MAX_FOLLOW_UPS = 2` for the founder's decision. The log shows the mic
  test written down against the gate's item and never `item=story`. The respondent instruction files' sha256 unchanged.
- **FR-4 Unit.** `make unit` green against the re-measured base; the new checks named.

## Out of scope
The follow-ups' wording and the judge (spec 177).
