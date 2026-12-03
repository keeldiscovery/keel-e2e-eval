"""Spec 180 FR-2: keel-cloud 298's `StoryFollowUps.plan` and `refusal`, rule for rule, in Python -- the plan the cloud
WOULD make from one experience read, so a back-test read can be held to the rules without the stack.

Ported from `src/main/java/com/keeldiscovery/cloud/application/StoryFollowUps.java` as spec 298 left it (keel-cloud-docs
master `93be24e7`, contract 109), with the guard's helpers from `domain/vectors/StrangerGrammar.java` (`fault`: Y1-Y7)
and `domain/vectors/SpokenForm.java` (`words`, `STEM_MAX_WORDS`). Every function names the Java it mirrors; the refusal
reasons are the Java's own strings. `tests/test_the_story_read_back_test_180.py` pins the port to the Java source
(the constants, the frames, the reasons), and `evals/story_reads.py`'s baseline (81 reads, plan 69/81, refused 1) is
the port's run of record against the cloud's own classes (the Java oracle in the spec's tasks.md).

The plan (`StoryFollowUps.plan`, spec 298 FR-1), at most `MAX` across the story's answer and its second round
(`asked`, the follow-ups already served, counts against the cap):

1. the way unknown (`way` null) and not yet asked -> `STORY_WAY` ALONE; asked and still unknown -> nothing;
2. another way (`way_match` differs) -> never a `limit_questions` entry; `own_limits` empty -> the reading's
   `way_question` through the guard (held: kind `limit`, no k, composed; refused or missing: `STORY_LIMIT` once);
   `own_limits` named -> nothing on the limitation side;
3. the founder's way (`way_match` same, or anything but differs with a way said) -> every board limitation not in
   `limits_hit`, in the board's order, by `limit_questions`; a refused one `STORY_LIMIT` once and no further; no board
   limitation and none named -> `STORY_LIMIT`;
4. then the cost: `pain` null or `pain_match` differs -> every board pain by `cost_questions`, a refused one `STORY_COST`
   once and no further; no board pain and none said -> `STORY_COST`.

Spec 181 (keel-cloud 308 FR-2): where the founder's story has topics, the board's limitations ARE the topics
(`{k, heading, definition, excerpt}`, `k` the topic's index) and the plan asks them by `k` exactly as it asked the rows;
a topic already asked on the story (a `limit` follow-up in `asked` with its `k`) is never asked again.

Nothing here calls a model or the stack.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

#: `StoryFollowUps.MAX`: the most follow-ups one story is asked, across both rounds.
MAX = 3
#: The wire kinds (`StoryFollowUps.LIMIT` / `WAY` / `COST`) and the guard's own kind for the way question
#: (`StoryFollowUps.WAY_QUESTION`, never on the wire: served as `limit` with no `limitK`).
LIMIT, WAY, COST, WAY_QUESTION = "limit", "way", "cost", "way_question"
#: `PassageComposer.STORY_WAY` / `STORY_LIMIT` / `STORY_COST`: the three fixed lines (unchanged by 298).
STORY_WAY = "How did you do it that time?"
STORY_LIMIT = "What got in your way?"
STORY_COST = "What did it cost you?"
FIXED = {LIMIT: STORY_LIMIT, WAY: STORY_WAY, COST: STORY_COST}
#: The frames (`LIMIT_FRAME`, `COST_OPENS` / `COST_CLOSES`, spec 298's `WAY_OPENS` / `WAY_CLOSES`).
LIMIT_FRAME = "How do you handle "
COST_OPENS, COST_CLOSES = "And ", ", how much does that cost you?"
WAY_OPENS, WAY_CLOSES = "When you ", ", what gets in your way?"
#: `StoryFollowUps.QUOTED_RUN`: how many of the stranger's own words in a row a question may say back.
QUOTED_RUN = 6
#: `SpokenForm.STEM_MAX_WORDS`: the spoken cap.
STEM_MAX_WORDS = 20
#: `StoryFollowUps.REFUSED_CHARACTERS`.
REFUSED_CHARACTERS = re.compile(r'[;()\[\]{}/\\"“”]')
#: `ExperienceTold.DIFFERS`.
DIFFERS = "differs"

#: The guard's reasons, the Java's own strings (`StoryFollowUps.refusal`).
NO_QUESTION = "no question"
NOT_ONE_QUESTION = "not one sentence that is one question"
OVER_WORDS = f"over {STEM_MAX_WORDS} words"
A_NUMBER = "a number"
REFUSED_CHARS = "a semicolon, bracket, slash or quotation mark"
FOUNDERS_NAME = "the founder's name"
NOT_LIMIT_FRAME = "not 'How do you handle ...?'"
NOT_COST_FRAME = "not 'And ..., how much does that cost you?'"
NOT_WAY_FRAME = "not 'When you ..., what gets in your way?'"
GRAMMAR = "the stranger's grammar: "
QUOTED = "the stranger's words said back at length"


@dataclass(frozen=True)
class Planned:
    """`StoryFollowUps.Planned`: the kind, the board's limitation or pain it asks about (None on a fixed line), the
    words, whether the reading composed it."""

    kind: str
    limitK: int | None
    costK: int | None
    text: str
    composed: bool

    @staticmethod
    def fixed(kind: str) -> "Planned":
        return Planned(kind, None, None, FIXED.get(kind, STORY_COST), False)

    def k(self) -> int | None:
        return self.limitK if self.limitK is not None else self.costK

    def wire_kind(self) -> str:
        """The kind on the wire: the way question is a `limit` with no `limitK`, as `STORY_LIMIT` is."""
        return self.kind

    def as_dict(self) -> dict:
        return {"kind": self.kind, "limitK": self.limitK, "costK": self.costK, "text": self.text,
                "composed": self.composed}


# -------------------------------------------------------------------------------------------------- the plan

@dataclass(frozen=True)
class Refused:
    """One question of the reading the plan consulted and the guard refused (the fixed line stands in its place):
    the guard's kind, the board's k (None on the way question), the reason, the words refused."""

    kind: str
    k: int | None
    reason: str
    question: str | None


def plan(result: dict | None, board: dict | None, founder_first: str | None, story: str | None,
         asked: list | tuple = (), refused: list | None = None) -> list[Planned]:
    """`StoryFollowUps.plan(result, board, founderFirst, story, asked)`. `board` as the reading's context carries it
    (`{steps, act, limits: [{k, limit}], cost, costs}`) or None; `asked` the follow-ups already served, each a dict
    with a `kind` (the kept list on the second round; empty on the story's answer). `refused`, where handed a list,
    collects a `Refused` for every question the plan consulted and the guard refused (the Java logs counts only;
    the back-test's sheet names them)."""
    if result is None:
        return []
    refused = refused if refused is not None else []
    asked = list(asked or [])
    room = MAX - len(asked)
    if room <= 0:
        return []
    way_asked = any((one or {}).get("kind") == WAY for one in asked)
    planned: list[Planned] = []
    # 1. the way unknown: asked alone, nothing else until it is answered; asked and still unknown, nothing more
    if _text(result.get("way")) is None:
        if not way_asked:
            planned.append(Planned.fixed(WAY))
        return planned
    limits = board_limits(board)
    hit = _indexes(result.get("limits_hit"))
    # spec 181 (keel-cloud 308 FR-2): a topic already asked on this story is never asked again
    asked_ks = [one.get("k") for one in asked if isinstance(one, dict) and one.get("kind") == LIMIT
                and isinstance(one.get("k"), int) and not isinstance(one.get("k"), bool)]
    limit_questions = _questions(result.get("limit_questions"))
    own = result.get("own_limits")
    own_said = isinstance(own, list) and len(own) > 0
    if result.get("way_match") == DIFFERS:
        # 2. another way: never the founder's limitations by name; their way said back where nothing of their own got
        # in its way (the reading's way_question; refused, the fixed line once)
        if not own_said:
            question = _text(result.get("way_question"))
            why = refusal(question, WAY_QUESTION, founder_first, story)
            if why is not None:
                refused.append(Refused(WAY_QUESTION, None, why, question))
                planned.append(Planned.fixed(LIMIT))
            else:
                planned.append(Planned(LIMIT, None, None, question, True))
    elif not limits:
        # 3. the founder's way, as spec 287 planned it
        if not hit and not own_said:
            planned.append(Planned.fixed(LIMIT))
    else:
        for k in range(len(limits)):
            if k in hit or k in asked_ks:
                continue
            question = limit_questions.get(k)
            why = refusal(question, LIMIT, founder_first, story)
            if why is not None:
                refused.append(Refused(LIMIT, k, why, question))
                planned.append(Planned.fixed(LIMIT))
                break
            planned.append(Planned(LIMIT, k, None, question.strip(), True))
    costs = board_costs(board)
    pain_said = _text(result.get("pain")) is not None
    pain_pending = not pain_said or result.get("pain_match") == DIFFERS
    cost_questions = _questions(result.get("cost_questions"))
    if not costs:
        if not pain_said:
            planned.append(Planned.fixed(COST))
    elif pain_pending:
        for k in range(len(costs)):
            question = cost_questions.get(k)
            why = refusal(question, COST, founder_first, story)
            if why is not None:
                refused.append(Refused(COST, k, why, question))
                planned.append(Planned.fixed(COST))
                break
            planned.append(Planned(COST, None, k, question.strip(), True))
    return planned[:room] if len(planned) > room else planned


def board_limits(board: dict | None) -> list[str]:
    """`ExperienceTold.Board.limits()` off the context's board: the limitations' words, in the founder's order -- on a
    board of topics (keel-cloud 308 FR-1) the topics' headings, `k` the topic's index."""
    rows = (board or {}).get("limits") or []
    return [str((r.get("limit") if "limit" in r else r.get("heading")) if isinstance(r, dict) else r) for r in rows]


def board_costs(board: dict | None) -> list[str]:
    """`ExperienceReading.costs(board)`: the one pain where the board names it, else none."""
    cost = (board or {}).get("cost")
    return [str(cost).strip()] if isinstance(cost, str) and cost.strip() else []


# ------------------------------------------------------------------------------------------------- the guard

def refusal(question: str | None, kind: str, founder_first: str | None, story: str | None) -> str | None:
    """`StoryFollowUps.refusal`: why `question` may not be said to the stranger as a `kind` follow-up, or None where
    it may -- the spoken-form guidelines code can check, and the founder's frame."""
    if question is None or not str(question).strip():
        return NO_QUESTION
    q = str(question).strip()
    if not q.endswith("?") or q.index("?") != len(q) - 1 or re.search(r"[.!](\s|$)", q):
        return NOT_ONE_QUESTION
    if words(q) > STEM_MAX_WORDS:
        return OVER_WORDS
    if re.search(r"\d", q):
        return A_NUMBER
    if REFUSED_CHARACTERS.search(q):
        return REFUSED_CHARS
    if founder_first and founder_first.strip() \
            and re.search(r"\b" + re.escape(founder_first.strip()) + r"\b", q, re.IGNORECASE):
        return FOUNDERS_NAME
    if kind == LIMIT and (not q.startswith(LIMIT_FRAME) or len(q) <= len(LIMIT_FRAME) + 1):
        return NOT_LIMIT_FRAME
    if kind == COST and (not q.startswith(COST_OPENS) or not q.endswith(COST_CLOSES)
                         or len(q) <= len(COST_OPENS) + len(COST_CLOSES)):
        return NOT_COST_FRAME
    if kind == WAY_QUESTION and (not q.startswith(WAY_OPENS) or not q.endswith(WAY_CLOSES)
                                 or len(q) <= len(WAY_OPENS) + len(WAY_CLOSES)):
        return NOT_WAY_FRAME
    fault = grammar_fault(q)
    if fault is not None:
        return GRAMMAR + fault
    if quotes(q, story):
        return QUOTED
    return None


def words(text: str | None) -> int:
    """`SpokenForm.words`: whitespace-separated runs."""
    return 0 if text is None or not text.strip() else len(text.strip().split())


def quotes(question: str, story: str | None) -> bool:
    """`StoryFollowUps.quotes`: whether `question` says `QUOTED_RUN` or more of `story`'s words in a row."""
    if story is None or not story.strip():
        return False
    said, asked = _words(story), _words(question)
    for i in range(len(asked) - QUOTED_RUN + 1):
        run = asked[i:i + QUOTED_RUN]
        for j in range(len(said) - QUOTED_RUN + 1):
            if said[j:j + QUOTED_RUN] == run:
                return True
    return False


def _words(text: str) -> list[str]:
    return [w for w in re.split(r"[^\w']+", text.lower()) if w and w != "_"]


def _indexes(said) -> list[int]:
    out = []
    if isinstance(said, list):
        for k in said:
            if isinstance(k, bool):
                continue
            if isinstance(k, int):
                out.append(k)
            elif isinstance(k, float) and k == int(k):
                out.append(int(k))
    return out


def _questions(said) -> dict[int, str]:
    out: dict[int, str] = {}
    if isinstance(said, list):
        for one in said:
            if isinstance(one, dict) and isinstance(one.get("k"), (int, float)) and not isinstance(one.get("k"), bool) \
                    and float(one["k"]) == int(one["k"]) and isinstance(one.get("question"), str):
                out.setdefault(int(one["k"]), one["question"])
    return out


def _text(value) -> str | None:
    return value.strip() if isinstance(value, str) and value.strip() else None


# ------------------------------------------------------------------------------------- StrangerGrammar.fault

_THIRD = re.compile(r"\b(they're|they've|they'd|they'll|they|their|theirs|themselves)\b", re.IGNORECASE)
_SECOND = re.compile(r"\b(you|your|yours|yourself|you're|you've|you'd|you'll)\b", re.IGNORECASE)
_QUESTION_OPENERS = frozenset(("could", "would", "can", "will", "should", "might", "was", "were", "is", "are", "did",
                               "do", "does", "had", "have", "has", "what", "which", "how", "who", "whom", "whose",
                               "where", "when", "why", "if", "whether", "or"))
_NEGATIVE_OPENERS = frozenset(("isn't", "aren't", "wasn't", "weren't", "didn't", "don't", "doesn't", "couldn't",
                               "wouldn't"))
_LEADS = frozenset(("on", "in", "about", "for", "at", "by", "from", "to", "of", "and", "or", "but", "so", "then"))
_WH = re.compile(r"\b(what|which|how|who|whom|whose|where|why|whether)\b", re.IGNORECASE)
_DO_BE = re.compile(r"\b(did|do|does|didn't|don't|doesn't)\s+(you|they|we|it|he|she)\s+be\b", re.IGNORECASE)
_NO_SUBJECT = re.compile(r"^(have|has|had)\s+(had|been|got|gotten|[a-z]+ed)\b", re.IGNORECASE)
_CLAUSE_JOIN = re.compile(r",\s*(?=(?:and|or|but|so|yet)\b)|;", re.IGNORECASE)
_NEGATION = re.compile(r"\b(not|never|unable|without|nobody|nothing|none|no one)\b|n't\b", re.IGNORECASE)
_DO_UN = re.compile(r"(?:^|,\s*)(?:did|do|does)\s+"
                    r"(?!(?:you|your|the|a|an|any|their|our|my|his|her|its|some|this|that|these|those|we|they|i|it|he|she)\b)"
                    r"[a-z'-]+\s+(un[a-z]{3,})\b", re.IGNORECASE)
_UN_VERBS = frozenset(("undo", "unlock", "unload", "unpack", "unplug", "unwrap", "unfold", "untie", "unzip",
                       "uninstall", "unsubscribe", "understand", "undergo", "undertake", "unite", "unblock", "unmute",
                       "unveil", "unearth", "unleash", "unravel", "unroll", "unscrew", "unseal", "unwind", "unify",
                       "unbox", "unclog", "unhook", "unpin", "unlearn", "unfreeze", "unmask"))


def grammar_fault(stem: str | None) -> str | None:
    """`StrangerGrammar.fault`: Y1 (you and they in one sentence), Y2 (a statement with a question mark), then
    `grammar` (Y6, Y3, Y4, Y7, Y5). None where the stem reads as English."""
    if stem is None or not stem.strip():
        return None
    parts = _sentences(stem)
    for sentence in parts:
        if _SECOND.search(sentence) and _THIRD.search(sentence):
            return f"Y1: '{sentence.strip()}' says you and they in one sentence; the stranger is you"
    last = parts[-1].strip()
    if last.endswith("?") and not _asks(last):
        return f"Y2: '{last}' is a statement with a question mark; turn it to question order"
    return _grammar(stem)


def _grammar(stem: str) -> str | None:
    parts = _sentences(stem.strip())
    last = parts[-1].strip() if parts else ""
    if last.endswith("?") and not _opens_as_a_question(last):
        return f"Y6: '{last}' ends in a question mark and asks nothing; invert it"
    if not stem.strip():
        return None
    for sentence in _sentences(stem):
        text = sentence.strip()
        do_be = _DO_BE.search(text)
        if do_be:
            return f"Y3: '{do_be.group()}' -- no one says it; write the occasion as something that happened"
        if _NO_SUBJECT.search(text):
            return f"Y4: '{text}' opens with no subject"
        for do_un in _DO_UN.finditer(text):
            if _no_verb(do_un.group(1)):
                return (f"Y7: '{text}' has no subject and no verb ('{do_un.group(1)}' is no word); ask it as the "
                        "person did or had it")
        for clause in _CLAUSE_JOIN.split(re.sub(r",\s*or not\?$", "?", text, flags=re.IGNORECASE)):
            if len(_NEGATION.findall(clause)) >= 2:
                return f"Y5: '{text}' says no twice; ask it the plain way round"
    return None


def _no_verb(un_word: str) -> bool:
    word = un_word.lower()
    return word not in _UN_VERBS and not word.startswith(("under", "uni", "until", "unless", "uncle")) \
        and not word.endswith(("ed", "ing", "ly"))


def _opens_as_a_question(sentence: str) -> bool:
    for clause in re.split(r"[,;:]", sentence):
        ws = clause.strip().lower().split()
        if not ws:
            ws = [""]
        first = re.sub(r"[^a-z']", "", ws[0])
        second = re.sub(r"[^a-z']", "", ws[1]) if len(ws) > 1 else ""
        if _opener(first) or (first in _LEADS and _opener(second)):
            return True
        for i in range(min(3, len(ws))):
            if _WH.fullmatch(re.sub(r"'s$", "", re.sub(r"[^a-z']", "", ws[i]))):
                return True
    return False


def _opener(word: str) -> bool:
    return word in _QUESTION_OPENERS or word in _NEGATIVE_OPENERS


def _asks(sentence: str) -> bool:
    if _WH.search(sentence):
        return True
    for part in re.split(r"[,;:]", sentence.replace("?", "")):
        ws = part.strip().lower().split()
        if ws and ws[0] in _QUESTION_OPENERS:
            return True
    return False


def _sentences(text: str) -> list[str]:
    out = [s for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s.strip()]
    return out or [text]
