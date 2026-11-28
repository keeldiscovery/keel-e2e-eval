# Tasks -- spec 174

Base: `origin/master` `cd49948` (spec 174 committed, amended to keel-web 283 as built). Built 2026-11-28 (16:36-17:20
ET) by a builder (Claude Opus 5.5) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-e2e-eval-174`, branch
`174-the-strangers-conversation-walked`. Nothing paid: no model, no key, no vendor, no stack, no `make eval`, no remote
journey, no network but `git push` of this branch. keel-web read from master `f04f8316` (283 merged; read-only),
keel-cloud from keel-cloud-docs master `37e62aef` (287 + 288 merged, contract 99; read-only), both through the
worktree's sibling links (`../keel-web`, `../keel-cloud-docs` -> the main checkouts).

- [x] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked -- the disk was full, below), the base's
  `make unit`, this file.
- [x] T1 FR-1 the fake interviewer: 287's one opening, the mark, the story prompt's second sentence, the three fixed
  follow-ups and the two frames, `ANYTHING_ELSE` kept for the pre-283 players; `solution_surfaces` follows.
- [x] T2 FR-2 / FR-6 the walks: the stop (`ai-stop`, after `ai-record[data-sound]`) on every free answer, the story's
  follow-ups answered one by one, the transcribe replies kept, the film's corner and no *Begin*; a pre-283 player as
  before.
- [x] T3 FR-3 / FR-4 the checks: the opening, the prompt, the follow-ups against the board and the story, the corner, the
  mark, the told card's follow-ups (skip); the dry run serves none; IM22 v21.
- [x] T4 FR-5 the tests on fixtures and fake pages, `make unit` after; this file's sections; DRIFT #152-#155.

## How each FR is met

- **FR-1 (keel-cloud 287 FR-1 / FR-3 / FR-4)** -- `harness/interviewer_fake.py`. `opening(first, ...)` composes
  `INTRODUCED` + *{First}* `EXPLORING` + `WHAT_HAPPENS` + `HOW_TO_ANSWER` on every route. The route arguments are kept
  for the callers. 101 / 194's composition is `opening_before_287`, its two sentences `*_BEFORE_287`.
  `spoken_opening(interview)` gives the OPENING clip's words a link serves: the one opening; on the solution link that
  opening plus `passages.opening`; None on the money link (spec 288's `MoneyLink`, spec 175's mirror). `MARK` is
  *Keel · AI research assistant* (`MARK_BEFORE_287`). `STORY_ASK` is *Tell me how you did it, what got in your way, and
  what it cost you.* (`STORY_ASK_BEFORE_287` *Tell us what happened.*). New: the three fixed follow-ups (`STORY_WAY`,
  `STORY_LIMIT`, `STORY_COST`), `MAX_STORY_FOLLOW_UPS` 3, `STORY_FOLLOW_UP_ORDER`, and the two frames `LIMIT_FRAME` /
  `COST_FRAME`. `fake_limit_question` / `fake_cost_question` restate `FakeStoryReadings.experienceRead`.
  `story_follow_up_kind` reads which slot a question is. `follow_up_answer` gives the stranger's answer.
  `story_follow_up_faults` holds a served plan to 287. `KINDS` carries `ClipKind`'s nine (272 / 286 / 287), and
  `PLAYER_LINES` is unspoken. `ANYTHING_ELSE` is kept with a note: it is for a pre-283 player only and is no longer
  expected on the story. `harness/solution_surfaces.py`: `INTRODUCED` / `HOW_TO_ANSWER` are the fake's, and
  `served_record`'s opening is `fake.spoken_opening`. The card's intro is held to the same.
- **FR-2 (keel-web 283 FR-2 / FR-3)** -- `harness/interviewer_screens.Player`.
  - `stop_drawn`, `record_control` and `press_stop`. `press_stop` waits for `ai-record[data-sound]`, clicks `ai-stop`,
    and is kept on `stops`.
  - `say(..., stop=None)` presses the stop after a final on any window that draws the control. That covers the story's
    follow-ups, the rung's follow-up, a number, and an amount or hours. `stop=False` holds it for a story told in parts.
  - `say_story` on the control says the parts with no done word, then presses the stop. It then runs
    `story_follow_ups`, which answers each `data-ask="storyFollowUp"` window by `answer_for(question, n)` and stops
    it, until *Got it. Thank you.* or the page moves on. The result carries `by` (`stop` / `done word`), `stopped`,
    `follow_ups` and `ack`.
  - `transcripts()` reads every `interview/transcribe` / `interviewer/transcribe` reply, `storyFollowUps` included.
    `served_follow_ups(story_item)` gives the story window's last list.
  - `wait_story_window` reads 274's status line or 283's record control.
  - The walks: `evals/three_views_strangers.link_walk` (the orb, the face, the film's strangers) passes the plan's
    scripted `follow_ups` and returns `transcripts`, `stops` and `served_follow_ups`. `harness/film_strangers` carries
    `follow_ups` from `PersonInputs.story_follow_ups` where an entry scripts them, and keeps `story_follow_ups` (served
    and asked) on the walk summary. `evals/interviewer_leg._Walk.story` (the S-0xx journeys) takes the stop path where
    the control is drawn. `_said_take` / `_recorded_take` (the rung's follow-up) take it too. A player with no `ai-stop`
    takes every old path unchanged.
- **FR-3** -- `three_views_strangers.conversation_verdict` / `conversation_checks` run on the orb and the face. They
  check:
  - the opening clip played once;
  - `gate.storyPrompt` ends on `STORY_ASK`;
  - the served mark;
  - the story closed by the stop, after a sound and with no done word;
  - the follow-ups held to 287's plan: at most three; limitations, then the way, then the pains; their own items; the
    frames or the fixed lines; `limitK` in the board's order; with `board_of(story)`, the fake reading's words where
    local; none owed on a story that told everything (`full`);
  - the questions asked as served, each stopped and written down on its own item;
  - *Got it* after the last.

  The opening's words are read off the orb's `speech_clip` row, local only. The told card's follow-up verdicts are a
  `skip` note (`TOLD_FOLLOWED_SKIP`). The film: `watch_film` reads its end through `_film_end`, which gives *Begin*
  before 283 or the player `ended` after it. On 283, `_went_on_by_itself` presses nothing and reads the corner.
  `went_on_ms` is held to `FILM_BEAT_MS` 1.5 s plus `FILM_GO_ON_TOLERANCE_MS` 4 s. The film check splits on `end_by`.
  The rung's follow-up and every number or amount window end by the stop (FR-2's `say`). IM22 v21
  (`interviewer_marks._the_storys_stop`): the record control's line in place of the status, no Save, the stop pressed
  once plus once per follow-up, the asked follow-ups the served ones, *Got it*, never classified, and the sent story
  the story's own words.
- **FR-4** -- `interviewer_leg._transcribed` keeps `storyFollowUps`. `dry_run_written_down` names a dry run that
  served or asked any follow-up. The dry run's story window is read by `wait_story_window`.
- **FR-5** -- `tests/test_the_strangers_conversation_174.py` (14 tests; fake pages, fixtures and the siblings' sources),
  plus the touched tests that pinned 101's / 266's / 274's words (124, 157, 160, 162, 167, 172, the interviewer marks
  and screens, the ladder, the version pins 074 / 076 / 089 / 099). No eval run, no model call.
- **FR-6** -- `ivs.MARK` / `MARK_TRY` / `face_mark` / `face_stage_label` *AI research assistant*; `ORB_STAGE_LABEL`;
  `MIC_BLOCK` *This conversation needs ...*; `AI_HEAD_WHAT` *Research conversation*; `TAP_TO_LISTEN`; `ENDED_NOTHING`
  *You ended the conversation.*; the old words as `*_BEFORE_283`. `RECORD_*`, `record_listening`, `FILM_CORNER`,
  `FILM_BEAT_MS`, `ASK_STORY_FOLLOW_UP`, `MAX_STORY_FOLLOW_UPS`. 157's selector list moved: `ai-film-begin` and
  `ai-story-ask` out; `RecordControl`'s four ids and `ai-film-corner` in.

## Selectors used

`ai-record` (and `[data-sound]`), `ai-stop`, `ai-record-time`, `ai-record-wave`, `.aiv-rec__line`; `ai-sheet[data-ask]`
(`story`, `storyFollowUp`) and its `.iv-q`; `ai-story-got-it` (`data-ack`); `ai-story` > `story-player[data-state]`,
`ai-film-corner` > `ai-film-pause` / `ai-film-again`; `ai-film-begin` only to tell a pre-283 player.

## Judgement calls

1. **Commit attribution**: the session's (Claude Opus 5.5) in place of the brief's *Claude Fable 5.1*, as keel-web
   283's and keel-cloud 287's builders did.
2. **The stop is pressed by `say` itself** on any window that draws the control. Every walk (the orb, the face, the
   film's strangers, S-0xx, the dry run) gets FR-2 without each call site knowing the window's kind. The rule is by
   shape, as 283's is. A story in parts holds the press (`stop=False`) until its last part.
3. **The follow-ups are answered inside `say_story`** (`answer_for`). Every story walk then answers them whatever
   called it. The kind is read off the question's words (`story_follow_up_kind`), because the page draws the question,
   not its kind.
4. **The scripted answers' shape**: `plan["follow_ups"]` is a list in the order asked, or a dict by slot (`limit`,
   `way`, `cost`). It is read from `PersonInputs.story_follow_ups` where an entry has it. No corpus entry has it today
   (the told-personas matrix is not in this repo), so every walk falls back to one sentence that names what was asked.
   That sentence has no digit and none of the fake reading's *hit* / *not theirs* words, so the fake reads it
   `handled` / `bites`.
5. **The board** for the question words is `film_told.board_of(interview.story)`. Where the served story carries no
   `limits`, the check is shape-only. The fake reading's exact words are held only on the local stack
   (`fake_reading=not run.remote`): a real model writes inside the frames, not these words. `full` (a story that told
   everything) is False on every walk today. No walk knows its story is full, so *none on a full story* is held in the
   unit tests only.
6. **The told card's truth stays the story said** (`film_told`, spec 171). The follow-ups' answers are kept on the
   walk summary but not judged until keel-web draws their verdicts (FR-3 skip; DRIFT #155 e).
7. **The film's go-on tolerance is 4 s past the 1.5 s beat.** The local stack's clock and the page's clip ends vary,
   and a film that has not gone on 5.5 s after its end is stuck.
8. **IM22 v21, not a new mark.** The story's mark has to read the stop to stay true on 283. This is a re-pin, so
   `INTERVIEWER_MARKS_VERSION` 20 -> 21, as 172 did for 274. The five version pins move.
9. **`ClipKind`'s nine added to `KINDS`** (272 / 286 / 287). This was a base red owed since 272. The ladder and 124
   tests now read the position by index. The player's six lines are `UNSPOKEN`, so they never break the spoken order.
10. **`vectors_screens.MARKET_QUESTION`'s neighbours** (named in the spec's intro) hold no stranger line: nothing there
    moved.
11. **The worktree's venv is the main checkout's, symlinked** (as 172's). The volume ran out of space (118 MB free)
    during the base run. That run was stopped, and the worktree's own 332 MB venv was replaced by the link. About 450 MB
    to 900 MB stayed free after that: the disk needs room.

## make unit

The main checkout's `.venv`, the siblings the main checkouts (keel-cloud-docs `37e62aef`, keel-web `f04f8316`):

- **Before** (base `cd49948` + T0; 16:39-16:46 ET): **118 failed, 6190 passed, 218 skipped, 5 errors**. That is not
  172's 89: keel-cloud moved 286 -> 288 (registry 9, contract 99, charge 25) and keel-web moved to 283 since 172's run.
- **After** (`c0d672b`; 16:59-17:06 ET): **105 failed, 6218 passed, 218 skipped, 5 errors**.
  - One red was new: `test_the_mirrors_of_263_167::test_the_faces_chip_checks_take_the_plate`. Its fixture rows read
    *Ada · AI interviewer*, held to `face_mark`'s new words. It was re-cut (file 22/22 green), so the branch stands at
    **104 / 6219 / 218 / 5 errors, no new red**. See *Final* below.
  - 14 base reds are gone. They are this spec's subject (283's / 287's words, the selectors, the kinds): 160 x2, 124,
    interviewer marks x4, interviewer screens x2, 159's words, 162's opening, 172's words, 157's selectors x2.
  - The 104 left are the base's. They are owed elsewhere:
    - keel-cloud 288 (spec 175's mirror): registry 9, contract 99, `TO_THE_FILM` *Let's first see the problem.*,
      charge VERSION 25, the beats;
    - the 154 / 13x mirrors;
    - the corpus / registry reads;
    - `test_instruction_spoken`'s 5 errors (the registry's invariants).

## Final

**Final** (the finished tree: the 167 re-cut, AGENTS.md, this file; 17:08-17:15 ET): **104 failed, 6219 passed, 218
skipped, 5 errors** -- every red a base red (`comm` against the base's list: none new); the spec's own 14 green.

## Commits
| Commit | Task | What |
|---|---|---|
| `569ebad` | T0 | this file's tasks |
| `8b75279` | T1 | the fake interviewer's words, the plan's faults, the answers, `ClipKind`'s nine; the tests that pinned 101 |
| `6096da2` | T2 / T3 | the stop, the follow-ups, the transcripts, the film's corner, the checks, the dry run, IM22 v21, 283's words |
| `c0d672b` | T4 | the spec's 14 tests, DRIFT #152-#155 |
| (this commit) | T4 | 167's chip fixture re-cut, AGENTS.md's spec 174 line, this file |

## DRIFT

`runs/DRIFT.md` (force-added):
- #152 FR-1 (cloud 287): the one opening, the prompt, the mark, the fixed follow-ups, `ClipKind`'s nine.
- #153 FR-2 / FR-6 (web 283 FR-2 / FR-3): every free answer closed by the stop; the follow-ups one window each; S-005's
  *Back in the hold* move still owed (#147).
- #154 FR-3 (web 283 FR-1): no *Begin*; the corner stays; on by itself after the beat.
- #155 not foreseen by the spec (below).

## What keel-web 283 does that the spec did not foresee

- keel-web's own test fake presses the stop 0.4 s after the words on a number's or an amount's window (`__manualStop`
  off). The harness's seam does not mirror that: the walk presses the stop itself, so 115's `__say` piece is held
  without the block's end.
- `ai-story-ask` is drawn nowhere (283 removed it from the sheet). `AI_LONG.ask` / `.status` stay as constants for a
  window that cannot listen. 157's selector list and 172's test moved.
- The film's `data-state` stays `ended` for the beat, which the walk reads as the end. keel-web's own two-speaker walk
  records `film` twice (playing, ended) where `film+begin` stood.
- A follow-up (the rung's or one of the story's) answered with nothing twice moves on, and an empty stop plays the
  didn't-catch and reopens the window. No walk says nothing into a stopped window, so neither is walked.
- The told card does not draw the follow-ups' verdicts (FR-3 skip).
- The money link's opening is not 287's one opening. It is spec 288's `MoneyLink` (`passages.opening` whole on a link
  that opens on the idea): `spoken_opening` returns None there, owed to spec 175.

## Open

- The walk of record (paid, on the founder's word, against staging after both deploys): nothing was run here.
- The S-005 / S-006 follow-up walk's *Back in the hold* (#147): 283's follow-up has no hold, and the move is owed to the
  next interviewer-leg spec.
- The 104 base reds (keel-cloud 288 / spec 175, the mirrors, the corpus).
