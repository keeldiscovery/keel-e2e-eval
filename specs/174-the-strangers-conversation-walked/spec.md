# Spec 174 -- The walker speaks the stranger's conversation (keel-cloud 287, keel-web 283)

keel-cloud 287 (contract 98, master 2e385135) and keel-web 283 (building) changed what a stranger hears and does on the
AI link: the opening is one wording (*Hi! I'm Keel's AI research assistant. {First} is exploring a topic you may have
experience with. I'll briefly introduce the topic and ask you a few questions. There are no right or wrong answers. Just
share your experience. You can say the answer that fits or simply tap it.*); the story prompt's second sentence is *Tell
me how you did it, what got in your way, and what it cost you.*; after the story the player asks up to three follow-ups
served on the story window's `Transcript.storyFollowUps` (one per board limitation the story did not mention, *How do
you handle …?*; the way; one per board pain, *And …, how much does that cost you?*), each answered on its own `itemId`
by `transcribeAnswer`; the story's window and each follow-up's are closed by the red stop (`ai-stop`), never by quiet or
*Anything else?*; the film's pause / start-over sit top-right and stay after the end and there is NO Begin button (the founder, 2026-11-28
~14:20 ET: the player goes on by itself 1.5 s after the last frame; start over during that pause cancels the go-on); every
free answer (the story, its follow-ups, the rung's follow-up, numbers, amounts or hours) takes the record control and is
closed by the stop, never by quiet; the player's mark is
*Keel · AI research assistant*. The harness restates the old lines in `interviewer_fake.py` (the fake interviewer,
`opening`, `ANYTHING_ELSE`, `MARK`), `solution_surfaces.py`, `interviewer_screens.py` and the players' walks
(`film_strangers.py`, the s0xx journeys, `three_views.py`'s stranger legs, `vectors_screens.py` `MARKET_QUESTION`'s
neighbours), and the told-card judge reads `ExperienceTold` without the follow-ups.

## Rules
- **FR-1 The fake interviewer** (`interviewer_fake.py`): `opening` composes keel-cloud 287's one wording for every route;
  `MARK`; the story prompt's second sentence; `ANYTHING_ELSE` kept as a constant for the pre-283 players the matrix may
  still meet, no longer expected on the story. `solution_surfaces.py`'s `INTRODUCED` / `HOW_TO_ANSWER` follow.
- **FR-2 The walks.** Where a walk tells the story on the AI link, it presses the stop (`ai-stop`) when its words are
  in, instead of a close word or four seconds of quiet; it then answers each served follow-up (`storyFollowUps` read
  off the transcribe reply the harness records; the question text asserted against the fake reading's board) with the
  entry's scripted answer where the entry has one (the told-personas matrix's *different way / all limitations / a new
  one* answers), else a one-sentence answer that names the limitation, and presses the stop each time. A player with no
  `ai-stop` (pre-283) walks as before -- the walk reads the DOM, never the version.
- **FR-3 The checks.** The opening heard once as 287 composes it (every link kind); the story prompt's words; the
  follow-ups' count and order against the board and the story (none on a full story; a pending limitation first); the
  film's corner present after the end and no *Begin* (the walk waits for the player to go on by itself); the mark. The
  rung's follow-up and every number or amount window end by the stop too (the walk presses `ai-stop` after its words). The told card's reading shows each follow-up's
  verdict (`handled / not_applicable / hit`, `bites / minor / not_theirs`) once keel-web draws it (a later spec: the
  check is `skip` until then).
- **FR-4 The founder's dry run** serves no follow-ups: the dry-run walk asserts none.
- **FR-5 Nothing paid.** `make unit` green (no new red beside the known 89 of 172's line); the matrix's remote journeys run
  only on the founder's word against staging after both deploys.

- **FR-6 keel-web 283 as built** (master f04f8316): the stop is `ai-stop` inside `RecordControl` (`data-sound` marks the
  window open; the walks wait for it before pressing); an empty stop plays the didn't-catch line and reopens the window; a
  follow-up answered with silence twice moves on; the words that changed on the player: *Research interview* -> *Research
  conversation*, *Tap to hear the interviewer* -> *Tap to listen*, *{name} · AI interviewer* -> *{name} · AI research
  assistant*, *You ended the interview.* -> *You ended the conversation.*; *Take your time. Say "that's it"…* and
  *Anything else?* are no longer shown on free windows.

## Out of scope
The founder's beats (keel-web 285), the boxes (284), the film by one recording (286 / 289): their walker specs follow.
