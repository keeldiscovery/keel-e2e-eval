"""keel-cloud's pre-rendered AI interviewer, restated where this eval reads it (spec 044; keel-cloud 094, contract 16,
`InferenceCharge` 9, document 22): the charge rows, the faces (two since keel-cloud 143), the refusal codes, the
spoken order of a role's clips, the fixed lines code writes (design `ai-interviewer-prerendered-2026-10-15.md` FR-B),
and what the stack's fake renderer does (`FakeInterviewerRenders`: a one-second silent mp4 per clip after a 3 s virtual delay, 0.1 s a word, one
vendorRef failed once on request).

**No vendor is called and no money is spent.** The stack runs keel-cloud's defaults (`keel.v2.interviewer.renders =
fake`, `transcriber = fake`); the one live render test lives in keel-cloud (`HeyGenRenderLiveTest`, tag `live`) and is
never run here.

Spec 050 (keel-cloud 101): the framing lines -- the opening says whose idea it is and the route, the problem and the
idea passages close on *Take a moment* and the count -- restated from `PassageComposer` (cloud-docs `3a6b045`).

Spec 051 (keel-cloud 103, contract 19, the interview side): **the ladder** -- the eight rungs of design §2 that carry
the one follow-up, in registry order, copied from the registry's `follow_up` blocks (cloud-docs `4cda99a`) -- and
`first_rung`, which walks a person's own picks up it the way `Ladder.rungOf` does. Since 103's amendment the server
walks and composes (`POST .../interview/follow-up`); this copy is the **independent check** of that walk, not a mirror
of the page (the page walks nothing). `fill` composes the question's text the way `FollowUpComposer` fills it, from
the served labels and the founder's own words, so the walk can hold the route's `text` (and the screen's) to it. The
FOLLOW_UP clip kind (one a rung a role's link walks: *One more thing.* -- keel-cloud 144 -- and the rung's spoken
wording) is unspoken --
it plays only when the walk finds its rung.

This module is machinery: it asserts nothing. `evals/interviewer_leg.py` and `evals/interviewer_marks.py` judge with it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

# ------------------------------------------------------------------------------------- charge v9 (FR-F)

#: keel-cloud `InferenceCharge.VERSION`, which every HOLD written carries: 9 since 094, 10 since 104 (BRIEF out,
#: THEMES in; spec 052 -- the interviewer's two rows did not move), 11 since 125 (EXAMPLE_MATCH at 0, never held;
#: no price moved), 12 since 156 (spec 088: INTERVIEW 30 at Begin added, INTERPRET 10 -> 0 and THEMES 8 -> 0; the
#: interviewer's two rows did not move -- `harness/interview_charge.py`), **13** since 169 (spec 105: PROBLEM_INTERPRET
#: 13 -> 26 and SOLUTION_MECHANISM 14 -> 28, the frame class on frontier; the interviewer's two rows did not move),
#: **14** since 170 (spec 110: RESPONDENT_QUESTIONS 35 -> 70, the lock's job on frontier; the interviewer's two rows did
#: not move), **15** since 190 (spec 121: CONTEXT_INTERPRET and ASKED 3 -> 1, the light tier on Haiku 5.5; the
#: interviewer's two rows did not move).
#: **16** since 247 (INTERVIEWER_RECORDING 400 -> 1,500, paid once per project at the first kind's set-up, never at the
#: lock), **17** since 250 (spec 154: PROJECT 1,000 written whole at New project; every job row to 0 -- the balance moves
#: only for PROJECT and INTERVIEWER_RECORDING; INTERVIEWER_CHANGE 400 -> 0).
PRICE_VERSION = 17
#: The first recording, written at the first kind's set-up (`POST interviewer/kinds/{roleId}/record`, keel-cloud 247
#: FR-3) -- and the change (a route with no door in the web since 247; 0 since 250).
RECORDING = "INTERVIEWER_RECORDING"
CHANGE = "INTERVIEWER_CHANGE"
ACTIONS = (RECORDING, CHANGE)
#: Spec 154 (keel-cloud 247 / 250): the recording is 1,500 credits once per project (7,500,000 µUSD, twice 094's
#: 400 / 2,000,000); the change is 0 since 250 (its cost 2,000,000 kept). `CREDITS` stays the recording's price.
CREDITS = 1500
RECORD_PRICE = CREDITS
COST_MICRO_USD = 7_500_000
CHANGE_PRICE = 0
CHANGE_COST_MICRO_USD = 2_000_000
#: Spec 250 (contract 68): the project is bought at New project -- one SPEND of 1,000 (`InferenceCharge.PROJECT`,
#: reason `project:new`, key `project:<id>:spend`); `MeResponse.prices {project, recording}`; the grant 2,500.
PROJECT = "PROJECT"
PROJECT_PRICE = 1000
PROJECT_COST_MICRO_USD = 723_172
GRANT = 2500
PRICES = {"project": PROJECT_PRICE, "recording": RECORD_PRICE}
#: Spec 247 (FR-5): a kind's view before the founder picks a face on its card.
NOT_SET_UP = "NOT_SET_UP"


def view_of(kinds, role_id: str) -> dict | None:
    """keel-cloud 247 FR-5: `GET interviewer` is a LIST, one `InterviewerView` per kind of people the study gives a link
    (the primary first, then on B2B the decision-maker); the view of `role_id`, or None. A dict (a server before 247)
    is handed back as it is."""
    if isinstance(kinds, dict):
        return kinds
    return next((v for v in kinds or [] if isinstance(v, dict) and v.get("roleId") == role_id), None)


def record_route(role_id: str) -> str:
    """247 FR-3: the kind's own set-up route, under the project."""
    return f"/interviewer/kinds/{role_id}/record"


def try_route(role_id: str) -> str:
    return f"/interviewer/try/{role_id}"

# ------------------------------------------------------------------------------------------ faces (FR-A)

#: Spec 083 (keel-cloud 143, contract 44, cloud-docs master `f48f256e`; 2026-10-28): two studio avatars, DAPHNE
#: (preselected, the default) and SASKIA -- `InterviewerFace.OFFERED`, the constants whose last flag is true, in the
#: order served. Spec 058 (keel-cloud 110, contract 23) had the four photo avatars, LIVIA preselected where JUDY was;
#: 143 retires them (still constants, so a project that recorded one keeps her clips, name and still, its `helloUrl`
#: null) and supersedes 094's DAPHNE with the new studio look, so DAPHNE is offered again. A pick of any retired face
#: is 422 FACE_UNKNOWN (`RETIRED`).
FACES = ("DAPHNE", "SASKIA")
FACE_NAMES = {"DAPHNE": "Daphne", "SASKIA": "Saskia"}
PRESELECTED = "DAPHNE"
#: 094's faces retired by keel-cloud 110 (not constants since: keel-web ships their stills, no hello).
RETIRED_110 = ("JUDY", "JIN", "ANNA", "TITO")
#: 110's photo faces retired by keel-cloud 143 (still constants; keel-web 125 keeps their stills and hellos, but
#: keel-cloud serves a recording of one with `helloUrl` null -- `served_hello`).
RETIRED_143 = ("LIVIA", "JIA", "MARIEKE", "CHUKWU")
RETIRED = RETIRED_110 + RETIRED_143
#: Spec 058 FR-2 / FR-3 (keel-web 087): each face's hello is one clip of 4.6-5.4 s; one longer than this is not it
#: (143's two are 4.6 s each).
HELLO_MAX_S = 8.0


def preview_path(face: str) -> str:
    """`InterviewerFace.previewPath`: the still keel-web ships, never a vendor URL."""
    return f"/interviewer/faces/{face.lower()}.webp"


def hello_path(face: str) -> str:
    """`InterviewerFace.helloPath` (keel-cloud 110): the face's hello clip keel-web ships, served as `helloUrl`."""
    return f"/interviewer/faces/{face.lower()}.mp4"


def served_hello(face: str) -> str | None:
    """The `helloUrl` keel-cloud serves for a face on the wire (143 FR-4, `InterviewerPlayer.Face`): an offered face's
    hello; null for a retired one a recording still carries."""
    return hello_path(face) if face in FACES else None


# ------------------------------------------------------------------------------ refusals (contract 16)

NOT_READY = "INTERVIEWER_NOT_READY"              # 409: an AI_INTERVIEWER / CHOICE link, or Try it yourself, too early
NEEDS_CREDITS = "INTERVIEWER_NEEDS_CREDITS"      # 422: the AI interviewer on an account on its own AI
FACE_UNKNOWN = "FACE_UNKNOWN"                    # 422: a face not in GET interviewer/faces
IN_FLIGHT = "INTERVIEWER_FAILED"                 # 409: changing who asks while a recording is still in flight
INSUFFICIENT = "INSUFFICIENT_CREDITS_FOR_INTERVIEWER"  # 422 CreditRefusal at POST interviewer/face
REFUSAL_STATUS = {NOT_READY: 409, NEEDS_CREDITS: 422, FACE_UNKNOWN: 422, IN_FLIGHT: 409, INSUFFICIENT: 422}
#: contract 16 `CreditRefusal.remedy` for the change.
INSUFFICIENT_REMEDY = "Changing who asks records the interviewer again, which is {required} credits. You have {available}."
#: Spec 250 (contract 68): the two gates' remedies, the wire's two numbers.
PROJECT_REMEDY = "A project is 1,000 credits. You have {available}."
RECORDING_REMEDY = "Setting up the AI interviewer records it, which is {required} credits. You have {available}."

# ---------------------------------------------------------------------------- the wire's fixed words

#: Spec 174 FR-1 (keel-cloud 287 T1, `InterviewerPlayer.MARK`, contract 98): the served mark; 094's words before 287.
MARK = "Keel · AI research assistant"
MARK_BEFORE_287 = "Keel · AI interviewer"
FAILURE = "One of the clips could not be recorded."
RECORDING_STATES = ("NOT_RECORDED", "RECORDING", "READY", "FAILED")
#: Spec 247 (FR-5): a kind's own states -- NOT_SET_UP in place of 094's project-level NOT_RECORDED.
KIND_STATES = (NOT_SET_UP, "RECORDING", "READY", "FAILED")
#: keel-cloud 247 / 250's log lines (ids only) the local profile reads off `runs/.stack/cloud.log` (`stack/cloud_log.py`).
LOG_SET_UP = "interviewer set up: "
LOG_READY = "interviewer ready: "
LOG_PROJECT_BOUGHT = "project bought: "
LOG_INTERVIEWER_BOUGHT = "interviewer bought: "
LOG_CREDITS_REFUSED = "credits refused: "
#: 247: 409 on a second set-up of a kind RECORDING or READY.
ALREADY_RECORDED = "ALREADY_RECORDED"
#: 250 (contract 68): the New project refusal is **422** (409 before), `required` 1000.
INSUFFICIENT_PROJECT = "INSUFFICIENT_CREDITS_FOR_NEW_PROJECT"


# -------------------------------------------------------------------------- the scripts (FR-B, code)

#: keel-cloud 101 (cloud-docs master `3a6b045`, `PassageComposer`): the framing lines, copied word for word -- one
#: source, the composer's own constants (`tests/test_interviewer_marks.py` holds them to its source). The opening says
#: who speaks, whose idea it is (`{First}`: `Interview.founderFirstName` as served, else *The founder*), the route the
#: link takes and how to answer; the problem and the idea passages close on a beat to think, then the count.
#: Spec 174 FR-1 (keel-cloud 287 FR-1, keel-cloud-docs `37e62aef`): the one opening on every link and route --
#: `INTRODUCED`, *{First}* + `EXPLORING`, `WHAT_HAPPENS`, `HOW_TO_ANSWER`; the route is no longer said (the four route
#: lines stay as the links' names for their route). 101's two sentences are `*_BEFORE_287`.
INTRODUCED = "Hi! I'm Keel's AI research assistant."
EXPLORING = " is exploring a topic you may have experience with."
WHAT_HAPPENS = ("I'll briefly introduce the topic and ask you a few questions. There are no right or wrong answers. Just "
                "share your experience.")
HOW_TO_ANSWER = "You can say the answer that fits or simply tap it."
INTRODUCED_BEFORE_287 = "I'm Keel's interviewer. I'm an AI, not a person."
HOW_TO_ANSWER_BEFORE_287 = "Say the answer that fits, or tap it."
FULL_ROUTE = "First the problem, then the idea, with a few questions about each."
#: 101 judgement call 3: the decision-maker's link opens with the idea, then the money side.
COMMERCIAL_ROUTE = "First the idea, then a few questions on the money side."
#: Spec 124 FR-3 (keel-cloud 194 FR-2, the coordinator's decision of 2026-11-01): `COMMERCIAL_ROUTE` where the link asks a
#: condition before the idea (the decision-maker's, money alone on the person's) -- the opening names the check.
CHECKED_COMMERCIAL_ROUTE = ("First a quick check that this is for you. Then the idea, and a few questions on the money "
                            "side.")
#: Spec 124 FR-3 (keel-cloud 194 FR-2, `PassageComposer.CHECKS`): the problem passage's first sentence where the gate (and
#: its condition) precede part 1's items, before the count of the items alone.
CHECKS = "First a quick check or two that this is for you."
#: Spec 124 FR-1 (keel-cloud 194 FR-1, `PassageComposer.YES_OR_NO`): what the CONDITION clip says after its question.
YES_OR_NO = "Yes or no."
PROBLEM_CLOSE = "That's the problem. Take a moment with it."
SOLUTION_CLOSE = "That's the idea. Take a moment."
SOLUTION_OPENING = "Now the idea."
COMMERCIAL_OPENING = "Last, the money side."
FOUNDER_FALLBACK = "The founder"
#: `PassageComposer.NUMBER_WORDS`: the count said as a word up to twelve, digits above.
NUMBER_WORDS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
                "twelve")
#: The opening before keel-cloud 101 (094's `OPENING`): what a recording made before it says -- the words the
#: backfill check seeds (spec 050 FR-5).
OPENING_BEFORE_101 = ("I'm Keel's interviewer. I'm an AI, not a person. I'll read each question and a few options. "
                      "Say the one that fits, or tap it.")


def _join(*parts: str | None) -> str:
    return " ".join(p.strip() for p in parts if p and p.strip())


def number(n: int) -> str:
    return NUMBER_WORDS[n] if 0 <= n < len(NUMBER_WORDS) else str(n)


def opening(first: str | None, commercial_link: bool = False, *, checked: bool = False) -> str:
    """`PassageComposer.opening` since keel-cloud 287 FR-1 (spec 174 FR-1): one wording for every link, whatever the
    route -- *Hi! I'm Keel's AI research assistant. {First} is exploring a topic you may have experience with. I'll
    briefly introduce the topic and ask you a few questions. There are no right or wrong answers. Just share your
    experience. You can say the answer that fits or simply tap it.* (`{First}`: `Interview.founderFirstName` as served,
    else *The founder*). `commercial_link` and `checked` name the route, which is no longer said; they are kept for the
    callers (and `opening_before_287`)."""
    founder = (first or "").strip() or FOUNDER_FALLBACK
    return _join(INTRODUCED, founder + EXPLORING, WHAT_HAPPENS, HOW_TO_ANSWER)


def opening_before_287(first: str | None, commercial_link: bool = False, *, checked: bool = False) -> str:
    """The opening keel-cloud 101 / 194 composed until contract 98: who speaks, whose idea, the route, how to answer --
    what a recording made before 287 still says."""
    founder = (first or "").strip() or FOUNDER_FALLBACK
    route = (CHECKED_COMMERCIAL_ROUTE if checked else COMMERCIAL_ROUTE) if commercial_link or checked else FULL_ROUTE
    return _join(INTRODUCED_BEFORE_287, f"{founder} has an idea for a problem you may know.", route,
                 HOW_TO_ANSWER_BEFORE_287)


def spoken_opening(interview: dict | None) -> str | None:
    """Spec 174 FR-3: the OPENING clip's words for the link `interview` serves, as keel-cloud 287 composes them
    (`PassageComposer.compose`): a link whose films are served with a gate (the solution link) -- the one opening, then
    `passages.opening` (who has been talking to whom, keel-cloud 288 FR-10); every other link -- the one opening. Spec
    175 FR-4 (keel-cloud 288 FR-11, `MoneyLink`): a link that serves `passages` and opens on the idea (the
    decision-maker's, or the person's on money alone, its idea film built) -- `passages.opening` whole, the opening by
    who holds the link (`money_opening`)."""
    iv = interview or {}
    passages = iv.get("passages") or None
    first = iv.get("founderFirstName")
    if passages and (iv.get("kind") == "COMMERCIAL_LINK" or not iv.get("gate")):
        return passage_said(passages.get("opening")) if passages.get("opening") else None
    if passages:
        return _join(opening(first), passage_said(passages.get("opening")) if passages.get("opening") else None)
    return opening(first)


def then(count: int, about: str) -> str:
    """`PassageComposer.then`: *Then I'll ask you four questions about it.* -- one question singular."""
    return f"Then I'll ask you {number(count)} {'question' if count == 1 else 'questions'} {about}."


def checks(items: int, about: str) -> str:
    """keel-cloud 194 FR-2 (`PassageComposer.checks`): *First a quick check or two that this is for you. Then I'll ask
    you three questions about it.* -- the first sentence alone where no item follows the checks."""
    return _join(CHECKS, then(items, about) if items > 0 else None)


def problem_passage(topic: str, count: int, *, gated: bool = False) -> str:
    """The PROBLEM clip: `{topic} That's the problem. Take a moment with it. Then I'll ask you {N} questions about it.`
    (`{N}`: part 1's items). Spec 124 FR-3 (keel-cloud 194 FR-2): on a `gated` part 1 the gate and its condition are the
    checks, said apart, and `count` is the items alone -- `{topic} That's the problem. Take a moment with it. First a
    quick check or two that this is for you. Then I'll ask you {N} questions about it.` (it counted the gate before)."""
    return _join(topic, PROBLEM_CLOSE, checks(count, "about it") if gated else then(count, "about it"))


def condition_clip(question: str | None) -> str | None:
    """Spec 124 FR-1 (keel-cloud 194 FR-1, `PassageComposer.condition`): the CONDITION clip's words -- the condition's
    question as served, then *Yes or no.*; None where the link asks none."""
    q = (question or "").strip()
    return _join(q, YES_OR_NO) if q else None


def check_clip(interview: dict | None) -> str | None:
    """Spec 179 FR-3 (keel-cloud 295 FR-1, `PassageComposer.checkOf`): the CHECK clip's words -- the problem check's
    question as served (*Does your payroll practitioners have this problem?* on the decision-maker's link; the film's
    gate words on the person's own link on money alone), nothing added; None where the link serves no check."""
    question = ((interview or {}).get("problemCheck") or {}).get("question")
    text = (question or "").strip()
    return text or None


def check_ref(interview: dict | None) -> dict | None:
    """Spec 179 FR-3 (keel-cloud 295 FR-1, contract 106): `Interview.interviewer.clips.check` -- a `ClipRef` (`clipId`,
    `url` a `/v2/clips/{id}`, `seconds`) where the link serves `problemCheck` and the set holds a CHECK clip; absent (a
    set from before 295, or no check) reads None. A CHECK still pending holds the player back as the condition's does."""
    ref = (((interview or {}).get("interviewer") or {}).get("clips") or {}).get("check")
    return ref if isinstance(ref, dict) and ref.get("clipId") else None


def condition_of(interview: dict | None) -> dict | None:
    """keel-cloud 194 FR-1 (`PassageComposer.conditionOf`): the condition a link asks -- a gated link's
    `gate.condition`, else `Interview.condition` (the decision-maker's written one, money alone's own); None where none
    or blank."""
    interview = interview or {}
    gate = interview.get("gate")
    condition = (gate or {}).get("condition") if gate else interview.get("condition")
    return condition if isinstance(condition, dict) and str(condition.get("question") or "").strip() else None


def passage_said(text: str | None) -> str:
    """`PassageComposer.said`: a served line as the passage says it -- a spaced double dash a comma."""
    return (text or "").replace(" -- ", ", ").replace("--", ",").strip()


def reveal_said(text: str | None) -> str:
    """Spec 111 (keel-cloud 176 `PassageComposer.aloud`): a reveal line as the SOLUTION clip says it -- its names as
    `RevealWords.aloud` says them (`instructions.spoken.reveal_aloud`: a parenthesis of names *such as A, B or C*, a
    list past five *A, B and others*), then `passage_said`. The written card keeps the founder's punctuation."""
    from instructions.spoken import reveal_aloud  # noqa: PLC0415
    return passage_said(reveal_aloud(text))


def _sentence(line: str | None) -> str:
    """`PassageComposer.sentence`: the line said, a closing stop added where it has none."""
    text = passage_said(line)
    return text if not text or text[-1] in ".?!" else text + "."


def idea_passage(what: str | None, how: str | None, belief: str | None) -> str:
    """`PassageComposer.idea`: the reveal's three lines between *Now the idea.* and the close, each said through
    `reveal_said` since keel-cloud 176 (spec 111 FR-3)."""
    return _join(_sentence(reveal_said(what)), _sentence(reveal_said(how)), _sentence(reveal_said(belief)))


def solution_opening(problem: str | None = None) -> str:
    """The SOLUTION clip's opening: `Now the idea.` -- since keel-cloud 133 FR-6 (T018) after the problem in one sentence
    wherever the link serves one (`Idea.problem` on every decision-maker's link, ALL included; `Reveal.problem` on a
    person's link that serves no part 1). Since keel-cloud 176 (spec 111) the sentence is said through `reveal_said`."""
    return _join(reveal_said(problem), SOLUTION_OPENING)


def solution_close(count: int) -> str:
    """The SOLUTION clip's close, on the full link and the decision-maker's alike: `That's the idea. Take a moment.
    Then I'll ask you {N} questions on whether it would help you.` (it opens `Now the idea. {what} {how} {belief}`)."""
    return _join(SOLUTION_CLOSE, then(count, "on whether it would help you"))


#: 101's closes, as a recording made before 101 did not say them: `... I'll ask you {N} questions about that.`
#: Since keel-cloud 194 (spec 124 FR-3) a gated problem passage says the checks between (`CHECKS`).
_CLOSE_101 = re.compile(r"\s*That's the (problem|idea)\. Take a moment(?: with it)?\.(?: First a quick check or two "
                        r"that this is for you\.)? Then I'll ask you (\S+) (questions?) .*$", re.S)


def before_101(kind: str, script: str) -> str:
    """What a passage of `kind` said before keel-cloud 101 (094 / 099's composer): the old opening; a problem or idea
    passage with its 101 close put back to *I'll ask you {N} questions about that.* The backfill check (spec 050
    FR-5) seeds these into a stored recording and watches the first read re-render them."""
    if kind == "OPENING":
        return OPENING_BEFORE_101
    m = _CLOSE_101.search(script or "")
    if not m:
        return script
    return f"{script[:m.start()]} I'll ask you {m.group(2)} {m.group(3)} about that."


#: The full link's opening when the interview serves no first name.
OPENING = opening(None)
OPENING_BEFORE_287 = opening_before_287(None)
DIDNT_CATCH = "I didn't catch that, could you say it again?"
PILOT_ASK = "Would you like to take part in the pilot?"
#: keel-cloud 158 T013 (`ItemFrames.ONE_MORE`, `PassageComposer.ONE_MORE`): the ITEM_MORE clip and the written second
#: ask of Importance's one-then-one-more -- *And one more?* (it said *And which one more?*, spec 094 / 136).
MORE = "And one more?"
#: keel-cloud 099 FR-6 (contract 18): the generic "Is that right?" line, one a role, asked when the classifier is unsure.
IS_THAT_RIGHT = "Is that right?"

#: keel-cloud 170 FR-4 (`PassageComposer.storyEscape`, `PassageComposer.RATHER_NOT_SAY`; spec 110 FR-2): the gate
#: story's clip says the chips the gate serves, in the served order, as the screen prints them -- `CANT_RECALL` as
#: keel-web's `gateChipWord` (the occasion, *time* where none), `RATHER_NOT_SAY` as *I'd rather not say*. Before 170
#: it said *Or say you can't recall one particular ...* and left the second chip unsaid.
STORY_RATHER_NOT_SAY = "I'd rather not say"
#: keel-cloud 170 FR-4 (`InterviewComposer`, the gate's ITEM clip): with no served `noLabel` the voice says the No the
#: page draws -- *Yes or no.* -- never spec 120's *or you didn't get to*, which is retired.
GATE_YES_OR_NO = "Yes or no."


# ------------------------------------------------------------- spec 172: the evening batch's fixed words (code's)

#: Spec 172 FR-2 / FR-7 (keel-web 274 FR-1 to FR-3 `AI_LONG`; keel-cloud 286 FR-1 `PassageComposer.ANYTHING_ELSE`,
#: `GOT_IT`, `TWO_MINUTES` once it is built -- contract 97, not on keel-cloud-docs master at this spec): the respondent's
#: long answers -- the one ask after eight seconds of quiet, the acknowledgement on the close, the two-minute cap's line.
#: No slot, no persona, no model: the same on every link. The stub walks read the page's captions against these.
#: Spec 174 FR-1 (keel-web 283 FR-2): `ANYTHING_ELSE` is kept for the pre-283 players the matrix may still meet -- on
#: 283's player no free window says it (the record control's stop closes the window, never the quiet); it is no
#: longer expected on the story.
ANYTHING_ELSE = 'Anything else? Say "that\'s it" when you are done.'
GOT_IT = "Got it. Thank you."
TWO_MINUTES = "That is two minutes. I have kept every word."
LONG_LINES = (ANYTHING_ELSE, GOT_IT, TWO_MINUTES)
#: keel-web 274 FR-3: the solution link's bridge to the film, captioned as said (`SolutionLink.TO_THE_FILM`). Spec 175
#: FR-4 (keel-cloud 288 FR-10): *Let's first see the problem.*; 272's *Let us see it.* before contract 99.
TO_THE_FILM = "Let's first see the problem."
TO_THE_FILM_BEFORE_288 = "Let us see it."


# ---------------------------------------------------------------- spec 175: the money link's lines (keel-cloud 288)

#: Spec 175 FR-4 (keel-cloud 288 FR-11 / FR-17, `MoneyLink`): where the idea's film is built (its plate served) on the
#: decision-maker's link (COMMERCIAL_LINK) or the person's own on money alone -- the opening by who holds the link, the
#: plate's two lines, then the count in place of the idea paragraph and *Last, the money side. N questions.*; no belief
#: said; the pilot ask where the founder opted in. Every word code's.
MONEY_SAME_PERSON = ("{founder} has been talking to {people} about {doing}, and has built {name} for it. Let's see it, "
                     "then a few questions on the money side.")
MONEY_DECISION_MAKER = ("Hi! I'm Keel's AI research assistant. {founder} is exploring something your team may deal "
                        "with: {doing}. {founder} has been talking to {people} and has built {name} for it. I'll show "
                        "it to you briefly and ask you a few questions about whether it would be worth paying for. "
                        "There are no right or wrong answers. You can say the answer that fits or simply tap it.")
MONEY_CHECK_FIRST = "First, a quick check that this is for you."
MONEY_AFTER_THE_FILM = "Then I'll ask you {n} questions on whether it would be worth paying for."
MONEY_AFTER_THE_FILM_ONE = "Then I'll ask you one question on whether it would be worth paying for."
#: The money link's plate (`MoneyLink.plateBefore`): the problem in one sentence (where the link serves one), then
#: *{founder} has built {name} for this.*; `after` *Let's see how it works.* (`SolutionLink`'s).
MONEY_PLATE_BEFORE = "{founder} has built {name} for this."
MONEY_PLATE_AFTER = "Let's see how it works."


def money_after_the_film(items: int) -> str:
    """`MoneyLink.afterTheFilm`: *Then I'll ask you {n} questions on whether it would be worth paying for.* -- *one
    question* for one, the count a word up to twelve."""
    return MONEY_AFTER_THE_FILM_ONE if items == 1 else MONEY_AFTER_THE_FILM.replace("{n}", number(items))


def is_money_film_link(interview: dict | None) -> bool:
    """Spec 175 FR-4: a money link whose idea film is built -- it serves `plate` and `passages` and opens on the idea
    (the decision-maker's, or no gate: the person's on money alone)."""
    iv = interview or {}
    return bool(iv.get("plate")) and bool(iv.get("passages")) and (iv.get("kind") == "COMMERCIAL_LINK"
                                                                     or not iv.get("gate"))


# ------------------------------------------------------------- spec 174: the stranger's conversation (keel-cloud 287)

#: Spec 174 FR-1 (keel-cloud 287 FR-3, `SpokenCap.STORY_ASK`): the story prompt's fixed second sentence, the same on the
#: spoken prompt and the written one; 170's *Tell us what happened.* before contract 98.
STORY_ASK = "Tell me how you did it, what got in your way, and what it cost you."
STORY_ASK_BEFORE_287 = "Tell us what happened."
#: keel-cloud 287 FR-4 (`PassageComposer.STORY_WAY` / `STORY_LIMIT` / `STORY_COST`): the three fixed follow-ups -- the
#: way where the story did not tell it, and a limitation's or a pain's line where the reading's own question was
#: refused (or the board has none); said and written the same.
STORY_WAY = "How did you do it that time?"
STORY_LIMIT = "What got in your way?"
STORY_COST = "What did it cost you?"
STORY_FIXED = {"way": STORY_WAY, "limit": STORY_LIMIT, "cost": STORY_COST}
#: keel-cloud 287 FR-4 (`StoryFollowUps.MAX`, keel-web 283 `MAX_STORY_FOLLOW_UPS`): at most three follow-ups a story.
MAX_STORY_FOLLOW_UPS = 3
#: The plan's order (`StoryFollowUps.plan`, keel-cloud 298 FR-1; spec 180 FR-4): the way first -- ALONE on the story's
#: answer where the story did not tell it, nothing else until it is answered -- then the limitations (the board's
#: pending ones in the board's order on the founder's way; the way question on another way), then every pain not
#: said. Across the story's answer and the second round after the way (the way's `story_follow_up` window's reply
#: carries `storyFollowUps` numbered on) the cap is `MAX_STORY_FOLLOW_UPS` in all. 287's order (the limitations, then
#: the way, then the pains) is gone: a way served beside a limitation is a fault.
STORY_FOLLOW_UP_ORDER = ("way", "limit", "cost")
#: The frames the reading writes inside and code holds (287's *How do you handle ...?* / *And ..., how much does that
#: cost you?*; 298's *When you ..., what gets in your way?* -- the way question, their way said back, served as kind
#: `limit` with no `limitK` where the way is another and nothing of their own got in its way); the stack's fake
#: reading (`FakeStoryReadings.experienceRead`) fills the first two with the board's own words -- *How do you handle it
#: when {limitation}?* and *And {pain}, how much does that cost you?* -- and writes `way_question` null (its way is the
#: board's or nothing, never another: keel-cloud 298 judgement call 4), so the fake stack never serves the third.
LIMIT_FRAME = re.compile(r"^How do you handle (?P<subject>.+)\?$")
COST_FRAME = re.compile(r"^And (?P<subject>.+), how much does that cost you\?$")
WAY_FRAME = re.compile(r"^When you (?P<subject>.+), what gets in your way\?$")


def _stop(text: str | None) -> str:
    return re.sub(r"[.!?]+$", "", str(text or "")).strip()


def _lower_first(text: str) -> str:
    return text[:1].lower() + text[1:] if text else text


def fake_limit_question(limit: str | None) -> str:
    """`FakeStoryReadings.experienceRead`'s question for a board limitation the story did not hit."""
    return f"How do you handle it when {_lower_first(_stop(limit))}?"


def fake_cost_question(cost: str | None) -> str:
    """`FakeStoryReadings.experienceRead`'s question for a board pain the story did not say."""
    return f"And {_lower_first(_stop(cost))}, how much does that cost you?"


def story_follow_up_kind(text: str | None) -> str | None:
    """Which slot a follow-up the sheet asks is, by its words (the page draws the question, not its kind): the way's
    fixed line, a limitation's (the frame, the fixed line, or -- 298 -- the way question, a `limit` on the wire), a
    pain's (the frame or the fixed line); None otherwise."""
    t = " ".join(str(text or "").split())
    if t == STORY_WAY:
        return "way"
    if t == STORY_LIMIT or LIMIT_FRAME.match(t) or WAY_FRAME.match(t):
        return "limit"
    if t == STORY_COST or COST_FRAME.match(t):
        return "cost"
    return None


def _subject(text: str, frame: re.Pattern) -> str | None:
    m = frame.match(" ".join(str(text or "").split()))
    return m.group("subject").strip() if m else None


def follow_up_answer(question: str | None, scripted=None, n: int = 0) -> str:
    """Spec 174 FR-2: what a walk's stranger says to the story's `n`-th follow-up -- the entry's scripted answer where it
    has one (`scripted`: a list in the order asked, or a dict by slot -- `limit`, `way`, `cost` -- whose value is the
    words or a list of them), else one sentence that names what was asked: the limitation (*When {it}, I sort it out
    by hand, one at a time.*), the way, or the pain. Never a number, never empty."""
    kind = story_follow_up_kind(question)
    if isinstance(scripted, (list, tuple)) and n < len(scripted) and str(scripted[n] or "").strip():
        return str(scripted[n]).strip()
    if isinstance(scripted, dict) and kind in scripted:
        said = scripted[kind]
        if isinstance(said, (list, tuple)):
            said = said[min(n, len(said) - 1)] if said else None
        if str(said or "").strip():
            return str(said).strip()
    if kind == "limit":
        way = _subject(question or "", WAY_FRAME)
        if way:
            # 298's way question: their way said back -- the answer names it and what gets in its way
            return f"When I {way}, the hold-up is waiting on someone else to get back to me."
        subject = _subject(question or "", LIMIT_FRAME)
        if subject and subject.lower().startswith("it when "):
            return f"When {subject[len('it when '):]}, I sort it out by hand, one at a time."
        if subject:
            return f"I handle {subject} by hand, one at a time."
        return "The tools did not line up, so I sorted it out by hand."
    if kind == "way":
        return "I did it by hand that time, one step after another."
    if kind == "cost":
        subject = _subject(question or "", COST_FRAME)
        if subject:
            return f"{subject[:1].upper()}{subject[1:]} costs me most of an afternoon each time."
        return "It cost me most of an afternoon."
    return "I sorted it out by hand that time."


def _board_limits(board: dict | None) -> list[str]:
    """The board's limitations, by `k`: the rows, or (spec 181, keel-cloud 308 FR-1, where the story has topics) the
    topics' headings -- `film_told.board_of` reads a story's topics into `limits` with their excerpts in `lines`."""
    limits = (board or {}).get("limits") or []
    return [str((x.get("limit") if "limit" in x else x.get("heading")) if isinstance(x, dict) else x) for x in limits]


def _board_limit_lines(board: dict | None) -> list[str]:
    """What the fake reading writes a topic's question from (keel-cloud 308 judgement call 16: on a board of topics the
    excerpt, `FakeStoryReadings.limitTexts`): the board's `lines` where it carries them, else each topic's excerpt, else
    the rows."""
    b = board or {}
    if isinstance(b.get("lines"), list) and len(b["lines"]) == len(b.get("limits") or []):
        return [str(x) for x in b["lines"]]
    return [str((x.get("limit") or x.get("excerpt") or x.get("definition") or x.get("heading"))
                if isinstance(x, dict) else x) for x in b.get("limits") or []]


def _board_costs(board: dict | None) -> list[str]:
    b = board or {}
    if isinstance(b.get("costs"), list):
        return [str(x.get("cost") if isinstance(x, dict) else x) for x in b["costs"]]
    pain = b.get("cost") or b.get("pain")
    return [str(pain)] if pain else []


def story_follow_up_faults(served, asked=None, board: dict | None = None, *, story_item: str | None = None,
                           full: bool = False, fake_reading: bool = False) -> list[str]:
    """Spec 174 FR-3 / spec 180 FR-4: the story's follow-ups (`Transcript.storyFollowUps` as the story's window served
    them and, keel-cloud 298, as the way's window served the second round, numbered on) held to keel-cloud 298's plan --
    at most three across both rounds; the way first (alone on the story's answer where it was unknown), then the
    limitations (or the way question), then the pains; each on its own `itemId` (never the story's); the way's words
    the fixed line; a limitation's the frame, the way question's frame (no `limitK`) or the fixed line, a pain's the
    frame or its fixed line (a fixed line names no `limitK` / `costK`); `spoken` the same as `text`; the limitations'
    `limitK` in the board's order. `board` (`{limits, cost}` as `film_told.board_of` reads the film's story): every
    `limitK` / `costK` on it, and (`fake_reading`, the stack's `FakeStoryReadings`) each composed question the board's
    own words. `full`: the walk told every limitation, the way and the pain -- none is owed. `asked`: the questions
    the page asked, one window each, in the served order. The faults, by name; none is right."""
    served = [f for f in (served or []) if isinstance(f, dict)]
    faults: list[str] = []
    if len(served) > MAX_STORY_FOLLOW_UPS:
        faults.append(f"{len(served)} follow-ups served, past the cap of {MAX_STORY_FOLLOW_UPS} across both rounds")
    kinds = [f.get("kind") for f in served]
    unknown = [k for k in kinds if k not in STORY_FOLLOW_UP_ORDER]
    if unknown:
        faults.append(f"a follow-up of no known kind: {unknown}")
    elif [STORY_FOLLOW_UP_ORDER.index(k) for k in kinds] != sorted(STORY_FOLLOW_UP_ORDER.index(k) for k in kinds):
        faults.append(f"the follow-ups out of 298's order (the way, the limitations or the way question, the pains): "
                      f"{kinds}")
    if kinds.count("way") > 1:
        faults.append("the way asked twice")
    ids = [f.get("itemId") for f in served]
    if any(not i for i in ids) or len(set(ids)) != len(ids) or (story_item and story_item in ids):
        faults.append(f"the follow-ups' windows are not their own items: {ids}")
    limits, costs = _board_limit_lines(board), _board_costs(board)
    ks = [f.get("limitK") for f in served if f.get("kind") == "limit" and f.get("limitK") is not None]
    if ks != sorted(set(ks)):
        faults.append(f"the limitations not asked once each in the board's order: {ks}")
    for f in served:
        kind, text = f.get("kind"), " ".join(str(f.get("text") or "").split())
        if f.get("spoken") is not None and " ".join(str(f.get("spoken")).split()) != text:
            faults.append(f"said and written differ: {f.get('spoken')!r} / {text!r}")
        if kind == "way" and text != STORY_WAY:
            faults.append(f"the way's follow-up is not *{STORY_WAY}*: {text!r}")
        for slot, fixed, frame, key, rows, compose in (
                ("limit", STORY_LIMIT, LIMIT_FRAME, "limitK", limits, fake_limit_question),
                ("cost", STORY_COST, COST_FRAME, "costK", costs, fake_cost_question)):
            if kind != slot:
                continue
            if text == fixed:
                if f.get(key) is not None:
                    faults.append(f"the fixed *{fixed}* names {key} {f.get(key)}")
            elif slot == "limit" and WAY_FRAME.match(text):
                # 298: the way question -- their way said back, served as a limit with no k
                if f.get(key) is not None:
                    faults.append(f"the way question names {key} {f.get(key)}: {text!r}")
                if fake_reading:
                    faults.append(f"the fake reading writes no way question, yet one was served: {text!r}")
            elif not frame.match(text):
                faults.append(f"a {slot} follow-up outside 287's frame: {text!r}")
            elif rows and not (isinstance(f.get(key), int) and 0 <= f[key] < len(rows)):
                faults.append(f"a {slot} follow-up's {key} {f.get(key)!r} is not on the board ({len(rows)})")
            elif rows and fake_reading and text != compose(rows[f[key]]):
                faults.append(f"the fake reading's {slot} question is not the board's words: {text!r} / "
                              f"{compose(rows[f[key]])!r}")
    if full and served:
        faults.append(f"a story that told everything was served {len(served)} follow-up(s): {kinds}")
    if asked is not None:
        said = [" ".join(str((a or {}).get("question") or "").split()) for a in asked]
        want = [" ".join(str(f.get("text") or "").split()) for f in served][:MAX_STORY_FOLLOW_UPS]
        if said != want:
            faults.append(f"the page asked {said} where the story's window served {want}")
    return faults

# --------------------------------------------------------- spec 176 FR-1 (keel-cloud 292 FR-1, keel-web 291 FR-1): the window said

#: keel-cloud 292 FR-1 (contract 103, `TranscribeRequest.window`): the three free windows a recording names itself from
#: -- the story told after the gate's Yes (`itemId` the gate's), one of the story's follow-ups (`itemId` the served
#: `StoryFollowUp.itemId`, spec 287) and a rung's why (`itemId` the served `FollowUp.itemId`, the same id on every rung
#: of a token). NOTHING else sends one: the intro's mic test, the pilot ask, the screener and the check are plain
#: recordings, written down against `itemId` with the mic test's hint and never kept -- so a page that forgets the
#: window on the story loses the story (the cloud writes it down as the gate's mic test). A word that is none of the
#: three is 422 SHAPE_MISMATCH before the transcriber.
WINDOW_STORY = "story"
WINDOW_STORY_FOLLOW_UP = "story_follow_up"
WINDOW_FOLLOW_UP = "follow_up"
WINDOWS = (WINDOW_STORY, WINDOW_STORY_FOLLOW_UP, WINDOW_FOLLOW_UP)
#: keel-web 291 FR-1: every windowed recording carries `maxSeconds: 120` (spec 274's two minutes, kept beside the
#: word -- 291 judgement call 1); a plain one carries no cap.
WINDOW_SECONDS = 120
#: keel-cloud 292 FR-1: the item word on the transcriber's log line (`transcribe item=... heard=... ms=...`) per window
#: -- the story's and the story follow-up's `story`, the follow-up's `follow_up`; a plain recording's the item's
#: dimension (the mic test on the gate's id reads `item=problem.prevalence`).
TRANSCRIBE_LOG = "transcribe item="
LOG_ITEM_OF_WINDOW = {WINDOW_STORY: "story", WINDOW_STORY_FOLLOW_UP: "story", WINDOW_FOLLOW_UP: "follow_up"}
LOG_ITEM_STORY = "story"
#: The one fault a page that forgets the window earns, by name (spec 176 FR-1: *a page that forgets the window loses
#: the story -- a check names it*).
STORY_LOST = ("the story's recording carried no window: the cloud writes it down as the gate's mic test, keeps nothing "
              "and the story is lost (keel-cloud 292 FR-1)")


def windows_said(transcripts) -> list[str | None]:
    """The windows the page said, one per `transcribe` it sent, in order (`Player.transcripts`): None on a plain one."""
    return [(t or {}).get("window") for t in transcripts or []]


def window_faults(transcripts, *, gate_item: str | None = None, follow_up_item: str | None = None,
                  story_follow_up_items=(), story_told: bool | None = None) -> list[str]:
    """Spec 176 FR-1 (keel-cloud 292 FR-1, keel-web 291 FR-1): every `transcribe` the page sent (`Player.transcripts`,
    the request's `window`, `itemId` and `maxSeconds`) held to the rule -- a windowed recording names one of the three
    and carries the cap of 120 (`story` on the gate's item, `follow_up` on the served `FollowUp.itemId`,
    `story_follow_up` on a served `StoryFollowUp.itemId`, where those ids are known); a plain one (the mic test, the
    pilot ask, the screener, the check) carries no window and no cap; the first recording is the mic test, plain; a
    two-minute recording with no word on the gate's item is the story lost (`STORY_LOST`). `story_told`: a story was
    told (at least one `story` window owed, its follow-ups allowed) or not (the No-sayer: no `story`, no
    `story_follow_up`). The faults, by name; none is right."""
    rows = [t for t in (transcripts or []) if isinstance(t, dict)]
    faults: list[str] = []
    known_story_ids = {i for i in (story_follow_up_items or ()) if i}
    for n, t in enumerate(rows):
        window, item, cap = t.get("window"), t.get("itemId"), t.get("maxSeconds")
        where = f"transcribe {n + 1} (item {item!r}, maxSeconds {cap!r})"
        if window is None:
            if n == 0 and cap is not None:
                faults.append(f"the mic test carries a cap: {where}")
            if cap == WINDOW_SECONDS:
                if gate_item and item == gate_item:
                    faults.append(f"{STORY_LOST}: {where}")
                else:
                    faults.append(f"a two-minute window with no word (the cloud writes it down as the mic test and keeps "
                                  f"nothing): {where}")
            continue
        if window not in WINDOWS:
            faults.append(f"a window that is none of {WINDOWS}: {window!r} on {where} (422 SHAPE_MISMATCH)")
            continue
        if cap != WINDOW_SECONDS:
            faults.append(f"the {window} window without maxSeconds {WINDOW_SECONDS}: {where}")
        if n == 0:
            faults.append(f"the first recording (the mic test) names a window: {window!r} on {where}")
        if window == WINDOW_STORY and gate_item and item != gate_item:
            faults.append(f"the story's window on an item that is not the gate's ({gate_item!r}): {where}")
        if window == WINDOW_FOLLOW_UP and follow_up_item and item != follow_up_item:
            faults.append(f"a follow-up's window on an item that is not the served FollowUp.itemId "
                          f"({follow_up_item!r}): {where}")
        if window == WINDOW_STORY_FOLLOW_UP and known_story_ids and item not in known_story_ids:
            faults.append(f"a story follow-up's window on an item the story's window did not serve "
                          f"({sorted(known_story_ids)}): {where}")
    said = [w for w in windows_said(rows) if w]
    if story_told is True and WINDOW_STORY not in said:
        faults.append("a story was told and no recording said `window: story`" + (f" ({STORY_LOST})" if rows else ""))
    if story_told is False:
        stray = [w for w in said if w in (WINDOW_STORY, WINDOW_STORY_FOLLOW_UP)]
        if stray:
            faults.append(f"no story was told and the page said {stray}")
    return faults


def transcribe_log_faults(lines, *, story_told: bool, mic_item: str | None = None) -> list[str]:
    """Spec 176 FR-3 (keel-cloud 292 FR-1): the cloud's `transcribe item=...` lines of one walk (the stack's log from
    the walk's offset; `stack.cloud_log`) -- the mic test written down against the gate's item (`item=problem.prevalence`,
    `mic_item`), the story's windows `item=story` only where a story was told, never on the No-sayer's walk; a
    follow-up's `item=follow_up`. The faults, by name."""
    items = [str((l or {}).get("item") or "") for l in lines or []]
    faults: list[str] = []
    if not items:
        faults.append("no `transcribe item=` line of this walk on the cloud's log")
        return faults
    if mic_item and mic_item not in items:
        faults.append(f"no line `item={mic_item}` (the mic test written down against the gate's item): {items}")
    if not story_told and LOG_ITEM_STORY in items:
        faults.append(f"`item={LOG_ITEM_STORY}` on a walk that told no story: {items}")
    if story_told and LOG_ITEM_STORY not in items:
        faults.append(f"no `item={LOG_ITEM_STORY}` line on a walk that told the story: {items}")
    return faults


#: keel-cloud 293 FR-7 (and 292 FR-6; spec 176 FR-3): the three respondent instruction files keel-cloud's respondent
#: questions, review and read-back run on -- byte for byte (sha256) what master `0736daea` holds; neither 292 nor 293
#: moved a respondent instruction (the founder's rule of 2026-10-23).
RESPONDENT_INSTRUCTIONS = "src/main/resources/keel/inference-instructions"
RESPONDENT_INSTRUCTION_SHA256 = {
    "respondent-questions.md": "44f2840f650187bfb62b8f50cee07d5fd9b7268ad4698aabdf75abc443c5bf9b",
    "respondent-review-readback.md": "0de7f89fdd0ba73a5d7d13594a33088b65f7fba131da64a3bc4fd19d6ff2a65b",
    "respondent-review.md": "1f212419782a4c516034c0d7eb699541504c3d768131e9ee04845054e6603c2c",
}


def respondent_instruction_digests(keel_cloud: Path) -> dict[str, str | None]:
    """The sha256 of each respondent instruction file in the keel-cloud checkout handed (None where the file is gone)."""
    import hashlib                                                            # noqa: PLC0415
    out: dict[str, str | None] = {}
    for name in RESPONDENT_INSTRUCTION_SHA256:
        path = Path(keel_cloud) / RESPONDENT_INSTRUCTIONS / name
        out[name] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return out


def respondent_instruction_faults(keel_cloud: Path) -> list[str]:
    """Spec 176 FR-3: the respondent instruction files' sha256 unchanged -- each file named with its digest where it moved
    or is gone."""
    return [f"{name}: {got or 'missing'} (pinned {want[:12]}...)"
            for name, want in RESPONDENT_INSTRUCTION_SHA256.items()
            for got in [respondent_instruction_digests(keel_cloud).get(name)] if got != want]


#: Spec 172 FR-6 (keel-cloud 285 FR-1, keel-cloud-docs `496ded8b`: `ItemFrames.FILM_FREQUENCY` / `FILM_IMPORTANCE`,
#: `SolutionQuestions.FILM_*`): the questions after the film in code's own short frames, restated as the fake door
#: serves them -- the stack's keel-cloud composes them itself (no model writes them), so a stub walk's expected words are
#: these where the item is framed `film`.
FILM_FRAMES = {
    "problem.frequency": "How often does this happen to you?",
    "problem.importance": "Which of these would you most like made easier?",
    "solution.compatibility": "Would this fit how you work?",
    "solution.relative_advantage": "Would {name} be better than how you do it today?",
    "solution.adoption_friction": "You would first need {the setup}. Could you start without much trouble?",
}
FILM_NO_SETUP = "Could you start using {name} without much trouble?"
FILM_NO_NAME = "this idea"


def film_question(dimension: str, name: str | None = None, setup: str | None = None) -> str | None:
    """keel-cloud 285 FR-1 restated: the question `dimension` asks after the film -- `{name}` the brand as given (*this
    idea* where none), `{the setup}` the setup as the cloud words it (`setup`, already cut), Adoption friction's second
    form where no setup is named; None for a dimension 285 does not frame."""
    frame = FILM_FRAMES.get(dimension)
    if frame is None:
        return None
    said = (name or "").strip() or FILM_NO_NAME
    if dimension == "solution.adoption_friction" and not (setup or "").strip():
        return FILM_NO_SETUP.replace("{name}", said)
    return frame.replace("{name}", said).replace("{the setup}", (setup or "").strip())


def story_chip_word(chip: str, occasion: str | None) -> str | None:
    """One served gate chip as the screen prints it and the story clip says it (`None` for a code neither knows)."""
    if chip == "CANT_RECALL":
        return f"I can't recall one particular {(occasion or '').strip() or 'time'}"
    if chip == "RATHER_NOT_SAY":
        return STORY_RATHER_NOT_SAY
    return None


# --------------------------------------------- spec 117 FR-4: keel-web 152's spoken refusal (`spokenAnswers.chipSaid`)

#: keel-web `spokenAnswers.STOP`: the words a label's key words (`sig`) leave out.
_SAID_STOP = frozenset("the a an of in on to it and or from again their your my was were did does under with that this "
                       "had have put took its still never where came into down out up would made been before less more "
                       "any".split())
#: keel-web 152 `AROUND_A_CHIP`: the courtesy around a refusal -- every other word said must be the chip's own.
AROUND_A_CHIP = frozenset("i i'd id i'm im i'll would prefer rather not to say do want no sorry thanks thank you honestly "
                          "um umm uh erm er hmm oh well so yeah ok okay actually really just afraid that it it's that's "
                          "this one if mind please about anything more any of the question answer talk share keep myself "
                          "personal private pass on is fine".split())
_ANSWER_COMMAND = re.compile(r"\b(that['\u2019]?s|that is)\s+(my|the)\s+answer\b[.!]?", re.I)
_BACK_COMMAND = re.compile(r"\b(go\s+back|previous\s+question|change\s+my\s+(last\s+)?answer)\b[.!]?", re.I)


def _said_norm(text: str) -> str:
    """keel-web `spokenAnswers.norm`, the words half (the currency and number folds touch no chip's words)."""
    t = (text or "").lower().replace("\u2019", "'")
    t = t.replace("can't", "cannot").replace("won't", "will not")
    t = re.sub(r"n't\b", " not", t)
    t = re.sub(r"[^a-z0-9'. ]+", " ", t)
    t = re.sub(r"\.(?!\d)", " ", t)
    return " ".join(t.split())


def _said_words(text: str) -> list[str]:
    return _said_norm(text).split()


def story_chip_said(label: str, spoken: str) -> bool:
    """keel-web 152 FR-1 (`chipSaid`): whether a story's spoken words ARE the chip -- its words, or a near form the item
    escape's match folds (*I would rather not say*, *I'd prefer not to say*, *I don't want to say*, *rather not*), with
    nothing else said but the courtesy around it (`AROUND_A_CHIP`). Then the page takes the chip as a tap would and the
    interview ends (no story, no items, no pilot ask). A story that only carries the words stays a story (*It was for
    my work account. I'd rather not say what it was.*). Typed words are never read so (keel-web 072)."""
    text = " ".join(_BACK_COMMAND.sub(" ", _ANSWER_COMMAND.sub(" ", spoken or "")).split())
    t, ws = _said_norm(text), _said_words(text)
    if not t:
        return False
    tw = set(ws)
    escape = _said_norm(label)
    key = {w for w in _said_words(label) if len(w) >= 3 and w not in _SAID_STOP}
    neg = bool(tw & {"not", "cannot", "none", "else", "nothing"})
    hit = len(key & tw)
    said = escape in t \
        or ("recall" in key and neg and bool(tw & {"recall", "remember", "know", "idea"})) \
        or ("tell" in key and neg and bool(tw & {"tell", "say", "know", "sure"})) \
        or (bool(key) and hit >= min(2, len(key)) and (neg or hit == len(key)))
    own = set(_said_words(label))
    return said and all(w in own or w in AROUND_A_CHIP for w in ws)


def story_escape(chips, occasion: str | None) -> str | None:
    """`PassageComposer.storyEscape`: *Or say: I can't recall one particular payroll run, or I'd rather not say.* --
    the served chips in the served order; one chip says one, none says nothing (`None`)."""
    said = [w for w in (story_chip_word(c, occasion) for c in chips or []) if w]
    return f"Or say: {', or '.join(said)}." if said else None

#: `ClipKind`, and the spoken order of one role's set (design §2.4; `ClipKind`'s own javadoc): the opening, then per
#: part its passage and its items (an item's follow-up right after it), the pilot ask, thanks. DIDNT_CATCH and, since
#: keel-cloud 099 (contract 18), IS_THAT_RIGHT have no place in the order; the composer writes them last.
#: Spec 051 (keel-cloud 103): FOLLOW_UP, last in the enum; the composer writes a role's between PILOT and THANKS.
#: Spec 124 FR-1 (keel-cloud 194, contract 57): CONDITION, last in the enum -- the condition said aloud (*{question} Yes
#: or no.*), one a role, no item; in the spoken order before the gate's ITEM on a gated link, after the OPENING
#: elsewhere. A recording from before 194 holds none and is not refused.
#: Spec 174 (keel-cloud 272, 286, 287 at keel-cloud-docs `37e62aef`): the enum's nine since -- the solution link's
#: three (`TO_THE_FILM`, `PLATE_BEFORE`, `PLATE_AFTER`) and the player's six fixed lines (`PLAYER_LINES`: 286's three,
#: 287's three story follow-ups), recorded with the link's clips and said only when the player needs them.
#: Spec 179 FR-3 (keel-cloud 295 FR-1, contract 106): CHECK, last in the enum -- the problem check said aloud on the
#: money link (`Interview.problemCheck.question` as served, nothing added: the page shows Yes / No), one a role, no
#: item, made at link set-up as CONDITION is; in the spoken order after the OPENING (and the CONDITION where a screener
#: is asked), before the plate (`PLATE_BEFORE`) or the idea (`SOLUTION`). Never replaceable, never backfilled: a
#: recording from before 295 holds none and the page asks the check as text.
KINDS = ("OPENING", "PROBLEM", "ITEM", "ITEM_MORE", "SOLUTION", "COMMERCIAL", "DIDNT_CATCH", "PILOT", "THANKS",
         "IS_THAT_RIGHT", "FOLLOW_UP", "CONDITION", "TO_THE_FILM", "PLATE_BEFORE", "PLATE_AFTER", "ANYTHING_ELSE",
         "GOT_IT", "TWO_MINUTES", "STORY_WAY", "STORY_LIMIT", "STORY_COST", "CHECK")
#: keel-cloud 286 FR-2 / 287 FR-4 (`PassageComposer.PLAYER_LINES`): the player's fixed lines, in the order they close
#: a set.
PLAYER_LINES = ("ANYTHING_ELSE", "GOT_IT", "TWO_MINUTES", "STORY_WAY", "STORY_LIMIT", "STORY_COST")
#: The clips said only when an answer asks for them -- never in the spoken order (103: the follow-up, only when the
#: walk finds its rung; spec 174: the player's fixed lines).
UNSPOKEN = ("DIDNT_CATCH", "IS_THAT_RIGHT", "FOLLOW_UP") + PLAYER_LINES
PASSAGES = ("PROBLEM", "SOLUTION", "COMMERCIAL")
#: Which passage introduces a part, by the part's vector (`InterviewPart.vector` on the wire, or its number).
PASSAGE_OF_VECTOR = {"PROBLEM": "PROBLEM", "SOLUTION": "SOLUTION", "COMMERCIAL": "COMMERCIAL"}
PASSAGE_OF_PART = {1: "PROBLEM", 2: "SOLUTION", 3: "COMMERCIAL"}
#: The roles a clip is for (`RespondentLink`): the primary link's, and the decision-maker's commercial link's.
ROLES = ("PRIMARY", "COMMERCIAL_B2B")

# ------------------------------------------------------------------------------ the fake renderer (FR-C)

#: The stack's virtual delay (`application.yml` default for the stack) and the recorder's poll (FR-E).
FAKE_DELAY_S = 3
POLL_S = 10
#: Spec 044 judgement call 2: the fake's 3 s and the 10 s poll fit in this, so the leg waits no longer.
READY_WITHIN_S = 30
SECONDS_PER_WORD = 0.1
FAKE_CLIP = Path("src/main/resources/keel/interviewer/fake-clip.mp4")


def fake_clip_bytes(keel_cloud: Path) -> int | None:
    """The size of the one mp4 the fake hands back for every clip, read from keel-cloud's own resource."""
    path = Path(keel_cloud) / FAKE_CLIP
    return path.stat().st_size if path.is_file() else None


def words(text: str) -> int:
    return len([w for w in re.split(r"\s+", text or "") if w])


def fake_seconds(script: str) -> float:
    """What the fake reports as a clip's length (`FakeInterviewerRenders.seconds`): 0.1 s a word, to a tenth, never
    under the one second its file holds."""
    return max(1.0, round(words(script) * SECONDS_PER_WORD * 10) / 10.0)


# --------------------------------------------------------------------------------- reading a recording

# ------------------------------------------------------------------------- the ladder (spec 051, keel-cloud 103)

#: The registry's word for a rung whose against set is the founder's lock, read as `Compare` scores it (Price's
#: `ordinal_band`, Buyer and payer's `first_supports`): `FollowUpBlock.LOCK_RULE`.
LOCK_RULE = "lock_rule"
#: The keel-cloud commit of `Ladder.java` the copy below follows (spec 064 FR-7: keel-cloud 118's ladder, the
#: registry's `follow_up` blocks with their `also` stems; `tests/test_follow_up_ladder.py` holds it to the registry export
#: the stack runs). Spec 086 FR-5: keel-cloud 154's rows (`9f78b765`), every rung naming the thing.
#: Spec 089 FR-4: keel-cloud 159's Relative advantage rung (`1cf2ebc3`) -- against the scale's last two, *... wouldn't
#: make much difference on your last {occasion}. What would make {job} better for you, if anything?*, a *worse* said as
#: worse. Spec 093 FR-2: keel-cloud 161's Current solution rung (`b009fac8`) -- *You said {phrase} works for you. What
#: keeps it working?*, `{phrase}` the locked phrase as the question says it.
#: Spec 118 (keel-cloud 182 FR-5, 183 FR-1, 184 FR-7; keel-cloud-docs `f3f0d99e`): Purchase friction's one rung is the
#: lock's (`duration_band`: a band above the founder's time, or on a list with no time *a long time*), *What would take
#: the time in buying {solution_name}?*, its second stem gone; Compatibility gains the second stem *What steps did it
#: take?* on *Yes, with some steps* (a permission or a fact; never the ability's *Yes, most of the time*); a person's
#: questions go first to the failing line with the fewest whys so far (`fewest_first`).
#: Spec 132 FR-15 (keel-cloud 208, keel-cloud-docs `7c96988d`): the follow-up says the pick back as a person says it --
#: Importance's base stem *What mattered more to you than {founder_item}?* (a lock with no own item; it read *You did not
#: pick {founder_item} as one to make easier. ...*), Compatibility's second stem *You said yes, with some steps. What did
#: you have to do?* (*What steps did it take?*, its heading unchanged), and Importance's and Compatibility's named
#: wordings (`NAMED`, `ALSO_NAMED`); Price's band and Purchase friction's duration band said back (`band_written`,
#: `duration_said`), a percent in words on a whole text's spoken line (`percent_said`).
#: Spec 177 FR-1 (keel-cloud 293, registry VERSION 10, keel-cloud-docs `4a0caa30`): **the ladder of record** -- every follow-up says the answer
#: back -- one wording per rung, `text` = `spoken` (the caption is what the clip says), filled per person
#: (`FollowUpComposer.compose`); each block's `fallback` is the pre-made clip's line, in a form with no answer in it;
#: Importance's `several` / `none` and Adoption friction's `shorter` forms (`FORMS`); Frequency's second stem on Never
#: after a Yes (`ALSO`); the named wordings of 200 / 208 retired (`NAMED_RETIRED_293`). The copy is held to the registry
#: the stack runs by `tests/test_the_follow_ups_judged_177.py`.
LADDER_SHA_293 = "4a0caa30"
#: `(dimension, against, text, spoken)`, in registry order -- the nine rungs of registry 10 (keel-cloud 270's gate and
#: Frequency rungs, 269's Current solution and 288's Commitment gone); `text` and `spoken` the same words since 293.
LADDER_293: tuple[tuple[str, tuple[str, ...] | str, str, str], ...] = (
    ("problem.prevalence", ("NO",),
     "How do you {job}, and why doesn't this issue happen to you?",
     "How do you {job}, and why doesn't this issue happen to you?"),
    ("problem.frequency", ("about_half", "now_and_then"),
     "You said {their_answer}. What's different on the times it doesn't happen?",
     "You said {their_answer}. What's different on the times it doesn't happen?"),
    ("problem.importance", ("none_of_these",),
     "Why does {their_pick} matter more to you than {own_short}?",
     "Why does {their_pick} matter more to you than {own_short}?"),
    ("solution.compatibility", ("no",),
     "You said no. What would get in the way of {task_ing} with {name}?",
     "You said no. What would get in the way of {task_ing} with {name}?"),
    ("solution.relative_advantage", ("no",),
     "You said no. What would {name} have to do better than the way you do it today?",
     "You said no. What would {name} have to do better than the way you do it today?"),
    ("solution.adoption_friction", ("no",),
     "You said no. What makes {the_setup} a trouble to start?",
     "You said no. What makes {the_setup} a trouble to start?"),
    ("commercial.price", LOCK_RULE,
     "You said {band}. What would make {name} worth more to you than that?",
     "You said {band}. What would make {name} worth more to you than that?"),
    ("commercial.buyer_payer_alignment", LOCK_RULE,
     "You said {their_answer}. Who, and what did they need to see?",
     "You said {their_answer}. Who, and what did they need to see?"),
    ("commercial.purchase_friction", LOCK_RULE,
     "You said {their_answer}. What would take that time when buying {name}?",
     "You said {their_answer}. What would take that time when buying {name}?"),
)
RUNGS_293 = tuple(r[0] for r in LADDER_293)
#: keel-cloud 293 FR-3 (`FollowUpBlock.fallback`): the line the pre-made clip says, filled with the project's words at
#: link set-up (`FollowUpComposer.clip`, `lockValues`) -- the same for everyone on the role's link, no answer in it;
#: served as `Interview.followUps[].spoken` and as `FollowUpQuestion.text` where the filled line fails the sense check.
FALLBACKS: dict[str, str] = {
    "problem.prevalence": "How do you {job}, and why doesn't this issue happen to you?",
    "problem.frequency": "What's different on the times it doesn't happen?",
    "problem.importance": "Why did the ones you picked matter more to you?",
    "solution.compatibility": "What would get in the way of {task_ing} with {name}?",
    "solution.relative_advantage": "What would {name} have to do better than the way you do it today?",
    "solution.adoption_friction": "What makes starting with {name} a trouble?",
    "commercial.price": "What would make {name} worth more to you?",
    "commercial.buyer_payer_alignment": "Who had to agree, and what did they need to see?",
    "commercial.purchase_friction": "What would take the time when buying {name}?",
}
#: keel-cloud 293 FR-1 (`FollowUpBlock.Forms`): Importance's `several` (two picks) and `none` (*None of these*) forms,
#: Adoption friction's `shorter` (where no setup row is named, or the line runs past the cap).
#: Spec 179 FR-3 (keel-cloud 295 FR-3, registry VERSION 10's words): Importance's `shorter` -- two picks past the cap
#: say *those two*, never the one-pick form that drops a pick.
FORMS: dict[str, dict[str, str]] = {
    "problem.importance": {
        "several": "Why do {their_pick} and {their_next} matter more to you than {own_short}?",
        "none": "You said none of these. What would you most like made easier instead?",
        "shorter": "Why do those two matter more to you than {own_short}?"},
    "solution.adoption_friction": {"shorter": "You said no. What makes starting with {name} a trouble?"},
}
#: Keel-cloud 118 FR-4 (`FollowUpBlock.Also`): a rung's second stem, asked on the answers it names --
#: `{dimension: (on, text template, spoken wording, heading)}`. Since keel-cloud 293 the one second stem is Frequency's
#: Never after a Yes at the gate (270 FR-1); Compatibility's and Commitment's second stems went with 272 / 288.
ALSO_293: dict[str, tuple[tuple[str, ...], str, str, str]] = {
    "problem.frequency": (("never",), "You said never. But it happened to you that time. What was different?",
                          "You said never. But it happened to you that time. What was different?", "A yes, then never"),
}
#: keel-cloud 293 FR-3: the second stem's fallback (the pre-made `#also` clip's line).
ALSO_FALLBACKS: dict[str, str] = {"problem.frequency": "It happened to you that time. What was different?"}
#: keel-cloud 293 (`FollowUpComposer.WOULD_NOT_PAY_FALLBACK`): Price's would-not-pay line's own fallback clip
#: (`commercial.price#would_not_pay`, the same words on every project).
WOULD_NOT_PAY_FALLBACK = "What would change your mind?"
#: Spec 177: the second stems of keel-cloud 118 / 183 / 208 before 293, kept for a record from before (Compatibility's
#: *Yes, with some steps* and Commitment's *Yes, after trying*; 272 and 288 retired their rungs' forms).
ALSO_RETIRED_293: dict[str, tuple[tuple[str, ...], str, str, str]] = {
    "solution.compatibility": (("yes_with_steps",), "You said yes, with some steps. What did you have to do?",
                               "You said yes, with some steps. What did you have to do?", "What steps did it take?"),
    "solution.adoption_friction": (("yes_if_worth_it",), "What would make {solution_name} clearly worth it to you?",
                                   "What would make {solution_name} clearly worth it to you?",
                                   "What would make it clearly worth it?"),
    "commercial.commitment": (("yes_after_trying",), "What would {smaller_step} have to show you?",
                              "What would {smaller_step} have to show you?",
                              "What would the first step have to show?"),
}
#: `FollowUpBlock.SAID_BACK` (keel-cloud 293 FR-4c): the placeholders that say the person's or the founder's row back --
#: each must have words, none pasted whole past the short form's cap (`SAID_MAX_WORDS`).
SAID_BACK = ("{their_pick}", "{their_next}", "{own_short}", "{their_answer}")
#: `FollowUpBlock.PLACEHOLDERS` (keel-cloud 293): every placeholder a wording may hold.
PLACEHOLDERS = ("{their_picks}", "{founder_item}", "{their_answer}", "{condition}", "{would}", "{benefit}",
                "{occasion}", "{effort}", "{band}", "{smaller_step}", "{job}", "{solution_name}", "{step}", "{phrase}",
                "{short_name}", "{smaller_name}", "{their_pick}", "{their_next}", "{name}", "{task_ing}",
                "{own_short}", "{the_setup}")
#: `FollowUpBlock.SPOKEN_PLACEHOLDERS` (keel-cloud 154 / 293): the project's words a fallback may hold -- never a
#: person's answer.
SPOKEN_PLACEHOLDERS = ("{job}", "{task_ing}", "{name}", "{solution_name}", "{occasion}", "{founder_item}",
                       "{effort}", "{step}", "{smaller_step}", "{phrase}", "{short_name}", "{smaller_name}")
#: keel-cloud 293's sense check (`FollowUpComposer.sense`), the reasons a filled line falls to its fallback -- logged as
#: `follow-up fallback: rung=... apart=... reason=...`, never the words.
SENSE_REASONS = ("unfilled", "over_the_cap", "pasted_whole", "grammar", "not_one_question")
#: keel-cloud 293 FR-2 (`InterviewService.SPOKEN_BUDGET`): the seconds Keel's voice has to say the filled line on the
#: spot; past it the fallback clip. The log lines the service writes per line said / fallen back.
SPOKEN_BUDGET_S = 8
SPOKEN_LOG = "follow-up spoken:"
FALLBACK_LOG = "follow-up fallback:"
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def sentences(text: str | None) -> list[str]:
    """`IdeaLines.sentences`: a line's sentences, split after a full stop, a question or an exclamation mark."""
    return [s for s in _SENTENCE_END.split(str(text or "").strip()) if s]


def sense(line: str | None, placeholders, values: dict) -> str | None:
    """keel-cloud 293 FR-4 (`FollowUpComposer.sense`): why a filled line falls to its fallback, or None. In order: a
    said-back slot (`SAID_BACK`, `{the_setup}`) of the wording with no words is `unfilled` (and so is a line with a
    placeholder left in it); a sentence past `STEM_MAX_WORDS` is `over_the_cap`; a said-back value past `SAID_MAX_WORDS`
    is `pasted_whole`; `StrangerGrammar.grammar`'s hit is `grammar` (read off the cloud's log, never mirrored here --
    spec 177 judgement call); other than exactly one question mark, at the end, is `not_one_question`."""
    for placeholder in placeholders or ():
        if (placeholder in SAID_BACK or placeholder == "{the_setup}") and not str(values.get(placeholder) or "").strip():
            return "unfilled"
    if not line or not line.strip() or "{" in line or "}" in line:
        return "unfilled"
    for sentence in sentences(line):
        if words(sentence) > STEM_MAX_WORDS:
            return "over_the_cap"
    for placeholder in placeholders or ():
        if placeholder in SAID_BACK and words(str(values.get(placeholder) or "")) > SAID_MAX_WORDS:
            return "pasted_whole"
    if not line.endswith("?") or line.index("?") != len(line) - 1:
        return "not_one_question"
    return None


#: `PurchaseFriction.saidBack` (keel-cloud 295 FR-3): the three answers from before 182 by their short form.
_SAID_BACK_OPENINGS = ("Yes, and it would take ", "Yes, but it would be ", "No, ")


def said_back(code: str | None, label: str | None) -> str | None:
    """`PurchaseFriction.saidBack` (spec 179 FR-3, keel-cloud 295 FR-3; the judge of eval 177, *pay-money-2a*: *Yes,
    and it would take a long time* pasted whole fell to the fallback): the option a person picked as they would say it
    back inside the follow-up (`{their_answer}`) -- a duration band's own words (`duration_said`: *1 to 3 months*,
    *under 2 weeks*); the three answers from before 182 by their short form, *a long time*, *quick*, *it wouldn't be
    needed*. Read off the served label, never a trade's word; None where there is none."""
    if label is None or not str(label).strip():
        return None
    if code is not None and str(code).startswith("days_"):
        return duration_said(label)
    said = str(label).strip()
    for opening in _SAID_BACK_OPENINGS:
        if said.lower().startswith(opening.lower()):
            said = said[len(opening):].strip()
            break
    return lower(said)


def wording_of(dimension: str, picks: int, values: dict, *, also: bool = False) -> str:
    """`FollowUpComposer.wording` (keel-cloud 293 FR-1): the wording a stem reads for this answer -- Importance's `none`
    form for *None of these* (no pick), its `several` form for two picks, else its `text`; a block whose said-back slot
    has no words (Adoption friction with no setup row named) reads its `shorter` form at once; the second stem's text
    where `also`."""
    if also:
        return ALSO_293[dimension][1]
    forms = FORMS.get(dimension) or {}
    if dimension == "problem.importance":
        if picks == 0 and forms.get("none"):
            return forms["none"]
        if picks > 1 and forms.get("several"):
            return forms["several"]
    text = rung_293(dimension)[2]
    shorter = forms.get("shorter")
    if shorter and any(p not in placeholders_in(shorter) and not str(values.get(p) or "").strip()
                       for p in placeholders_in(text)):
        return shorter
    return text


def shorter_of(dimension: str, picks: int) -> str | None:
    """`FollowUpComposer.shorter` (keel-cloud 293 FR-4b; spec 179 FR-3, keel-cloud 295 FR-3): the shorter form a line
    past the cap falls to -- the block's `shorter` (Importance's *Why do those two matter more to you than
    {own_short}?* on two picks alone, as `FollowUpComposer.wording` reads it only past the cap; 293's one-pick form
    that dropped a pick is gone); None where the block has none."""
    if dimension == "problem.importance" and picks < 2:
        return None
    return (FORMS.get(dimension) or {}).get("shorter")


def placeholders_in(text: str | None) -> list[str]:
    """`FollowUpBlock.placeholdersIn`: the placeholders a wording holds, in order."""
    return re.findall(r"\{[^{}]*\}", str(text or ""))


def compose(dimension: str, values: dict, *, picks: int = 0, also: bool = False, would_not_pay: bool = False,
            name: str | None = None) -> dict:
    """`FollowUpComposer.compose` (keel-cloud 293 FR-1, FR-4): one stem's line for one person -- the wording by the
    answer, filled, the sense check, the shorter form on a failing line and the check again, the fallback (the pre-made
    clip's words, `fallback_filled`) where it still fails; `{text, spoken, fallback, reason}`, `text` = `spoken`. Price's
    would-not-pay line (`would_not_pay_text`) with its own fallback (`WOULD_NOT_PAY_FALLBACK`)."""
    fallback = WOULD_NOT_PAY_FALLBACK if would_not_pay else fallback_filled(dimension, values, also=also)
    if would_not_pay:
        line = would_not_pay_text(name if name is not None else values.get("{name}"))
        reason = sense(line, [], values)
    else:
        wording = wording_of(dimension, picks, values, also=also)
        line = fill_wording(wording, values)
        reason = sense(line, placeholders_in(wording), values)
        if reason is not None and not also:
            shorter = shorter_of(dimension, picks)
            if shorter is not None:
                line = fill_wording(shorter, values)
                reason = sense(line, placeholders_in(shorter), values)
    said = percent_said(fallback if reason is not None else line)
    return {"text": said, "spoken": said, "fallback": percent_said(fallback), "reason": reason}


def fallback_filled(dimension: str, values: dict, *, also: bool = False) -> str:
    """`FollowUpComposer.clip` (keel-cloud 293 FR-3): the stem's fallback with the project's words filled -- what the
    pre-made clip says and `Interview.followUps[].spoken` carries."""
    text = ALSO_FALLBACKS[dimension] if also else FALLBACKS[dimension]
    return fill_wording(text, values)


def the_setup(rows) -> str | None:
    """`FollowUpComposer.theSetup` (keel-cloud 293 FR-1): the setup rows as Adoption friction's question says them --
    each row that opens on *to* said in its -ing form after *What makes* (*connecting the two hour systems*), joined
    with *and*; None where no row is named. The question's own room (how many rows fit) is the cloud's: here every row
    given is said."""
    from harness import vectors_script as vs_mod                       # noqa: PLC0415
    said = []
    for row in rows or []:
        one = str(row or "").strip()
        if not one:
            continue
        said.append(vs_mod.gerund(one[3:]) if one.startswith("to ") else one)
    if not said:
        return None
    return said[0] if len(said) == 1 else ", ".join(said[:-1]) + " and " + said[-1]




def rung_293(dimension: str) -> tuple | None:
    """The rung of registry 10 (`LADDER_293`) for a dimension, or None (no follow-up: Existing sacrifice, Ability to pay)."""
    return next((r for r in LADDER_293 if r[0] == dimension), None)


def walks_293(link: str, b2b: bool) -> tuple[str, ...]:
    """`Ladder.walks(link, b2b)` on registry 10: the decision-maker's link the three commercial rungs, a B2B study's
    primary link the six of parts 1 and 2, a B2C study's primary link all nine."""
    if link == "COMMERCIAL_B2B":
        return tuple(r for r in RUNGS_293 if r.startswith("commercial."))
    if b2b:
        return tuple(r for r in RUNGS_293 if not r.startswith("commercial."))
    return RUNGS_293


#: The keel-cloud commit of `Ladder.java` the copy below follows (spec 064 FR-7: keel-cloud 118's ladder, the
#: registry's `follow_up` blocks with their `also` stems; `tests/test_follow_up_ladder.py` holds it to the registry export
#: the stack runs). Spec 086 FR-5: keel-cloud 154's rows (`9f78b765`), every rung naming the thing.
#: Spec 089 FR-4: keel-cloud 159's Relative advantage rung (`1cf2ebc3`) -- against the scale's last two, *... wouldn't
#: make much difference on your last {occasion}. What would make {job} better for you, if anything?*, a *worse* said as
#: worse. Spec 093 FR-2: keel-cloud 161's Current solution rung (`b009fac8`) -- *You said {phrase} works for you. What
#: keeps it working?*, `{phrase}` the locked phrase as the question says it.
#: Spec 118 (keel-cloud 182 FR-5, 183 FR-1, 184 FR-7; keel-cloud-docs `f3f0d99e`): Purchase friction's one rung is the
#: lock's (`duration_band`: a band above the founder's time, or on a list with no time *a long time*), *What would take
#: the time in buying {solution_name}?*, its second stem gone; Compatibility gains the second stem *What steps did it
#: take?* on *Yes, with some steps* (a permission or a fact; never the ability's *Yes, most of the time*); a person's
#: questions go first to the failing line with the fewest whys so far (`fewest_first`).
#: Spec 132 FR-15 (keel-cloud 208, keel-cloud-docs `7c96988d`): the follow-up says the pick back as a person says it --
#: Importance's base stem *What mattered more to you than {founder_item}?* (a lock with no own item; it read *You did not
#: pick {founder_item} as one to make easier. ...*), Compatibility's second stem *You said yes, with some steps. What did
#: you have to do?* (*What steps did it take?*, its heading unchanged), and Importance's and Compatibility's named
#: wordings (`NAMED`, `ALSO_NAMED`); Price's band and Purchase friction's duration band said back (`band_written`,
#: `duration_said`), a percent in words on a whole text's spoken line (`percent_said`).
LADDER_SHA = "7c96988d"
#: Design §2, as the registry carries it since keel-cloud 118: `(dimension, against, text template, spoken wording)`, in
#: registry order. Purchase friction is a rung now (its quick / not-needed answers are against the fear); Adoption
#: friction's and Commitment's stems are the plain questions of 118 FR-4. Since keel-cloud 154 (spec 086 FR-5) every rung
#: names the thing -- `{job}` (the job as an -ing phrase), `{solution_name}` (the idea's name, *it* where none), `{step}`
#: (Commitment's step as an -ing phrase), `{effort}` (the tested effort as an -ing phrase) -- and a spoken line may hold
#: the project's words (`FollowUpBlock.SPOKEN_PLACEHOLDERS`), filled as the clip recorded at the lock says them.
LADDER: tuple[tuple[str, tuple[str, ...] | str, str, str], ...] = (
    ("problem.importance", ("none_of_these",),
     "What mattered more to you than {founder_item}?",
     "What mattered more to you than {founder_item}?"),
    # spec 093 FR-2 (keel-cloud 161 T003): the rung says the founder's phrase, `{phrase}` (was *your way of {job}*)
    ("problem.current_solution_satisfaction", ("outcome_1", "outcome_2"),
     "You said {phrase} works for you. What keeps it working?",
     "You said {phrase} works for you. What keeps it working?"),
    ("solution.compatibility", ("only_with_help", "no"),
     "You said you couldn't {condition}. What got in the way?",
     "You said {solution_name} would be hard to fit into your setup. What gets in the way?"),
    ("solution.relative_advantage", ("no_difference", "worse"),
     "You said {solution_name} wouldn't make much difference on your last {occasion}. What would make {job} better for "
     "you, if anything?",
     "You said {solution_name} wouldn't make much difference on your last {occasion}. What would make {job} better for "
     "you, if anything?"),
    ("solution.adoption_friction", ("probably_not", "no"),
     "What makes {effort} too much trouble for you?",
     "What makes {effort} too much trouble for you?"),
    ("commercial.price", LOCK_RULE,
     "You put {solution_name} at {band}. What would make it worth more to you?",
     "You put {solution_name} below what we asked. What would make it worth more to you?"),
    ("commercial.buyer_payer_alignment", LOCK_RULE,
     "Who had to agree when you paid for something like {solution_name}, and what did they need to see?",
     "Who had to agree when you paid for something like {solution_name}, and what did they need to see?"),
    ("commercial.purchase_friction", LOCK_RULE,
     "What would take the time in buying {solution_name}?",
     "What would take the time in buying {solution_name}?"),
    ("commercial.commitment", ("probably_not", "no"),
     "What would you start with instead of {step}?",
     "What would you start with instead of {step}?"),
)
RUNGS = tuple(r[0] for r in LADDER)
#: Keel-cloud 118 FR-4 (`FollowUpBlock.Also`): a rung's second stem, asked on the answers it names (the conditional yes,
#: the long purchase) -- `{dimension: (on, text template, spoken wording, heading)}`.
ALSO: dict[str, tuple[tuple[str, ...], str, str, str]] = {
    # spec 118 (keel-cloud 183 FR-1 / T003): the founder's words, one short question, the clip the same
    # spec 132 FR-15 (keel-cloud 208 FR-2): the pick said back first, then the one question; the heading unchanged
    "solution.compatibility": (("yes_with_steps",), "You said yes, with some steps. What did you have to do?",
                               "You said yes, with some steps. What did you have to do?", "What steps did it take?"),
    "solution.adoption_friction": (("yes_if_worth_it",), "What would make {solution_name} clearly worth it to you?",
                                   "What would make {solution_name} clearly worth it to you?",
                                   "What would make it clearly worth it?"),
    "commercial.commitment": (("yes_after_trying",), "What would {smaller_step} have to show you?",
                              "What would {smaller_step} have to show you?",
                              "What would the first step have to show?"),
}
#: Keel-cloud 155 FR-2 (amended; `SavedList.ONLY_IF`): Adoption friction's conditional yes as served where the lock's
#: item carries a condition -- *Only if {condition}* (else the registry's fixed *Yes, if it was clearly worth it*).
ONLY_IF = "Only if "
#: Keel-cloud 174 FR-7 (`FollowUpComposer.onlyIfSaidBack`, spec 115 FR-3; 13-aircaps R2: *"'look like' is vague for
#: something as practical as connecting glasses to a phone"*): the follow-up asks for the event. It asked *What would
#: that need to look like?* from 155 to 173 (`ONLY_IF_ASK_BEFORE_174`); the clip recorded at the lock for the rung keeps
#: 154's words, and the line is spoken as it reads.
ONLY_IF_ASK = "What would have to happen for that to be true?"
ONLY_IF_ASK_BEFORE_174 = "What would that need to look like?"


def only_if_said_back(condition: str) -> str:
    """keel-cloud `FollowUpComposer.onlyIfSaidBack` (155 FR-2, 174 FR-7): the conditional yes said back as the person's
    own condition, as served -- *You said only if I could try it on one site first. What would have to happen for that
    to be true?*."""
    return f"You said only if {condition}. {ONLY_IF_ASK}"


#: Design §2's rungs with no question since keel-cloud 118 (a gate No ends the interview; a number has no why; derived).
NO_FOLLOW_UP = ("commercial.existing_sacrifice", "commercial.ability_to_pay")
#: Before keel-cloud 270 (spec 161 FR-7): the gate and Frequency carried no follow-up either -- a record from then reads so.
NO_FOLLOW_UP_BEFORE_270 = ("problem.prevalence", "problem.frequency", "commercial.existing_sacrifice",
                           "commercial.ability_to_pay")
#: `PassageComposer.ONE_MORE_THING` (keel-cloud 144 FR-2, spec 075 FR-5): every FOLLOW_UP clip opens on it, first or
#: second, on the spot or at the end (the ALSO stems too); the screens' one kicker is *One more thing* (keel-web 126
#: FR-5: *About that* and *One last thing* are gone).
ONE_MORE_THING = "One more thing."
FOLLOW_UP_KICKER = "One more thing"
#: The lead-in before keel-cloud 144 (`ONE_LAST_THING`): a READY recording whose FOLLOW_UP clips still say it is
#: re-rendered once each, at no charge (144 FR-2); no clip composed since says it.
RETIRED_LEAD_IN = "One last thing."
#: Spec 075 (keel-cloud 142 `MAX_FOLLOW_UPS`, keel-web 124): at most two follow-ups an interview, a skipped one counted.
MAX_FOLLOW_UPS = 3
#: Buyer and payer's fixed answers and the one that supports when "Nobody else" is tested (`Compare.BUYER_DECIDED_ALONE`)
#: -- with a named role tested the registry's `supports`: since keel-cloud 145 FR-2 (spec 076 FR-2) direction-aware,
#: `had_to_agree` and `decided_alone` both (the two *someone else* answers count against).
#: Since keel-cloud 198 FR-4 the four in the registry's new order, the person's own answer first (`decided_alone`); the
#: codes and supports unmoved.
BUYER_ANSWERS = ("decided_alone", "had_to_agree", "someone_else_agreed", "someone_else_decided")
BUYER_ALONE = "decided_alone"
BUYER_SUPPORTS = ("had_to_agree", "decided_alone")
#: `PriceLadder.POINTS` and its escape below every band.
PRICE_POINTS = (1, 2, 5, 10, 20, 50, 100, 250, 500, 1_000, 2_500, 5_000, 10_000)
WOULD_NOT_PAY = "would_not_pay"
#: `FollowUpComposer.DEFAULTS` / `WOULD_NOT_PAY_BAND`: what a placeholder says when its words are missing. keel-cloud 154
#: (spec 086 FR-5): `{job}` *doing this*, `{solution_name}` *it*, `{step}` *that step*; `{effort}` *doing that* (its slot
#: is an -ing phrase now; it read *do that*).
FILL_DEFAULTS = {"{their_picks}": "other difficulties", "{founder_item}": "this one",
                 "{their_answer}": "that", "{condition}": "do that", "{would}": "be hard",
                 "{benefit}": "it", "{occasion}": "time", "{effort}": "doing that", "{band}": "less than we asked",
                 "{smaller_step}": "that first step", "{job}": "do this", "{solution_name}": "it",
                 "{step}": "that step", "{phrase}": "the way you do it",
                 # keel-cloud 200 (spec 129): never read -- a named wording is said only where its short name is present
                 "{short_name}": "that", "{smaller_name}": "that first step",
                 # keel-cloud 208 (spec 132 FR-15): the person's own picks, said back where they were made
                 "{their_pick}": "the one you picked", "{their_next}": "the other one",
                 # keel-cloud 293 (spec 177 FR-1): the brand's name, the job as the person does it, the own row's short
                 # form, the setup -- read only where the sense check lets a project word stand in
                 "{name}": "it", "{task_ing}": "doing it this way", "{own_short}": "the one we asked about",
                 "{the_setup}": "the setup"}
#: keel-cloud 200 FR-3 (spec 129; registry `follow_up.named`, `FollowUpBlock.Named`): the wordings a rung said where the
#: row it refers back to carried its hidden short name. **Retired by keel-cloud 293 (spec 177 FR-1)**: one wording with
#: its placeholders replaces `text` / `spoken` / `one` / `several`, and the loader refuses a `named` block; `NAMED` and
#: `ALSO_NAMED` are empty, so `named_of` finds none and every line is composed (`compose`). The wordings of 200 / 208 are
#: kept here for a record from before.
NAMED_RETIRED_293: dict[str, dict[str, str]] = {
    "problem.importance": {
        "text": "You said none of these. What would you most like made easier instead?",
        "spoken": "What mattered more to you than {short_name}?",
        "one": "You picked {their_pick} over {short_name}. Why did that matter more to you?",
        "several": "You picked {their_pick} and {their_next} over {short_name}. Why did those matter more to you?"},
    "solution.relative_advantage": {
        "text": "You said {solution_name} wouldn't make much difference on your last {occasion}. What would make "
                "{short_name} better for you, if anything?",
        "spoken": "You said {solution_name} wouldn't make much difference on your last {occasion}. What would make "
                  "{short_name} better for you, if anything?"},
    "solution.adoption_friction": {
        "text": "What makes {short_name} too much trouble for you?",
        "spoken": "What makes {short_name} too much trouble for you?"},
    "commercial.commitment": {
        "text": "What would you start with instead of {short_name}?",
        "spoken": "What would you start with instead of {short_name}?"},
}
#: keel-cloud 200's named wordings as the pre-293 walk reads them (`named_of`): the record from before.
NAMED: dict[str, dict[str, str]] = dict(NAMED_RETIRED_293)
#: Spec 161 (keel-cloud 269 FR-5): Current solution's named wording, retired with it -- kept for a record from before.
NAMED_RETIRED_269 = {"problem.current_solution_satisfaction": {
    "text": "You said {short_name} works for you. What keeps it working?",
    "spoken": "You said {short_name} works for you. What keeps it working?"}}
#: keel-cloud 200 FR-3: the second stems' named wordings (`also.named`), retired by 293 with the named forms (kept for
#: a record from before, `ALSO_NAMED` the walk's table).
ALSO_NAMED_RETIRED_293: dict[str, dict[str, str]] = {
    "solution.compatibility": {"text": "You said yes, with some steps. What went into {short_name} for that {occasion}?",
                               "spoken": "You said yes, with some steps. What went into {short_name} for that "
                                         "{occasion}?"},
    "commercial.commitment": {"text": "What would {smaller_name} have to show you?",
                              "spoken": "What would {smaller_name} have to show you?"},
}
ALSO_NAMED: dict[str, dict[str, str]] = dict(ALSO_NAMED_RETIRED_293)
#: `FollowUpComposer.SHORT_NAMES`: the placeholders a named wording says a short name by.
SHORT_NAMES = ("{short_name}", "{smaller_name}")
#: `ItemFrames.NOTHING_ELSE`: Importance's *Nothing else*, never counted among the picks.
NOTHING_ELSE_CODE = "nothing_else"


def named_of(dimension: str, values: dict, *, also: bool = False) -> dict | None:
    """keel-cloud 200 (`FollowUpComposer.named`): the stem's named wordings where every short name they say is in
    `values`; None otherwise (today's wording: a project confirmed before 200, a row with no short name)."""
    block = (ALSO_NAMED if also else NAMED).get(dimension)
    if not block:
        return None
    for wording in block.values():
        for placeholder in re.findall(r"\{[a-z_]+\}", wording):
            if placeholder in SHORT_NAMES and not str(values.get(placeholder) or "").strip():
                return None
    return block


def named_text(block: dict, picks: int) -> str:
    """`FollowUpBlock.Named.text(picks)`: `one` for one pick, `several` for more, else `text`."""
    if picks == 1 and block.get("one"):
        return block["one"]
    return block["several"] if picks > 1 and block.get("several") else block["text"]


def picks_counted(dimension: str, codes) -> int:
    """`FollowUpComposer.picks`: how many of Importance's rows the stranger picked -- *Nothing else* aside; 0 on a chip
    (*None of these*) and on every other dimension."""
    if dimension != "problem.importance":
        return 0
    return sum(1 for code in codes or [] if code != NOTHING_ELSE_CODE)


def fill_wording(wording: str, values: dict) -> str:
    """`FollowUpComposer.fill(wording, values)`: every placeholder a wording holds, from `values` or its default."""
    for placeholder in re.findall(r"\{[a-z_]+\}", wording):
        value = values.get(placeholder)
        wording = wording.replace(placeholder, value if value and str(value).strip() else FILL_DEFAULTS[placeholder])
    return wording


def named_pattern(dimension: str, values: dict, *, also: bool = False) -> re.Pattern | None:
    """A served wording read as a named one whatever short name the model wrote (a back-test runs on the model, whose
    hidden names the walk never sees): each named wording of the stem, its short names any two to five words, its other
    placeholders filled from `values`."""
    block = ALSO_NAMED.get(dimension) if also else NAMED.get(dimension)
    if not block:
        return None
    shapes = []
    for wording in dict.fromkeys(block.values()):
        parts = re.split(r"(\{[a-z_]+\})", wording)
        # spec 132 FR-15 (keel-cloud 208 FR-2): a short name, or the row cut where it has none (`said_short`: up to
        # six words, a row with no clean cut as written, at most the row cap); a pick said back by either
        shapes.append("".join(SHORT_FORM if part in SHORT_NAMES
                              else PICK_FORM if part in PICKS_SAID
                              else re.escape(fill_wording(part, values)) if part.startswith("{")
                              else re.escape(part) for part in parts))
    return re.compile("^(?:" + "|".join(shapes) + ")$")


#: Spec 132 FR-15: what `named_pattern` reads a short name as -- two to nine words (a short name's two to five, the row
#: cut's six, a row with no clean cut said as written, at most the row cap of nine) -- and a person's pick, one to nine.
SHORT_FORM = r"\S+(?: \S+){1,8}"
PICK_FORM = r"\S+(?: \S+){0,8}"
#: keel-cloud 208 (`FollowUpBlock.PLACEHOLDERS`): the person's first and second Importance pick, each by its short form;
#: a person's own, so never in a clip.
PICKS_SAID = ("{their_pick}", "{their_next}")
#: keel-cloud 208 (`FollowUpComposer.SAID_MAX_WORDS`): the most words a row is said back in where it has no short name --
#: one more than a short name's five, so a six-word row is kept whole.
SAID_MAX_WORDS = 6
_ALTERNATIVE = re.compile(r"^(.+)\s+(?:or|and)\s+\S.*$", re.S)


def said_short(row: str | None) -> str | None:
    """keel-cloud 208 (`FollowUpComposer.saidShort`): a row said back where it has no short name -- cut to six words by
    its trailing phrases (`ItemFrames.cutToFit`), then a trailing *or* / *and* alternative (*keeping idle cash in the
    bank's treasury money market fund* is *keeping idle cash*), lower-cased mid-sentence; a row with no clean cut is said
    as written, never cut mid-phrase; None for none."""
    from instructions import spoken as spoken_mod                      # noqa: PLC0415
    if row is None or not str(row).strip():
        return None
    whole = str(row).strip()
    cut = spoken_mod.cut_to_fit(whole, SAID_MAX_WORDS)
    while len(cut.split()) > SAID_MAX_WORDS:
        alternative = _ALTERNATIVE.match(cut)
        if not alternative or len(alternative.group(1).split()) < 2:
            return lower(whole)
        cut = spoken_mod.cut_to_fit(alternative.group(1).strip(), SAID_MAX_WORDS)
    return lower(cut)


#: keel-cloud 208 (`SpokenForm.STEM_MAX_WORDS`): the spoken cap a sentence of a follow-up keeps.
STEM_MAX_WORDS = 20


def over_cap(text: str | None) -> bool:
    """keel-cloud 208 (`FollowUpComposer.overCap`): whether a sentence of `text` (`IdeaLines.sentences`) is past the
    spoken cap of 20 words -- two picks past it say the first alone (*Why did that matter more to you?*)."""
    return any(len(t.split()) > STEM_MAX_WORDS for t in re.split(r"(?<=[.!?])\s+", (text or "").strip()) if t.strip())


# --------------------------------------------- keel-cloud 208 FR-1: a band said back as a person says a range

#: `BandSaid.ROUND_WITHIN`: how far a round figure may sit from the edge it stands for (599 is 600, 1,234 stays).
ROUND_WITHIN = 0.015
_FIGURE = r"((?:[^\d\s]{1,4} ?)?)(\d[\d,]*(?:\.\d+)?)(%?)"
_BAND = re.compile(r"(?i)^(under |over )?" + _FIGURE + r"(?:( to under | to )" + _FIGURE + r")?( or more)?(.*)$", re.S)
_WORTH = re.compile(r"(?i)\bworth to you(?:\s+(.+?))?\?\s*$")
_FEE = re.compile(r"(?i)\bwhat fee(?:\s+(.+?))?\s+would feel fair to you\?\s*$")
#: Spec 179 FR-2 (keel-cloud 296 FR-4, `BandSaid.PAY` / `ONE_FEE`): *... how much would you pay for it a month, per
#: site?* and *... what monthly fee on the balance, per site would feel fair to you?*.
_PAY = re.compile(r"(?i)\bwould you pay for it(?:\s+(.+?))?\?\s*$")
_ONE_FEE = re.compile(r"(?i)\bwhat (daily|weekly|monthly|quarterly|yearly)?\s*fee(?: on .+?)?(?:,\s*(per [^,?]+?))?"
                      r"\s+would feel fair to you\?\s*$")


def band_round(value):
    """`BandSaid.round`: the nearest figure of one significant digit, else two, within 1.5% of `value` (599 is 600, 49.99
    is 50, 0.249 is 0.25); else the value as it is (1,234, 12.5, 750). A `Decimal` in, a `Decimal` out."""
    from decimal import ROUND_HALF_UP, Decimal, localcontext            # noqa: PLC0415
    value = Decimal(value)
    if value <= 0:
        return value
    for digits in (1, 2):
        with localcontext() as ctx:
            ctx.prec, ctx.rounding = digits, ROUND_HALF_UP
            rounded = +value
        if abs(rounded - value) / value <= Decimal(str(ROUND_WITHIN)):
            return rounded.normalize()
    return value


def _plain(value) -> str:
    """A `Decimal` without trailing zeros or an exponent (`toPlainString` of `stripTrailingZeros`)."""
    return format(value.normalize(), "f")


def _money(value) -> str:
    """`PriceLadder.money`: a whole figure *1,234*, else two places *12.50*."""
    stripped = value.normalize()
    if stripped == stripped.to_integral():
        return f"{int(stripped):,}"
    return f"{stripped:,.2f}"


def _figure(prefix: str | None, number: str, percent: str | None) -> str:
    """`BandSaid.figure`: one edge at its round figure, its prefix and percent kept, in the screen's number format."""
    from decimal import Decimal                                         # noqa: PLC0415
    rounded = band_round(Decimal(number.replace(",", "")))
    pct = bool(percent)
    said = _plain(rounded) if pct else _money(rounded)
    return (prefix or "") + said + ("%" if pct else "")


def tail_said(tail: str | None) -> str | None:
    """`BandSaid.tailSaid`: a question's or an old label's unit and period as said after an amount -- each *per {unit}*
    part *a {unit}* and first, the period after (*a month, per site* is *a site a month*, *per hotel, once* *a hotel
    once*); None for none."""
    if tail is None or not tail.strip():
        return None
    per, when = [], []
    for part in re.split(r"\s*,\s*", tail):
        said = part.strip()
        if not said:
            continue
        if said.lower().startswith("per "):
            unit = said[4:].strip()
            per.append(("an " if unit[:1] in "aeioAEIO" and unit else "a ") + unit)
        else:
            when.append(said)
    out = per + when
    return " ".join(out) if out else None


def unit_of(question: str | None) -> str | None:
    """`BandSaid.unitOf`: the unit and period the price question asked in, as a person says them after an amount --
    *... be worth to you a month, per site?* is *a site a month*; *What fee a year, per office, would feel fair to you?*
    *an office a year*; None where the question names neither."""
    if question is None or not question.strip():
        return None
    text = question.strip()
    worth, fee, pay = _WORTH.search(text), _FEE.search(text), _PAY.search(text)
    if worth or fee or pay:
        return tail_said(worth.group(1) if worth else fee.group(1) if fee else pay.group(1))
    one_fee = _ONE_FEE.search(text)
    if one_fee:
        # keel-cloud 296: the period is the fee's adjective ("monthly fee"), said after the unit as a period is
        from instructions import chain as chain_mod                        # noqa: PLC0415
        every = one_fee.group(1)
        when = None if every is None else next((chain_mod.CHAIN_PERIOD_WORDS[k] for k, v in chain_mod.FEE_PERIODS.items()
                                                if v.lower() == every.lower()), None)
        per = one_fee.group(2)
        return tail_said((when or "") + ("" if per is None else ("" if when is None else ", ") + per))
    return None


def band_written(label: str | None, unit: str | None) -> str | None:
    """`BandSaid.written`: the band said back, the edges at their round figures and `unit` after them where the label
    carries no words of its own -- *about $250 to $600 a year*, *under $250 a year*, *$5,000 or more a year*; None where
    the label is not a band (*I wouldn't pay for this*)."""
    if label is None or not label.strip():
        return None
    m = _BAND.match(label.strip())
    if not m:
        return None
    lead = (m.group(1) or "").strip().lower()
    low = _figure(m.group(2), m.group(3), m.group(4))
    high = None if m.group(7) is None else _figure(m.group(6), m.group(7), m.group(8))
    or_more = m.group(9) is not None
    rest = (m.group(10) or "").strip()
    own = tail_said(rest) if rest else None
    after = " " + own if own else "" if unit is None or not unit.strip() else " " + unit.strip()
    if high is not None:
        said = f"about {low} to {high}"
    elif lead == "under":
        said = f"under {low}"
    elif lead == "over" or or_more:
        said = f"{low} or more"
    else:
        said = low
    return said + after


def duration_said(label: str | None) -> str | None:
    """`BandSaid.duration`: a duration band said back -- *3 to 6 months*, *6 weeks to 3 months*, *over 6 months*, *under
    2 weeks* -- never *to under*; None where the label is none."""
    if label is None or not label.strip():
        return None
    return lower(label.strip().replace(" to under ", " to "))


_PERCENT = re.compile(r"(\d+(?:\.\d+)?)%")
_FRACTIONS = {"0.01": "a hundredth", "0.02": "two hundredths", "0.05": "five hundredths", "0.1": "a tenth",
              "0.2": "two tenths", "0.25": "a quarter", "0.3": "three tenths", "0.4": "four tenths", "0.5": "half",
              "0.6": "six tenths", "0.7": "seven tenths", "0.75": "three quarters", "0.8": "eight tenths",
              "0.9": "nine tenths"}
_ONES = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
_TEENS = ("ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen")
_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")


def _number_words(n: int) -> str:
    if n < 10:
        return _ONES[n]
    if n < 20:
        return _TEENS[n - 10]
    return _TENS[n // 10] + ("" if n % 10 == 0 else "-" + _number_words(n % 10))


def _whole(value) -> str:
    """`SpokenForm.whole`: 1 to 100 in words, a half said (*two and a half*); a figure past them as written."""
    from decimal import ROUND_FLOOR, Decimal                            # noqa: PLC0415
    floor = value.to_integral_value(rounding=ROUND_FLOOR)
    part = (value - floor).normalize()
    n = int(floor)
    if n > 100 or (part != 0 and part != Decimal("0.5")):
        return _plain(value)
    said = "a hundred" if n == 100 else _number_words(n)
    return said if part == 0 else said + " and a half"


def _percent_words(value) -> str:
    """`SpokenForm.percentWords`: *a quarter of a percent*, *half a percent*, *one percent*, *two and a half percent*."""
    from decimal import Decimal                                         # noqa: PLC0415
    v = value.normalize()
    if v < Decimal(1):
        fraction = _FRACTIONS.get(_plain(v))
        if fraction is not None:
            return "half a percent" if fraction == "half" else fraction + " of a percent"
        return _plain(v) + " percent"
    return _whole(v) + " percent"


def _percent_short(value) -> str:
    """`SpokenForm.percentShort`: a range's low edge, its own *percent* dropped (*a quarter*, *half*, *one*)."""
    said = _percent_words(value)
    if said.endswith(" of a percent"):
        return said[:-len(" of a percent")]
    if said == "half a percent":
        return "half"
    return said[:-len(" percent")] if said.endswith(" percent") else said


def percent_said(label: str | None) -> str | None:
    """keel-cloud 185 / 208 (`SpokenForm.percentSaid`): a text's percents said in words for the voice -- *0.25%* is *a
    quarter of a percent*, *1%* *one percent*; a range's low edge drops its own *of a percent* (*a tenth to a quarter of
    a percent*). A text with no percent as it is."""
    from decimal import Decimal                                         # noqa: PLC0415
    if label is None or "%" not in label:
        return label
    out, at = [], 0
    for m in _PERCENT.finditer(label):
        value = Decimal(m.group(1))
        low = label[m.end():].startswith(" to ")
        out.append(label[at:m.start()])
        out.append(_percent_short(value) if low else _percent_words(value))
        at = m.end()
    out.append(label[at:])
    return "".join(out)
WOULD_NOT_PAY_BAND = "nothing"
#: keel-cloud 130 FR-7 (`FollowUpComposer.WORTH_MORE`): Price's follow-up question after its said-back pick; 154 FR-2:
#: *to you*. **Retired by keel-cloud 293** (spec 177 FR-1: Price's rung is *You said {band}. What would make {name} worth
#: more to you than that?*, its fallback *What would make {name} worth more to you?*); kept for a record from before
#: (`price_said_back` with it).
WORTH_MORE = "What would make it worth more to you?"
#: keel-cloud 154 FR-1 (`FollowUpComposer.NO_NAME`): `{solution_name}` where the founder typed no name for the idea.
NO_NAME = "it"


def named(name: str | None) -> str:
    """keel-cloud 154 (`FollowUpComposer.named`): the idea's name as typed, or *it* where there is none."""
    return name.strip() if name and name.strip() else NO_NAME


def would_not_pay_text(name: str | None) -> str:
    """keel-cloud 154 FR-2 (`FollowUpComposer.wouldNotPayText`): *You said you wouldn't pay for {name}. What would change
    your mind?* -- never *this*; *it* where the idea has no name (it read *... for this. What would change that?*)."""
    return f"You said you wouldn't pay for {named(name)}. What would change your mind?"
_SHOWN_PRICE = re.compile(r"[$\u20ac\u00a3\u00a5\u20b9]\s?\d[\d,]*(?:\.\d+)?")


def price_said_back(question: str | None, band: str | None, name: str | None = None) -> str:
    """keel-cloud 130 FR-7 (`FollowUpComposer.priceSaidBack`): Price's follow-up composed whole, text and spoken alike --
    *You put it below €3,000.* where the served stem showed a price (its first figure), *You put it at {band}.* where a
    band was picked, *You put it low.* otherwise -- never *less than we asked* where no price was shown. keel-cloud 154
    FR-2: the idea named where it has a name (*You put Lullaby at $2 to $5.*), *it* where none."""
    idea = named(name)
    shown = _SHOWN_PRICE.search(question or "")
    if shown:
        return f"You put {idea} below {shown.group()}. {WORTH_MORE}"
    # spec 132 FR-15 (keel-cloud 208 FR-1): the band picked said as a person says a range -- *You said about $500 to $800
    # a site a month for Fresco.* -- the edges at their round figures, never *to under*, the question's unit and period
    said = None if band is None or band == WOULD_NOT_PAY_BAND else band_written(band, unit_of(question))
    if said is not None:
        return f"You said {said} for {idea}. {WORTH_MORE}"
    if band and band.strip() and band != WOULD_NOT_PAY_BAND:
        return f"You put {idea} at {band}. {WORTH_MORE}"
    return f"You put {idea} low. {WORTH_MORE}"


def follow_up_script(spoken_words: str) -> str:
    """`PassageComposer.followUp`: a rung's FOLLOW_UP clip says *One more thing.* (keel-cloud 144) and its one spoken
    wording."""
    return f"{ONE_MORE_THING} {spoken_words.strip()}"


def rung(dimension: str) -> tuple | None:
    return next((r for r in LADDER if r[0] == dimension), None)


@dataclass(frozen=True)
class Founder:
    """What the walk reads off the founder's side (keel-cloud `Ladder.Founder`): Importance's own item's code (`own`,
    the saved list's item 0; None when Importance was left out), the price's low (None: no price), and Buyer and
    payer's supporting codes as `Compare.supportingCodes` reads the tested item (None: not calibrated)."""
    importance_item: str | None = "own"
    price_low: float | None = None
    buyer_supports: tuple[str, ...] | None = None
    #: Spec 064 FR-7 (keel-cloud 115 `Ladder.Founder.chainPrice`): a chain price is held to its own rung edge -- a pick
    #: at the founder's low or above (`CommercialChain.atOrAbove`), not spec 073's ladder floor; a two-step pick has no
    #: rung (115 judgement call 8).
    chain_price: bool = False
    #: Spec 067 FR-4 (keel-cloud 117 FR-3, `Ladder.Founder.of`): Current solution's line on the founder's saved list as
    #: served -- the outcomes above it (`outcome_1` .. `outcome_{line}`) are against; None keeps the registry's
    #: `outcome_1, outcome_2` (D4's line, 2 on every golden entry).
    current_line: int | None = None
    #: keel-cloud 128 FR-21 (`Ladder.Founder.upfrontLow`): an up-front-then price's up-front low, so a two-step pick
    #: below the founder's price on either step is against; None off that shape.
    upfront_low: float | None = None
    #: Spec 118 FR-2 (keel-cloud 182 FR-3 / FR-5, `PurchaseFriction.longer`): the founder's time beside Purchase
    #: friction's step, in days -- a band from it on is against; None (a list with no time) reads *a long time*
    #: (`yes_long`) against.
    friction_days: int | None = None
    #: Spec 118 (keel-cloud 183 T004, `FollowUpComposer.saysItsSteps`): whether the tested Compatibility condition's
    #: *Yes, with some steps* says its steps (a permission or a fact) -- the ability's *Yes, most of the time* names none
    #: and is owed no second stem.
    compatibility_steps: bool = True


def _founder_floor(low: float) -> float:
    for point in reversed(PRICE_POINTS[:-1]):
        if low >= point:
            return point
    return PRICE_POINTS[0]


def price_floor(code: str | None) -> float | None:
    """`PriceLadder.floorOf`: 0 for "under", the low for a band or "over", None otherwise (`would_not_pay`)."""
    code = (code or "")
    code = code[len("upfront."):] if code.startswith("upfront.") else code
    parts = code.split("_")
    if parts[0] == "under":
        return 0.0
    if parts[0] in ("band", "over") and len(parts) > 1:
        try:
            return float(parts[1])
        except ValueError:
            return None
    return None


def _value(pick) -> dict:
    """A pick's `{dimension, codes, chip}`, from a `harness.vectors_script.Pick` or a plain dict."""
    if isinstance(pick, dict):
        return {"dimension": pick.get("dimension"), "codes": list(pick.get("codes") or []), "chip": pick.get("chip")}
    return {"dimension": pick.dimension, "codes": list(pick.codes or []), "chip": pick.chip}


def against(dimension: str, pick, founder: Founder) -> bool:
    """`Ladder.against`: whether one stored answer is against the founder on `dimension`'s rung. An escape is apart
    but for the one the rung names (Importance's *None of these*); a lock-rule rung reads the founder's lock; a rung held
    to a founder's answer the lock does not have (Importance left out, no price) is never found."""
    entry = rung(dimension)
    if entry is None:
        return False
    _, codes_against, _, _ = entry
    v = _value(pick)
    if dimension == "problem.importance" and founder.importance_item is None:
        return False
    if dimension == "commercial.price" and founder.price_low is None:
        return False
    if v["chip"]:
        return codes_against != LOCK_RULE and str(v["chip"]).lower() in codes_against
    codes = v["codes"]
    if dimension == "commercial.price" and founder.chain_price and len(codes) == 2:
        # keel-cloud 128 FR-21: up front then a plan -- below the founder's price on either step is against, as on one
        # ladder (AirCaps: Diego and Amaka, under the price, were owed no follow-up)
        def below(code: str, low) -> bool:
            floor = price_floor(code)
            return low is not None and not (floor is not None and floor >= float(low))
        return any(below(c, founder.upfront_low) if c.startswith("upfront.") else below(c, founder.price_low)
                   for c in codes)
    if dimension == "problem.current_solution_satisfaction" and founder.current_line is not None:
        # keel-cloud 117 FR-3 / spec 067 FR-4: an outcome above the founder's own line is against; below it, or no
        # outcome, is not -- read off the served bar, never the registry's two codes
        code = codes[0] if len(codes) == 1 else ""
        return code.startswith("outcome_") and code[len("outcome_"):].isdigit() \
            and int(code[len("outcome_"):]) <= int(founder.current_line)
    if codes_against == LOCK_RULE:
        if len(codes) != 1:
            return False
        if dimension == "commercial.price":
            floor = price_floor(codes[0])
            if founder.chain_price:
                return not (floor is not None and floor >= float(founder.price_low))
            return not (floor is not None and floor >= _founder_floor(float(founder.price_low)))
        if dimension == "commercial.purchase_friction":
            # spec 118 FR-2 (keel-cloud 182 FR-3): a band from the founder's time on, or with no time *a long time*
            if founder.friction_days is None:
                return codes[0] == "yes_long"
            low = friction_low(codes[0])
            return low is not None and low >= founder.friction_days
        supports = founder.buyer_supports
        return supports is not None and codes[0] in BUYER_ANSWERS and codes[0] not in supports
    if dimension == "problem.importance":
        return bool(codes) and founder.importance_item not in codes
    return bool(codes) and codes[0] in codes_against


def walks(link: str, b2b: bool) -> tuple[str, ...]:
    """`Ladder.walks(link, b2b)`: the decision-maker's link walks the three commercial rungs, a B2B study's primary
    link the five of parts 1 and 2, a B2C study's primary link all eight."""
    if link == "COMMERCIAL_B2B":
        return tuple(r for r in RUNGS if r.startswith("commercial."))
    if b2b:
        return tuple(r for r in RUNGS if not r.startswith("commercial."))
    return RUNGS


def ordered(rungs, first=()) -> tuple[str, ...]:
    """`Ladder.ordered(first)` (keel-cloud 118 FR-4): the deciding lines `first` (each called stage's, in the stages'
    order) first, then every other rung in registry order."""
    out = [d for d in (first or ()) if d in rungs]
    out = list(dict.fromkeys(out))
    return tuple(out + [r for r in rungs if r not in out])


def friction_low(code: str | None) -> int | None:
    """keel-cloud 182 `PurchaseFriction.bounds`: a duration band's low edge in days (`days_A_to_B` A, `days_over_N` N);
    None for *Under ...*, *It wouldn't be needed* and any other code."""
    code = str(code or "")
    if not code.startswith("days_") or code.startswith("days_under_"):
        return None
    rest = code[len("days_"):]
    try:
        return int(rest[len("over_"):]) if rest.startswith("over_") else int(rest.split("_to_")[0])
    except ValueError:
        return None


def apart(dimension: str, pick, founder: "Founder | None" = None) -> bool:
    """`Ladder.apart`: the answer is one a rung's second stem is asked on (the conditional yes). Spec 118 (keel-cloud
    183 T004): Compatibility's *Yes, with some steps* only where the condition's label says its steps
    (`Founder.compatibility_steps`)."""
    also = ALSO.get(dimension)
    v = _value(pick)
    if dimension == "solution.compatibility" and founder is not None and not founder.compatibility_steps:
        return False
    return also is not None and not v["chip"] and len(v["codes"]) == 1 and v["codes"][0] in also[0]


def fewest_first(owed_list: list, failing=(), whys=None) -> list:
    """Spec 118 (keel-cloud 183 FR-1, `Ladder.fewestFirst`): of the questions a person is owed, in the walk's order, those
    on a failing line (NOT_HOLDING_UP or PEOPLE_DISAGREE) come first -- the line with the fewest whys so far first, a tie
    to the earlier line in registry order -- then every other in the walk's order; a person owed nothing on a failing
    line keeps the walk whole. `whys` is `{rung: whys stored so far}`; nothing here is per dimension."""
    failing = set(failing or ())
    whys = whys or {}
    on = [o for o in owed_list if o[0] in failing]
    if not on:
        return list(owed_list)
    on.sort(key=lambda o: (int(whys.get(o[0], 0)), RUNGS.index(o[0]) if o[0] in RUNGS else len(RUNGS)))
    return on + [o for o in owed_list if o[0] not in failing]


def closes(dimension: str, pick) -> bool:
    """keel-cloud 128 FR-20 (`FollowUpComposer.closes`): a pick that closes its line owes no follow-up -- Buyer and
    payer's *No, I decided on my own* was asked *Who had to agree ...?* (Codyco): nobody had to."""
    v = _value(pick)
    return dimension == "commercial.buyer_payer_alignment" and v["codes"][:1] == [BUYER_ALONE] and not v["chip"]


#: keel-cloud 270 FR-1 (registry 5): the gate's rung -- a No owes Prevalence's why first, on the spot.
PREVALENCE_RUNG = "problem.prevalence"
#: keel-cloud 269 FR-2: after the gate's No only Importance is answered (a Frequency answer, a story or any other item is
#: refused 422 SHAPE_MISMATCH), so only Importance's rung is read.
AFTER_A_NO = ("problem.importance",)


def owed(picks, founder: Founder, link: str = "PRIMARY", *, b2b: bool = False, served: set[str] | None = None,
         first=(), asked=(), failing=(), whys=None, recency: bool | None = None) -> list[tuple[str, bool]]:
    """`Ladder.owed` (keel-cloud 118): every question these answers are owed, `(dimension, apart)`, in the walk's order
    -- the deciding lines first, then registry order -- on the rungs the link walks (and, given, the interview serves).
    Spec 075 (keel-cloud 142 FR-1, `FollowUpComposer.ask(..., asked)`): a rung in `asked` is left out.

    Spec 164 mirror 8 (keel-web 258 FR-4, keel-cloud 270 FR-1, contract 87 `FollowUpRequest.recency`): the route is
    sent `recency` once the gate is answered -- `False` (the gate's No) owes Prevalence first (`problem.prevalence`,
    unless asked or not served), and of the picks only Importance's is read (the page sends Importance's answer alone
    after a No); `True` or `None` (no gate, or not yet answered) as before."""
    if recency is False:
        picks = [p for p in picks if _value(p)["dimension"] in AFTER_A_NO]
    by_dimension = {_value(p)["dimension"]: p for p in picks}
    out = []
    if recency is False and PREVALENCE_RUNG not in (asked or ()) and (served is None or PREVALENCE_RUNG in served):
        out.append((PREVALENCE_RUNG, False))
    for dimension in ordered(walks(link, b2b), first):
        if served is not None and dimension not in served:
            continue
        if dimension in (asked or ()):
            continue
        pick = by_dimension.get(dimension)
        if pick is None or closes(dimension, pick):
            continue
        if against(dimension, pick, founder):
            out.append((dimension, False))
        elif apart(dimension, pick, founder):
            out.append((dimension, True))
    if failing and out[:1] == [(PREVALENCE_RUNG, False)] and recency is False:
        return out[:1] + fewest_first(out[1:], failing, whys)       # the No's why is asked on the spot, first
    return fewest_first(out, failing, whys) if failing else out


def first_stem(picks, founder: Founder, link: str = "PRIMARY", *, b2b: bool = False,
               served: set[str] | None = None, first=(), asked=(), failing=(), whys=None,
               recency: bool | None = None) -> tuple[str, bool] | None:
    """`Ladder.stemOf`: the question the route returns -- the first owed not in `asked` (keel-cloud 142) -- or None;
    since keel-cloud 183 the failing line with the fewest whys first (`fewest_first`, `failing` / `whys` given); since
    keel-cloud 270 the gate's No (`recency` False) Prevalence's first (spec 164 mirror 8)."""
    stems = owed(picks, founder, link, b2b=b2b, served=served, first=first, asked=asked, failing=failing, whys=whys,
                 recency=recency)
    return stems[0] if stems else None


def first_rung(picks, founder: Founder, link: str = "PRIMARY", *, b2b: bool = False,
               served: set[str] | None = None, first=(), asked=(), failing=(), whys=None,
               recency: bool | None = None) -> str | None:
    """The rung of the question the route returns (`first_stem`), or None (nothing owed). Since keel-cloud 118 the
    deciding lines (`first`) are walked first, and an answer a second stem is asked on is owed too; since 142 a rung
    in `asked` is passed over."""
    stem = first_stem(picks, founder, link, b2b=b2b, served=served, first=first, asked=asked, failing=failing,
                      whys=whys, recency=recency)
    return stem[0] if stem else None


def asks(picks, founder: Founder, order, link: str = "PRIMARY", *, b2b: bool = False, served: set[str] | None = None,
         first=(), rungs=None, late=(), failing=(), whys=None) -> list[dict]:
    """Spec 075 (keel-cloud 142 FR-1, keel-web 124 FR-1 / FR-2): the follow-ups the page asks these answers, in the order
    asked -- `[{dimension, also, on}]`, `on` the item's dimension it hangs on (asked on the spot) or None (the end's);
    since keel-web 126 both under the one kicker *One more thing*. The page's own walk, every route answered inside the beat: after each answered item
    whose dimension is a rung the link walks (`rungs`, the served `followUps[]`; default `walks`), while fewer than two
    were asked, the route is asked with the answers so far (`order`, the items' dimensions as served, cut at that item)
    and `asked`; a rung on that very item is asked there and then. After the last item one call more (not raced): a rung
    on the last item is asked on the spot, then -- fewer than two asked -- once more for the end. A skip counts as
    asked (124 J-4), so nothing here reads what was said. `late`: the items (dimensions) whose call the walk holds past
    the beat -- the page goes on, the rung stays owed, and the end asks it (124 FR-1's latency rule)."""
    by_dimension = {_value(p)["dimension"]: p for p in picks}
    rungs = set(walks(link, b2b) if rungs is None else rungs)
    order = [d for d in order]
    out: list[dict] = []

    def route(upto: int):
        so_far = [by_dimension[d] for d in order[:upto + 1] if d in by_dimension]
        return first_stem(so_far, founder, link, b2b=b2b, served=served, first=first,
                          asked=tuple(a["dimension"] for a in out), failing=failing, whys=whys)

    for i, dimension in enumerate(order):
        last = i == len(order) - 1
        answered = dimension in by_dimension
        if len(out) >= MAX_FOLLOW_UPS:
            break
        if not last:
            if not answered or dimension not in rungs:
                continue
            stem = route(i)
            if stem and stem[0] == dimension and dimension not in (late or ()):
                out.append({"dimension": stem[0], "also": stem[1], "on": dimension})
            continue
        stem = route(i)
        if stem is None:
            break
        if answered and stem[0] == dimension:
            out.append({"dimension": stem[0], "also": stem[1], "on": dimension})
            if len(out) >= MAX_FOLLOW_UPS:
                break
            stem = route(i)
            if stem is None:
                break
        out.append({"dimension": stem[0], "also": stem[1], "on": None})
    return out


def deciding_lines(standings: dict | None) -> list[str]:
    """`FollowUpComposer.deciding` read off the served standings (no arithmetic of the eval's own): each stage whose
    verdict is called -- not holding up, or people disagree -- gives the first of its dimensions, in registry order,
    whose status is the verdict (the engine's rule: the worst status, the first on a tie), in the stages' order."""
    out = []
    for vector in (standings or {}).get("vectors") or []:
        verdict = vector.get("verdict")
        if verdict not in ("NOT_HOLDING_UP", "PEOPLE_DISAGREE"):
            continue
        hit = next((d.get("dimension") for d in vector.get("dimensions") or [] if d.get("status") == verdict), None)
        if hit:
            out.append(hit)
    return out


def lower(label: str | None) -> str | None:
    """`BeliefSentence.lower`: a label as it reads mid-sentence -- the first letter lower-cased, unless the second is a
    capital (an acronym)."""
    if label is None:
        return None
    label = label.strip()
    if not label or (len(label) > 1 and label[1].isupper()):
        return label
    return label[0].lower() + label[1:]


def joined(labels: list[str | None], word: str) -> str | None:
    """`FollowUpComposer.joined`: "a", "a and b", "a, b and c", each lower-cased."""
    kept = [lower(x) for x in labels if x and x.strip()]
    if not kept:
        return None
    return kept[0] if len(kept) == 1 else ", ".join(kept[:-1]) + f" {word} " + kept[-1]


def fill(dimension: str, values: dict[str, str | None], *, also: bool = False) -> str:
    """`FollowUpComposer.fill`: the stem's text (the rung's, or its second `also`) with each placeholder replaced, a
    missing value its plain default."""
    text = ALSO[dimension][1] if also else rung(dimension)[2]
    for placeholder in re.findall(r"\{[a-z_]+\}", text):
        value = values.get(placeholder)
        text = text.replace(placeholder, value if value and value.strip() else FILL_DEFAULTS[placeholder])
    return text


def spoken_of(dimension: str, *, also: bool = False) -> str:
    """The stem's spoken wording (the rung's, or its second stem's), as the registry writes it (placeholders kept)."""
    return ALSO[dimension][2] if also else rung(dimension)[3]


def spoken_filled(dimension: str, values: dict[str, str | None], *, also: bool = False) -> str:
    """keel-cloud 154 FR-1 (`FollowUpComposer.spoken`): the stem's spoken line with the project's words filled, a missing
    value its plain default. Since keel-cloud 293 (spec 177) `spoken` is the filled line itself (`compose`), and what
    the pre-made clip says is the fallback (`fallback_filled`); the named spoken line of 200 is retired (`NAMED` empty)."""
    named = named_of(dimension, values, also=also)
    if named:
        return fill_wording(named["spoken"], values)
    text = spoken_of(dimension, also=also)
    for placeholder in re.findall(r"\{[a-z_]+\}", text):
        value = values.get(placeholder)
        text = text.replace(placeholder, value if value and value.strip() else FILL_DEFAULTS[placeholder])
    return text


def role_sets(recording: dict) -> dict[str, list[dict]]:
    """A stored recording's clips (document 22 `ClipDocument`), by role, in the order the composer wrote them."""
    out: dict[str, list[dict]] = {}
    for clip in (recording or {}).get("clips") or []:
        out.setdefault(clip.get("role"), []).append(clip)
    return out


def spoken(clips: list[dict]) -> list[dict]:
    """One role's clips as spoken (DIDNT_CATCH and IS_THAT_RIGHT have no place in the order)."""
    return [c for c in clips if c.get("kind") not in UNSPOKEN]


def first_sentence(text: str) -> str:
    m = re.match(r"\s*(.+?[.!?])(\s|$)", text or "", re.S)
    return (m.group(1) if m else (text or "")).strip()


#: `Reveal.belief` opens on the founder's attribution; the solution passage says the benefit itself (FR-B: "and the
#: benefit is {belief}").
_BELIEF_LEAD = re.compile(r"^\s*the people building it believe(s)?\s+(that\s+)?", re.I)


def benefit(belief: str) -> str:
    """The belief line without its attribution: *it would get translators paid on time.*"""
    return _BELIEF_LEAD.sub("", belief or "").strip()


def normal(text: str) -> str:
    """Lower case, curly quotes straightened, every run of non-word characters one space."""
    text = (text or "").replace("’", "'").replace("‘", "'").lower()
    return " ".join(re.findall(r"[a-z0-9']+", text))


# ------------------------------------------------------------------------------- the themes fake (spec 052)
#
# keel-cloud 104 (FR-9, design §7 "Fake"): the THEMES job is answered for the eval founders by a deterministic
# grouping, test scope in the cloud (`support.FakeThemes`), exported whole as `themes-cases.json` (its rule, its
# stop-word list, C3 Compatibility's and S03 Importance's cases) so this copy is held to it word for word
# (`tests/test_report_marks.py`). The eval predicts the Insights view from the people's follow-up answers with it.

#: keel-cloud 334 (screen contract 27): no cap -- every pile is a topic, one answer enough (`FakeThemes.MAX` is gone; the
#: export carries `what` instead of `max`). `THEMES_WHAT` is each topic's sentence with its word filled in.
THEMES_WHAT = "Their answers name the %s."
#: `FakeThemes.STOP_WORDS`, the words a first noun is never (cloud-docs `9a033fe`; held to the export's list).
THEMES_STOP_WORDS = frozenset((
    "a", "about", "all", "also", "always", "am", "an", "and", "another", "any", "anything", "are", "as", "at", "be",
    "been", "being", "but", "by", "can", "can't", "cannot", "could", "did", "didn't", "do", "does", "don't", "done",
    "down", "each", "else", "every", "everything", "for", "from", "get", "got", "had", "has", "have", "he", "her",
    "here", "his", "how", "i", "i'm", "idea", "if", "in", "into", "is", "isn't", "it", "it's", "its", "just", "made",
    "make", "many", "me", "more", "most", "much", "my", "need", "needed", "needs", "never", "no", "nor", "not",
    "nothing", "of", "on", "one", "only", "or", "other", "our", "out", "over", "own", "really", "she", "should", "so",
    "some", "something", "still", "take", "takes", "than", "that", "that's", "the", "their", "them", "then", "there",
    "there's", "these", "they", "this", "those", "to", "too", "took", "under", "up", "us", "very", "was", "wasn't",
    "we", "were", "what", "when", "where", "which", "who", "whom", "why", "will", "with", "won't", "would", "yet",
    "you", "your"))

_SPLIT = re.compile(r"[^\w']+|[\d_]+", re.UNICODE)


def _theme_words(text: str) -> list[str]:
    """`FakeThemes.words`: lower-cased, split on anything not a letter or an apostrophe, edge apostrophes stripped."""
    out = []
    for raw in _SPLIT.split((text or "").lower()):
        word = raw.strip("'")
        if word:
            out.append(word)
    return out


def first_noun(text: str, name_words=frozenset()) -> str | None:
    """`FakeThemes.firstNoun`: the first word of three letters or more (apostrophes not counted) that is no stop word
    and no word of the dimension's name."""
    for word in _theme_words(text):
        if len(word.replace("'", "")) >= 3 and word not in THEMES_STOP_WORDS and word not in name_words:
            return word
    return None


#: keel-cloud 119 (`Insight.ON_THEIR_OWN`): the leftovers' group, last; keel-web says it *On their own*.
ON_THEIR_OWN = "ON_THEIR_OWN"


def themes(answers, name: str = "") -> dict:
    """`FakeThemes.themes(name, answers)` at screen contract 27 (keel-cloud 334): `answers` is `[{id, text}]` in the
    job's order; the result is `{placed: [], themes: [{label, what, answerIds}]}` -- piles by first noun, by size
    descending, ties by first appearance, EVERY pile a topic (no cap, one answer enough), labelled with its word, its
    `what` `THEMES_WHAT` with the word filled in; every answer with no such word, in the order handed, in one last
    `ON_THEIR_OWN` group with an empty `what` -- so every answer is in exactly one group. Nothing is placed on topics
    already made (the fake is handed none)."""
    name_words = frozenset(_theme_words(name))
    piles: dict[str, list[str]] = {}
    for answer in answers or []:
        noun = first_noun(answer.get("text"), name_words)
        if noun is not None:
            piles.setdefault(noun, []).append(answer.get("id"))
    ordered_piles = sorted(piles.items(), key=lambda pile: -len(pile[1]))  # stable: first pile first on a tie
    out = [{"label": label, "what": THEMES_WHAT % label, "answerIds": list(ids)} for label, ids in ordered_piles]
    grouped = {i for t in out for i in t["answerIds"]}
    leftovers = [a.get("id") for a in answers or [] if a.get("id") not in grouped]
    if leftovers:
        out.append({"label": ON_THEIR_OWN, "what": "", "answerIds": leftovers})
    return {"placed": [], "themes": out}


#: keel-cloud 145 FR-6 (`Insight.NOT_ABOUT_THIS`, themes.md): the fixed group for an answer that is junk, abuse or has
#: nothing to do with the question -- kept off the Insights box (not a theme, not ON_THEIR_OWN, not in `answered` or
#: `quotes`), counted in `notAboutThis`; still stored and served under the person.
NOT_ABOUT_THIS = "NOT_ABOUT_THIS"
#: Spec 076 FR-6: the answers the eval's THEMES script places in NOT_ABOUT_THIS -- the founder's walk of 2026-10-27
#: met one; `FakeThemes` (test scope in the cloud) has no such group, so this is the script's rule, not the export's.
NOT_ABOUT_THIS_TEXTS = ("Meow, you are a fool.",)


def themes_with_junk(answers, name: str = "") -> dict:
    """Spec 076 FR-6: the script's grouping -- every answer whose text is one of `NOT_ABOUT_THIS_TEXTS` in one last
    NOT_ABOUT_THIS group (keel-cloud's `ThemesReading` sorts it last, at most once), every other answer grouped by
    `themes` (the cloud's `FakeThemes`, untouched); every answer in exactly one group."""
    junk = [a for a in answers or [] if a.get("text") in NOT_ABOUT_THIS_TEXTS]
    rest = [a for a in answers or [] if a.get("text") not in NOT_ABOUT_THIS_TEXTS]
    out = themes(rest, name)["themes"] if rest else []
    if junk:
        out.append({"label": NOT_ABOUT_THIS, "what": "", "answerIds": [a.get("id") for a in junk]})
    return {"placed": [], "themes": out}


def not_about_this_line(n: int) -> str:
    """keel-web 127 FR-4 (`notAboutThisLine`): the Insights box's muted line -- *1 answer was not about this.* / *{n}
    answers were not about this.*"""
    return "1 answer was not about this." if n == 1 else f"{n} answers were not about this."


#: keel-cloud 104 capped a theme at three quotes; keel-cloud 119 serves every quote (uncapped), shortest first.
QUOTES_MAX = None


def served_quotes(ids, by_id: dict) -> list[dict]:
    """A theme's quotes as the standings serve them since keel-cloud 119: `[{invitationId, name, text}]`, every one, by
    length ascending (the job's order on a tie). `by_id` is `{invitationId: {name, text}}`."""
    rows = [{"invitationId": i, "name": (by_id.get(i) or {}).get("name"), "text": (by_id.get(i) or {}).get("text")}
            for i in ids if i in by_id]
    return sorted(rows, key=lambda q: len(q["text"] or ""))


# ---------------------------------------------------------------- the Insights view's words (spec 052 FR-4)
#
# Copied once, beside the ladder (051's): the rung headings and the no-question reasons are keel-cloud registry data
# (`follow_up.heading`, `no_follow_up`; registry decision 23, cloud-docs `9a033fe`), held to the export by a unit
# test; the view's own strings are keel-web 077's (`InsightsView.tsx`, as 077's spec words them), held to its source
# by a source check once 077 is on master.

#: Design §4.2 (registry `follow_up.heading`; keel-cloud 118: the stem asked on the three friction / commitment rungs):
#: the rung's heading over its quotes, one a dimension with a question. Spec 118 FR-4b (keel-cloud 180 T025, 182 FR-5,
#: 184 T032): every heading in the question's own tense, a question -- registry of record at keel-cloud-docs `f3f0d99e`.
#: Spec 177 (keel-cloud 293, registry 10): every rung's heading as the registry writes it (the solution's three moved
#: with 272, Commitment gone with 288); `RUNG_HEADINGS` below is the pre-293 walk's table.
RUNG_HEADINGS_293 = {
    "problem.prevalence": "What keeps it from happening to them",
    "problem.frequency": "What makes the difference",
    "problem.importance": "What made the others more pressing?",
    "solution.compatibility": "What would get in the way",
    "solution.relative_advantage": "What it would have to do better",
    "solution.adoption_friction": "What makes it a trouble",
    "commercial.price": "What would make it worth more?",
    "commercial.buyer_payer_alignment": "Who would have to agree?",
    "commercial.purchase_friction": "What would take the time?",
}
RUNG_HEADINGS = {
    # spec 161 FR-7 (keel-cloud 270 FR-1): the gate's No and Frequency are rungs; Current solution is gone (269 FR-5)
    "problem.prevalence": "What keeps it from happening to them",
    "problem.frequency": "What makes the difference",
    "problem.importance": "What made the others more pressing?",
    "solution.compatibility": "What got in the way?",
    "solution.relative_advantage": "What would have made a difference?",
    "solution.adoption_friction": "What makes that too much?",
    "commercial.price": "What would make it worth more?",
    "commercial.buyer_payer_alignment": "Who would have to agree?",
    "commercial.purchase_friction": "What would take the time?",
    "commercial.commitment": "What would you start with instead?",
}
#: keel-cloud 184 T032 (`InsightView.alsoHeading`): the box's second group, the quotes whose `heading` is a line's second
#: stem's (Adoption friction, Commitment, Compatibility -- 184 not foreseen 12).
ALSO_HEADINGS = {key: also[3] for key, also in ALSO.items()}
#: Design §2 *Rungs with no question* (`no_follow_up`), as the registry carries them since keel-cloud 118 / 115.
NO_FOLLOW_UP_WHY = {
    "commercial.existing_sacrifice": "a number has no why worth a question",
    "commercial.ability_to_pay": "it is read from the cost and the price (or the budget item), never asked of the "
                                 "founder",
}
#: keel-web 077's split note -- deleted by keel-web 155 FR-7 (T014: `SPLIT_NOTE` gone; the box draws the served
#: `statusWord` and `statusLine`), so no box owes it; kept for the record of a page before 155.
SPLIT_NOTE = "A split, not a no: it fits one group and not the other."
#: keel-web 095 (spec 064 FR-8b): *In their words* became *In their own words* (RAW only, with the served note);
#: *Keel is grouping what they said…* while GROUPING; *On their own* for the leftovers; the side marks.
IN_THEIR_WORDS = "In their own words"
GROUPING_LINE = "Keel is grouping what they said\u2026"
ON_THEIR_OWN_WORDS = "On their own"
SIDE_WORDS = {"FOR": "for", "AGAINST": "against", "APART": "apart"}
NOTHING_TO_READ_YET = "Nothing to read into yet"
NOTHING_FAILING = "Nothing is failing"
NOTHING_FAILING_LINE = "Every dimension holds on 10 or more people. There is nothing to add to the overview."
NO_WORDS_LINE = "No follow-up answer landed on the lines that did not hold:"


def nothing_to_read_line(n: int) -> str:
    return (f"{n} {'person has' if n == 1 else 'people have'} answered. A card needs 5 to say anything and 10 to be "
            "sure. The follow-up answers are kept and appear here once a card is called.")


def took_by(asked: int, against: int, rungs) -> str:
    """keel-web 077 `TOOK_BY`: *Only {asked} of the {against} were asked here: {k} had already been asked about {Rung}
    [and {k} about {Rung}], the first rung they failed.* (`tookBy[]`, in the served order; 077 call 12)."""
    rungs = list(rungs or [])
    if not rungs or asked >= against:
        return ""                                         # keel-web 102 FR-2: everyone asked here draws no line
    if asked <= 0:
        # keel-web 102 FR-2 (`TOOK_BY`): *None of the 3 were asked here: all 3 had already been asked about
        # Importance.* -- one earlier rung that took them all reads *all n*; several read their counts
        first = rungs[0]
        count = f"all {first.get('count')}" if len(rungs) == 1 and first.get("count") == against else f"{first.get('count')}"
        earlier = " and ".join([f"{count} had already been asked about {first.get('name')}"]
                               + [f"{r.get('count')} about {r.get('name')}" for r in rungs[1:]])
        return f"None of the {against} were asked here: {earlier}."
    earlier = " and ".join([f"{rungs[0].get('count')} had already been asked about {rungs[0].get('name')}"]
                           + [f"{r.get('count')} about {r.get('name')}" for r in rungs[1:]])
    return f"Only {asked} of the {against} were asked here: {earlier}, the first rung they failed."


def insights_capped(k: int, n: int) -> str:
    """keel-web 258 FR-9 (`insightsCapped`, translate.ts): the people counted against on a line who were past the
    two-question cap -- in `TOOK_BY`'s place (keel-cloud 270: `Insight.capped`, `tookBy` gone)."""
    return f"1 of the {n} was past the two-question cap" if k == 1 else f"{k} of the {n} were past the two-question cap"


def not_asked_line(entry: dict) -> str:
    """keel-web 095: one muted line per `notAsked` entry -- *<Name>: <why>.*"""
    return f"{entry.get('name')}: {str(entry.get('why') or '').rstrip('.')}."


def quote_words(quote: dict) -> str:
    """A quote as the view draws it: the words in curly quotes, then *— {Name}* (design D7, D17)."""
    return f"“{quote.get('text')}” — {quote.get('name')}"
