"""Spec 183 FR-4: keel-cloud 349's `StoryFollowUps.plan` and `refusal`, rule for rule, in Python -- the plan the cloud
WOULD make from one experience read, so an instruction-level read can be held to the rules without the stack.

Ported from `src/main/java/com/keeldiscovery/cloud/application/StoryFollowUps.java` as spec 349 leaves it (keel-cloud
master `a2b5eac7`, contract 133). The guard's helpers (`StrangerGrammar.fault` Y1-Y7, `SpokenForm.words`, `quotes`)
are spec 180's port in `harness/story_plan.py`, reused, not copied: `StrangerGrammar.java` and `SpokenForm.java` are
unchanged between `93be24e7` (the port's base) and `a2b5eac7`. Spec 180's `story_plan.plan` (keel-cloud 298, the cap of
three) is left as it is for spec 180's back-test, whose expectations were written to 298.

The plan (spec 349 FR-3), no total cap:

1. the way unknown (`way` null) and not yet asked -> `STORY_WAY` ALONE; asked and still unknown -> nothing (a guess);
2. another way (`way_match` differs) -> never a board limitation, never the board's cost: `own_limits` empty and no
   k-less limitation asked -> the reading's `way_question` (refused or missing: `STORY_LIMIT`); then `pain` null and no
   cost asked -> the reading's `way_cost_question` served as kind `cost` with no `costK` (refused: `STORY_COST`);
3. the founder's way -> for each k of `top_limits(board)` (the founder's topics by `rank`, at most two; on a board of
   rows the first two rows) not in `limits_hit` and not asked: `limit_questions[k]`; a refused one `STORY_LIMIT` once
   (unless a k-less limitation was asked) and no further; a board with no limitation, nothing hit and none named:
   `STORY_LIMIT`; then, where `pain` is null or `pain_match` differs and no cost was asked, ONE cost question:
   `cost_questions` k 0 (refused, or a board with no cost: `STORY_COST`).

The longest plan is `LONGEST` = 4 (the way, then two limitations and the cost on the second round). Nothing here
calls a model or the stack.
"""

from __future__ import annotations

from dataclasses import dataclass

from harness import story_plan as sp

#: `StoryFollowUps.LONGEST` / `TOP_LIMITS`.
LONGEST = 4
TOP_LIMITS = 2
#: The wire kinds and the guard's own kinds (`WAY_QUESTION`, `WAY_COST_QUESTION`: never on the wire).
LIMIT, WAY, COST = sp.LIMIT, sp.WAY, sp.COST
WAY_QUESTION, WAY_COST_QUESTION = "way_question", "way_cost_question"
#: `PassageComposer.STORY_WAY` / `STORY_LIMIT` / `STORY_COST` (spec 349 FR-4: the present tense).
STORY_WAY = "How do you do it today?"
STORY_LIMIT = "What gets in your way?"
STORY_COST = "What does it cost you?"
FIXED = {LIMIT: STORY_LIMIT, WAY: STORY_WAY, COST: STORY_COST}
#: `SpokenCap.STORY_PROMPT` (spec 349 FR-1).
STORY_PROMPT = "Tell me how you do it today, what gets in your way, and what it costs you."
#: The frames.
LIMIT_FRAME = sp.LIMIT_FRAME
COST_OPENS, COST_CLOSES = sp.COST_OPENS, sp.COST_CLOSES
WAY_OPENS, WAY_CLOSES = sp.WAY_OPENS, sp.WAY_CLOSES
WAY_COST_CLOSES = ", what does it cost you?"
DIFFERS = sp.DIFFERS

#: The guard's reasons, the Java's own strings.
NO_QUESTION, NOT_ONE_QUESTION, OVER_WORDS = sp.NO_QUESTION, sp.NOT_ONE_QUESTION, sp.OVER_WORDS
A_NUMBER, REFUSED_CHARS, FOUNDERS_NAME = sp.A_NUMBER, sp.REFUSED_CHARS, sp.FOUNDERS_NAME
NOT_LIMIT_FRAME, NOT_COST_FRAME, NOT_WAY_FRAME = sp.NOT_LIMIT_FRAME, sp.NOT_COST_FRAME, sp.NOT_WAY_FRAME
NOT_WAY_COST_FRAME = "not 'When you ..., what does it cost you?'"
GRAMMAR, QUOTED = sp.GRAMMAR, sp.QUOTED


@dataclass(frozen=True)
class Planned:
    """`StoryFollowUps.Planned`: the kind on the wire, the board's limitation or pain it asks about (None on a fixed
    line and on the other way's questions), the words, whether the reading composed it."""

    kind: str
    limitK: int | None
    costK: int | None
    text: str
    composed: bool

    @staticmethod
    def fixed(kind: str) -> "Planned":
        return Planned(kind, None, None, FIXED.get(kind, STORY_COST), False)

    def as_dict(self) -> dict:
        return {"kind": self.kind, "limitK": self.limitK, "costK": self.costK, "text": self.text,
                "composed": self.composed}


@dataclass(frozen=True)
class Refused:
    """One question of the reading the plan consulted and the guard refused (the fixed line said in its place)."""

    kind: str
    k: int | None
    reason: str
    question: str | None


def plan(result: dict | None, board: dict | None, founder_first: str | None, story: str | None,
         asked: list | tuple = (), refused: list | None = None) -> list[Planned]:
    """`StoryFollowUps.plan(result, board, founderFirst, story, asked)`. `board` is the harness's board (`limits`
    as the context's view, plus each topic's `rank` where the board is by topic -- see `top_limits`); `asked` the
    follow-ups already served on this story, each a dict with `kind` and `k`. `refused`, where handed a list, collects
    a `Refused` for every question the plan consulted and the guard refused (the Java logs nothing per question)."""
    if result is None:
        return []
    refused = refused if refused is not None else []
    served = [one for one in (asked or []) if isinstance(one, dict)]
    way_asked = any(one.get("kind") == WAY for one in served)
    general_limit_asked = any(one.get("kind") == LIMIT and _k(one.get("k")) is None for one in served)
    cost_asked = any(one.get("kind") == COST for one in served)
    planned: list[Planned] = []
    # 1. the way unknown: alone; asked and still unknown, nothing more (a guess, spec 349 FR-2)
    if _text(result.get("way")) is None:
        if not way_asked:
            planned.append(Planned.fixed(WAY))
        return planned
    limits = sp.board_limits(board)
    hit = sp._indexes(result.get("limits_hit"))
    limit_questions = sp._questions(result.get("limit_questions"))
    own = result.get("own_limits")
    own_said = isinstance(own, list) and len(own) > 0
    pain_said = _text(result.get("pain")) is not None
    if result.get("way_match") == DIFFERS:
        # 2. another way: their way said back -- what gets in its way, then what it costs them
        if not own_said and not general_limit_asked:
            planned.append(_composed_or(_text(result.get("way_question")), WAY_QUESTION, LIMIT, founder_first,
                                        story, refused))
        if not pain_said and not cost_asked:
            planned.append(_composed_or(_text(result.get("way_cost_question")), WAY_COST_QUESTION, COST,
                                        founder_first, story, refused))
        return planned
    # 3. the founder's way: the two top-ranked limitations not mentioned, then the one cost
    if not limits:
        if not hit and not own_said and not general_limit_asked:
            planned.append(Planned.fixed(LIMIT))
    else:
        asked_ks = [_k(one.get("k")) for one in served if one.get("kind") == LIMIT and _k(one.get("k")) is not None]
        for k in top_limits(board):
            if k in hit or k in asked_ks:
                continue
            question = limit_questions.get(k)
            why = refusal(question, LIMIT, founder_first, story)
            if why is not None:
                refused.append(Refused(LIMIT, k, why, question))
                if not general_limit_asked:
                    planned.append(Planned.fixed(LIMIT))
                break
            planned.append(Planned(LIMIT, k, None, question.strip(), True))
    pain_pending = not pain_said or result.get("pain_match") == DIFFERS
    if pain_pending and not cost_asked:
        if not sp.board_costs(board):
            planned.append(Planned.fixed(COST))
        else:
            question = sp._questions(result.get("cost_questions")).get(0)
            why = refusal(question, COST, founder_first, story)
            if why is not None:
                refused.append(Refused(COST, 0, why, question))
                planned.append(Planned.fixed(COST))
            else:
                planned.append(Planned(COST, None, 0, question.strip(), True))
    return planned


def top_limits(board: dict | None) -> list[int]:
    """`StoryFollowUps.topLimits`: the board's `TOP_LIMITS` top-ranked limitations by `k`, in rank order -- on a board
    of topics the founder's (not `theirs`) by `rank` (a topic with none ranks by its place among the founder's), on a
    board of rows the first two rows. Empty with no board."""
    if not board:
        return []
    rows = board.get("limits") or []
    topics = board.get("topics")
    if not topics:
        return list(range(min(TOP_LIMITS, len(rows))))
    founders = [k for k, t in enumerate(topics) if not (isinstance(t, dict) and t.get("theirs"))]

    def rank(k: int) -> int:
        r = topics[k].get("rank") if isinstance(topics[k], dict) else None
        return int(r) if isinstance(r, int) and not isinstance(r, bool) else founders.index(k) + 1

    return sorted(founders, key=rank)[:TOP_LIMITS]          # sorted is stable, as Java's Stream.sorted is


def _composed_or(question: str | None, guard: str, kind: str, founder_first, story, refused: list) -> Planned:
    """`StoryFollowUps.composedOr`: the reading's question where the guard lets it be said, else the fixed line."""
    why = refusal(question, guard, founder_first, story)
    if why is not None:
        refused.append(Refused(guard, None, why, question))
        return Planned.fixed(kind)
    return Planned(kind, None, None, question.strip(), True)


def refusal(question: str | None, kind: str, founder_first: str | None, story: str | None) -> str | None:
    """`StoryFollowUps.refusal` (349): spec 180's port of the 298 guard, plus the other way's cost frame."""
    if kind != WAY_COST_QUESTION:
        return sp.refusal(question, kind, founder_first, story)
    if question is None or not str(question).strip():
        return NO_QUESTION
    q = str(question).strip()
    # the checks before the frame are the same for every kind: ask the 298 guard with a kind that has no frame
    before = sp.refusal(q, "-", founder_first, None)
    if before is not None and not before.startswith(GRAMMAR):
        return before
    if not q.startswith(WAY_OPENS) or not q.endswith(WAY_COST_CLOSES) \
            or len(q) <= len(WAY_OPENS) + len(WAY_COST_CLOSES):
        return NOT_WAY_COST_FRAME
    fault = sp.grammar_fault(q)
    if fault is not None:
        return GRAMMAR + fault
    if sp.quotes(q, story):
        return QUOTED
    return None


def token(p: Planned, way_match) -> str:
    """The case's word for one planned follow-up (spec 183 FR-2): `way`, `limit:<k>`, `cost` (the board's cost),
    `wayq` / `waycostq` (the other way's two), and a `!` suffix on a fixed line said in place of a composed one."""
    if p.kind == WAY:
        return "way"
    if p.kind == LIMIT:
        if p.limitK is not None:
            return f"limit:{p.limitK}"
        return "wayq" if (way_match == DIFFERS and p.composed) else "limit!"
    if p.costK is not None:
        return "cost"
    return "waycostq" if (way_match == DIFFERS and p.composed) else "cost!"


def plan_right(tokens: list[str], expected: list[str] | None) -> bool:
    """Whether the planned tokens are the expected ones in order -- a `?` item may or may not come (in its place)."""
    if expected is None:
        return True
    i = 0
    for want in expected:
        optional = want.endswith("?")
        name = want[:-1] if optional else want
        if i < len(tokens) and tokens[i] == name:
            i += 1
        elif not optional:
            return False
    return i == len(tokens)


def _k(value) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value == int(value):
        return int(value)
    return None


def _text(value) -> str | None:
    return value.strip() if isinstance(value, str) and value.strip() else None


__all__ = ["plan", "refusal", "top_limits", "token", "plan_right", "Planned", "Refused", "LONGEST", "TOP_LIMITS",
           "STORY_WAY", "STORY_LIMIT", "STORY_COST", "STORY_PROMPT"]
