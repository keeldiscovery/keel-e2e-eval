# Spec 173 -- The problem's opening is the bridge line (keel-web 281)

keel-web spec 281 (2026-11-28): after the opener film the orb says *Let us start with the problem.* and goes to beat 1
by itself; nothing listens on the start screen; the begin screen (a resume) goes straight to the beat. The walker and
the three-views leg still expect *Ready? I am ready when you are. Let us start with the problem.* and feed four
seconds of silence to open beat 1.

## Rules
- **FR-1** `harness/story_screens.py`: `STORY_READY` becomes `STORY_BRIDGE = "Let us start with the problem."`; the
  opening walk (`open_start`) no longer feeds `silence()` before `wait_path(r"/define/story/\d$")` -- the page moves on
  by itself; the snapshot of the start screen still carries the bridge as its `question`.
- **FR-2** `evals/three_views.py`: the opening check reads `ss.STORY_BRIDGE` and its words say *the bridge* instead of
  *Ready? and the quiet*.
- **FR-3** `tests/test_three_views_157.py`: the line list names `STORY_BRIDGE`.
- **FR-4** Nothing else: the beats, the boxes, the money replay's `silence()` (its own yes-or-silence wait stays) are
  untouched. No paid run.
