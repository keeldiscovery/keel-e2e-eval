"""keel-web's vector-corridor screens, as page objects (spec 039; spec 041: keel-web 063 and 064).

Machinery, not judgement: every class here acts and reads, and asserts nothing -- the scenario
(`evals/corpus_scenario.py`) judges what they read. The labels a page object **presses** are spelled
once, below, copied from keel-web `src/lib/translate.ts`; a copy change in keel-web shows up as a
named mismatch rather than as a fifteen-second wait on nothing (the rule DRIFT #71 taught).

Four groups, in the journey's order:

* `Corridor`   -- the founder's five steps under `/p/{id}/define/...` (keel-web 063: one dimension a
                  screen): the context, the two seeds and their cards, Prevalence / Frequency / the cost /
                  the price on one screen each, every list dimension's *Answer* -> *Check and save* ->
                  *Choose*, S2 (the idea's three lines, checked), the persona, and step 5 (the word, the
                  pilot, *Lock and write the questions*). Each screen reads its frame: the kicker, the
                  stage counter (*Problem · 3 of 4*) and its dots, and the side nav's lock.
* `PeopleLinks` -- the People page's two send popups: the specialist's three steps and, on a B2B
                  study, the decision-maker's commercial link.
* `Interview`  -- the stranger's `/i/{token}` pager (keel-web 064): intro, the decision-maker's idea
                  screen, the gate, every item as served (kicker, stem, options, one escape last), the
                  reveal, done.
* `GuideWelcome` -- keel-web 080's welcome sheet over a new project's first screen (spec 054): the face, the live
                  caption, the snippet, Skip (the one control), *Play the welcome again*, and the test build's seam;
                  `GuideWire` keeps what the page sent and received about it (the `guide-seen` POSTs, the overviews).
* `Answers`    -- the board (`/p/{id}`), the stage pages (`/p/{id}/s/{VECTOR}`) with one row's
                  per-person list, the overview's pilot tile, and keel-web 065's brief: page one
                  (`/p/{id}/brief`, and the download's `/p/{id}/print`) and page two
                  (`/p/{id}/brief/breakdown`).
"""

from __future__ import annotations

import json
import re
import time
from contextlib import contextmanager
from typing import Any, Callable

from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from harness import interviewer_screens as ivs
from harness.browser import (INTERVIEW_DONE_TITLE, _SCREEN_TEXT_JS, _BrowserStep, _safe_all_texts, _safe_text,
                             _screen_text)
from harness.steps import Recorder

# ------------------------------------------------------------------- keel-web's own words (pressed)

CONTEXT_SAVE = "Save and continue"
CONTEXT_YES = "Yes, that's it"
SEED_SEND = "Send"
CARD_YES_PROBLEM = "Yes, that's the problem"
CARD_LOOKS_RIGHT = "Looks right"
#: Until keel-web 070 F8: the mechanism card's *Someone else would use it* link and its *Who would use it instead?* box.
SOMEONE_ELSE_USES = ("Someone else would use it", "Who would use it instead?")
KICKER_INTERPRETATION = "Here's what Keel understood"
KICKER_MECHANISM = "Here's the mechanism Keel understood"
KICKER_CONTEXT = "Keel understands"
#: keel-web 113 FR-1 (its *Selectors for keel-e2e-eval*): the context step draws one state at a time, named on its root
#: -- the form, the wait (Save pressed: `WaitCompany`'s counter, phase bar and truth card in the form's place), the card
#: (*Keel understands*, *Edit* back to the form) and, re-opened once confirmed, the confirmed sentence.
CONTEXT_STEP = "[data-testid=context-step]"
CONTEXT_STATES = ("form", "wait", "card", "confirmed")
#: Spec 097 (keel-web 141 FR-1): where a gate is served the form is two screens, named on the root while it is a form
#: (`data-context-screen`) and counted *1 of 2* / *2 of 2* (`context-counter`): **1 of 2** at `define/context`, the four
#: fields and *Continue* (`context-continue`, nothing sent); **2 of 2** at `define/context/window`
#: (`context-window-page`), the recall window alone -- nothing pre-filled (no chip pressed, the count blank, the unit on
#: a disabled *Choose*) -- with *Back* (`context-back`) and *Save and continue* (`context-save`), today's PUT. Money
#: alone and a locked context stay one screen with `context-save`, no `context-continue`.
CONTEXT_SCREENS = ("fields", "window")
CONTEXT_CONTINUE_TESTID = "context-continue"
CONTEXT_WINDOW_PAGE = "[data-testid=context-window-page]"
CONTEXT_WINDOW_PATH = r"/define/context/window/?$"
#: keel-web `RECALL_WINDOW_UNIT_PLACEHOLDER`: the unit pick's words until one is chosen.
RECALL_UNIT_CHOOSE = "Choose"
#: Spec 129 (keel-web 162 FR-1, `recallWindowLabel(people, clause)`): the window's question in the founder's
#: circumstance -- *How far back should {actor_plural} look for {occasion clause}?* -- on 2 of 2's heading
#: (`#context-window-label`) and the field under the card. The clause is the card's occasion stem said of the people,
#: else its occasion noun with its article, else `RECALL_WINDOW_LAST_TIME` (on a first pass, before any read: 2 of 2 as
#: the walk meets it); the people are spec 150's `peoplePlural`, `RECALL_WINDOW_PEOPLE` where no WHO is typed. It read
#: `RECALL_WINDOW_QUESTION_141` until 162.
RECALL_WINDOW_QUESTION_141 = "How recent should an episode be to count?"
RECALL_WINDOW_LAST_TIME = "the last time it happened"
RECALL_WINDOW_PEOPLE = "people"
RECALL_WINDOW_QUESTION = re.compile(r"^How far back should (?P<people>\S.*?) look for (?P<clause>\S.*?)\?$")


def recall_window_label(people: str, clause: str) -> str:
    """keel-web 162 `recallWindowLabel`."""
    return f"How far back should {people} look for {clause}?"


def said_of_the_people(clause: str) -> str | None:
    """keel-web 162 `saidOfThePeople`: a clause's second person said of the people (*the last time you* -> *they*,
    *you're* -> *they're*, *your* -> *their*, *when you* -> *when they*); None where a *you* is left that grammar alone
    cannot place."""
    said = re.sub(r"(?i)^the last time you\b", "the last time they", clause)
    said = re.sub(r"(?i)\byou(['\u2019])(re|ve|d|ll)\b", r"they\1\2", said)
    said = re.sub(r"(?i)\byour\b", "their", said)
    said = re.sub(r"(?i)\b(when|while|after|before|since|until|and) you\b", r"\1 they", said)
    return None if re.search(r"(?i)\byou(rs|rself|rselves)?\b", said) else said


#: Spec 132 FR-9 (keel-web 166 FR-1, `circumstanceClauseOf`): the window question's third clause -- where the context
#: carries no occasion clause and the read's *Keel understands* sentence a *When* clause (keel-cloud `ReadBack`'s fixed
#: shape, *... When {circumstance}, they want to {job}. ...*), the moment itself: *the last time {circumstance}*, said of
#: the people. `RECALL_WINDOW_QUESTION`'s pattern already matches it. Order (`windowLabelOf`): 162's occasion clause,
#: then this, then `RECALL_WINDOW_LAST_TIME` -- which the walk's 2 of 2 still meets on a first pass (166 J-2: no read
#: before Save).
_WHEN_CLAUSE = re.compile(r"(?:^|[.!?]\s)When (\S.*?), they\b")


def circumstance_clause_of(understands: str | None) -> str | None:
    """keel-web 166 `circumstanceClauseOf`: *the last time {the clause after When}*, its trailing stop dropped and said
    of the people; None where the sentence has no such clause or a *you* is left unplaced."""
    sentence = " ".join(str(understands or "").split())
    found = _WHEN_CLAUSE.search(sentence)
    if not found:
        return None
    when = re.sub(r"[.,;:\s]+$", "", found.group(1).strip())
    said = said_of_the_people(re.sub(r"(?i)^when\s+", "", when))
    return f"the last time {said}" if said else None


#: Spec 148 FR-6 (keel-web 183 FR-1, `LOWERED_OPENERS`): the opening words whose first letter is only the sentence's,
#: lowered mid-sentence; any other first word keeps its case (a name, an acronym).
_LOWERED_OPENERS = re.compile(
    r"(?i)^(the|a|an|this|that|these|those|their|they|them|your|you|you're|every|each|any|some|someone|somebody|one|no"
    r"|nothing|after|before|during|while|once|until|since|as|at|on|in|around|by|if|whenever|late|early|first|most|all"
    r"|it|its|there|our|we|his|her|my)\b")


def typed_when_clause_of(typed: str | None) -> str | None:
    """keel-web 183 FR-1 (`typedWhenClauseOf`): before the read, the founder's typed WHEN said of the people -- *the last
    time {typed when}*: whitespace collapsed, the trailing stop dropped, a leading *when* / *whenever* not said twice,
    the first letter lowered only after a closed-class opener, every other word as typed (typos included); None where
    nothing was typed or a *you* is left grammar cannot place."""
    when = re.sub(r"\s+", " ", str(typed or "").strip())
    when = re.sub(r"[.,;:!?\s]+$", "", when)
    when = re.sub(r"(?i)^when(ever)?(\s+|$)", "", when)
    if not when:
        return None
    cased = when[:1].lower() + when[1:] if _LOWERED_OPENERS.match(when) else when
    return said_of_the_people(f"the last time {cased}")


def window_people_of(actor: str | None) -> str:
    """keel-web 183 FR-3 (`windowPeopleOf`): the people the window question names -- the typed WHO up to a clause set
    off by a comma or a semicolon, in the plural (`people_plural`); the WHO whole where it has none."""
    head = re.split(r"[,;]", str(actor or ""))[0]
    return people_plural(head) or people_plural(str(actor or "")) or RECALL_WINDOW_PEOPLE


def window_label_of(actor: str | None, occasion_clause: str | None = None, understands: str | None = None,
                    typed_when: str | None = None) -> str:
    """keel-web 183 (`windowLabelOf`): *How far back should {people} look for {clause}?* -- the read's occasion clause,
    then its *When* clause (`circumstance_clause_of`), then the typed WHEN (`typed_when_clause_of`), and
    `RECALL_WINDOW_LAST_TIME` only where none of them is there; the people `window_people_of`'s. On the walk's 2 of 2 (a
    first pass, before any read) it is the typed WHEN: the walk always types one, so *the last time it happened* never
    reads there."""
    return recall_window_label(window_people_of(actor), occasion_clause or circumstance_clause_of(understands)
                               or typed_when_clause_of(typed_when) or RECALL_WINDOW_LAST_TIME)


#: Spec 148 FR-6 (keel-web 183 FR-5, T007): the Existing sacrifice Check's note -- `p.listrow__warn[role=note]
#: #sacrifice-note`, inside `[role=group][aria-label="Existing sacrifice"][aria-describedby=sacrifice-note]`, drawn
#: while the cost is untouched and *I'm not sure* not pressed; its text `CalibrationQuestion.note` as served.
SACRIFICE_NOTE_TESTID = "sacrifice-note"


#: Spec 129 (keel-web 162 FR-2): the market step's question (`.guided-step__question`, the country select's name too;
#: was *Where will you sell this first?*), the region box's placeholder (`regionPlaceholder`: the country's examples
#: where it has them) and the hint under it (`market-region-hint`, the box's `aria-describedby`; not drawn on *Another
#: country*).
MARKET_QUESTION = "Where are the people who would buy this?"
MARKET_QUESTION_BEFORE_162 = "Where will you sell this first?"
MARKET_REGION_HINT = "A state, a metro or any place inside the country. Leave it empty for the whole country."
MARKET_REGION_HINT_TESTID = "market-region-hint"


def region_placeholder(examples: str | None = None) -> str:
    """keel-web 162 `regionPlaceholder`."""
    return (f"A state, a metro or any place \u2014 {examples} (optional)" if examples
            else "A state, a metro or any place (optional)")
#: keel-web `CONTEXT_READING`, `CONTEXT_CONTINUE_LABEL` and `CARD_EDIT` (the card's and the confirmed state's *Edit*).
CONTEXT_READING = "Keel is reading your four answers."
CONTEXT_CONTINUE = "Continue to the problem"
CONTEXT_EDIT = "Edit"
#: keel-web 117 FR-1 (`SCOPE_CHANGE`, the plan card's word): the end of the card's *I'll ask about* line, which opens the
#: occasion's one field in the line's place (spec 074).
OCCASION_CHANGE = "Change"
#: keel-web 093 FR-2 (`REFUSED_LEAD`): a refused step's lead on Keel's door -- the back-test markdown's anchor.
REFUSED_LEAD = "Keel couldn't finish this step"
CONTINUE = "Continue"
SAVE = "Save"
#: `STAGE_EXIT_LABEL`: a stage's last screen names where it goes next (design §4: P6, S10, C11).
STAGE_EXIT = {"PROBLEM": "Save and continue to the solution",
              "SOLUTION": "Continue to paying",
              "COMMERCIAL": "Save and continue to Before people see it"}
#: Spec 071 (keel-web 109 FR-3, `corridor.ts` / `calibrationWalk.ts`): the stages each scope calibrates, in order.
SCOPE_STAGES = {"PROBLEM": ("PROBLEM",), "SOLUTION": ("SOLUTION",), "SOLUTION_COMMERCIAL": ("SOLUTION", "COMMERCIAL"),
                "COMMERCIAL": ("COMMERCIAL",), "ALL": ("PROBLEM", "SOLUTION", "COMMERCIAL")}
#: keel-web 109 `corridorStepsOf`: every scope's steps, by title (money alone's step 3 is *Your idea*).
SCOPE_STEPS = {"PROBLEM": ("context", "problem", "ready"), "SOLUTION": ("context", "problem", "solution", "ready"),
               "SOLUTION_COMMERCIAL": ("context", "problem", "solution", "commercial", "ready"),
               "COMMERCIAL": ("context", "problem", "solution", "commercial", "ready"),
               "ALL": ("context", "problem", "solution", "commercial", "ready")}


def calibrates(vector: str, scope: str = "ALL", *, spoken: bool = False) -> bool:
    """keel-web 109 `calibrates`: whether the scope walks a vector's questions (the problem only in the problem study
    and the whole one). Spec 161 FR-2 (keel-web 257 FR-5, keel-cloud 269 FR-6): on a project whose problem came from the
    spoken story (`spoken`: the boxes confirmed) no PROBLEM belief page is walked -- the three beliefs were written at
    the boxes' yes; the typed path walks them as before. The count of screens (`SCOPE_STEPS`) is unchanged."""
    if spoken and vector in SPOKEN_WRITTEN:
        return False
    return vector in SCOPE_STAGES[scope]


#: Spec 162 FR-2 (keel-web 259 FR-8, keel-cloud 271 FR-8 / 272): the vectors whose beliefs a spoken walk writes at the
#: board's yes -- the problem's three since 269, the solution's three since 271 (`calibrates(spoken=True)` walks neither).
SPOKEN_WRITTEN = ("PROBLEM", "SOLUTION")
#: keel-cloud 271 FR-8: the three SOLUTION dimensions, written by code at the board's yes on the default bin.
SOLUTION_WRITTEN = ("solution.compatibility", "solution.relative_advantage", "solution.adoption_friction")
SOLUTION_BIN = "p_60_80"
#: keel-cloud 272 (`PrevalenceBins`): the default bin's label on the review page.
SOLUTION_BIN_LABEL = "6 or 7 in 10"


def solution_written(review: dict | None, calibration: dict | None = None) -> dict:
    """Spec 162 FR-2: the SOLUTION review table's three rows as written at the board's yes -- each row's codes, its label
    (the calibration question's option for the code), its belief, and the table's dimensions."""
    rows = {r.get("dimension"): r for r in (review or {}).get("rows") or []}
    options = {q.get("dimension"): {o.get("normalized"): o.get("label") for o in q.get("options") or []}
               for q in (calibration or {}).get("questions") or []}
    codes = {k: list(((rows.get(k) or {}).get("answer") or {}).get("codes") or []) for k in SOLUTION_WRITTEN}
    labels = {k: (options.get(k) or {}).get((codes[k] or [None])[0]) for k in SOLUTION_WRITTEN}
    return {"codes": codes, "labels": labels, "beliefs": {k: (rows.get(k) or {}).get("belief") for k in SOLUTION_WRITTEN},
            "complete": (review or {}).get("complete"), "rows": list(rows)}


def solution_calibration_answered(calibration: dict | None) -> bool:
    """Spec 162 FR-2: a SOLUTION calibration with nothing owed -- its three questions (`total` 3) every one answered."""
    c = calibration or {}
    return c.get("total") == 3 and int(c.get("answered") or 0) >= 3


#: Spec 161 FR-2 (keel-cloud 269 FR-6): the PROBLEM study's three dimensions, written by code at the boxes' yes.
PROBLEM_WRITTEN = ("problem.prevalence", "problem.frequency", "problem.importance")


def written_beliefs(review: dict | None) -> dict:
    """Spec 161 FR-2: the PROBLEM review table's rows as written at the yes -- Prevalence's and Frequency's codes, the
    Importance list's labels in order, how many rows the slice has (`counts.dimensions`) and the dimensions on the table."""
    rows = {r.get("dimension"): r for r in (review or {}).get("rows") or []}

    def codes(key: str) -> list:
        return list(((rows.get(key) or {}).get("answer") or {}).get("codes") or [])
    items = (((rows.get("problem.importance") or {}).get("answer") or {}).get("list") or {}).get("items") or []
    return {"prevalence": codes("problem.prevalence"), "frequency": codes("problem.frequency"),
            "importance": [str(i.get("label") or "") for i in items],
            "beliefs": {k: (rows.get(k) or {}).get("belief") for k in PROBLEM_WRITTEN},
            "dimensions": ((review or {}).get("counts") or {}).get("dimensions"), "rows": list(rows)}


def calibration_answered(calibration: dict | None) -> bool:
    """Spec 161 FR-2: a PROBLEM calibration with nothing owed -- three screens (`total` 3, keel-cloud 269) and every one
    answered (written at the boxes' yes), so no belief page is walked."""
    c = calibration or {}
    return c.get("total") == 3 and int(c.get("answered") or 0) >= 3


def stage_exit(vector: str, scope: str = "ALL") -> str:
    """keel-web 109 `stageExitLabel`: the primary on a stage's last screen -- the scope's last stage goes to *Before
    people see it*; under ALL exactly `STAGE_EXIT`."""
    return STAGE_EXIT["COMMERCIAL"] if vector == SCOPE_STAGES[scope][-1] else STAGE_EXIT[vector]


def step_of(key: str, scope: str = "ALL") -> tuple[int, int]:
    """keel-web 109 `scopedStep`: a step's place and the scope's count (*Step 2 of 3*)."""
    steps = SCOPE_STEPS[scope]
    return steps.index(key) + 1, len(steps)
UNSURE_CHIP = "I'm not sure"
PRICE_NONE_CHIP = "No price yet"
#: keel-web 063 to 174: the list Answer's chip, read on a stored screen (spec 139 FR-3 keeps it by spec number).
LEAVE_OUT_CHIP_063 = "Leave this out of the study"
#: Spec 139 FR-3 (keel-web 175 FR-2, `LEAVE_OUT_CHIP = UNSURE_CHIP`): the list Answer's chip reads *I'm not sure*, and
#: beside it (`leave-out-line`, the chip's accessible description) what pressing it does.
LEAVE_OUT_CHIP = UNSURE_CHIP
LEAVE_OUT_LINE = "Leaves this out of the study"
LEAVE_OUT_LINE_TESTID = "leave-out-line"
#: Spec 139 FR-3 (keel-web 175 FR-7): Importance's Answer draws the own row above the box -- Check's locked row tagged
#: *yours*, in `ul.listrows.calib__own`.
ANSWER_OWN_ROW_TESTID = "answer-own-row"
OWN_ROW_TAG = "yours"
LIST_DRAFTING = "Keel is writing this from your answer."

# ------------------------------------------------------------- spec 116: keel-web 149's Choose and 150's two boxes

#: Spec 116 FR-1 (keel-web 149 FR-1, `LIST_CHOOSE_PROMPT`): Buyer and payer's Choose title (was *Who has to agree?*).
BUYER_PAYER_CHOOSE_PROMPT = "Which one do you want to test?"
#: keel-web 149 FR-3 (`BUYER_PAYER_UNPICKED`, `BUYER_PAYER_NOBODY`): who the bar names before a pick and on Nobody else.
BUYER_PAYER_UNPICKED = "the one you pick"
BUYER_PAYER_NOBODY = "nobody else"
#: keel-web 149 FR-3 (`buyerPayerBar`, history since spec 137): *Holds if at least 2 in 3 {deciders} say {who} had to
#: agree the last time they bought {offer}.* -- the deciders where the page has a plural, the offer where one is stored.
BUYER_PAYER_BAR_149 = re.compile(r"^Holds if at least 2 in 3(?: (?P<deciders>.+?))? say (?P<who>.+?) had to agree "
                                 r"the last time(?: they bought (?P<offer>.+?))?\.$")
#: Spec 137 FR-3 (keel-web 173 FR-5, keel-cloud 213 FR-5c): the bar names the purchase, never the job or the price
#: question's offer pasted in -- *... had to agree the last time they paid for something for this.*
#: (`BUYER_PAYER_PURCHASE`), or the founder's own purchase noun (the Existing sacrifice answer's money base); where the
#: founder tests *Nobody else* it adds *Decided alone counts as support.* (`BUYER_PAYER_ALONE_COUNTS`).
BUYER_PAYER_PURCHASE = "something for this"
BUYER_PAYER_ALONE_COUNTS = "Decided alone counts as support."
BUYER_PAYER_BAR = re.compile(r"^Holds if at least 2 in 3(?: (?P<deciders>.+?))? say (?P<who>.+?) had to agree "
                             r"the last time they paid for (?P<purchase>.+?)\.(?P<alone> Decided alone counts as "
                             r"support\.)?$")
#: Spec 139 FR-3 (keel-web 175 FR-3, `buyerPayerBar(..., deciderLink)`): on the decision-maker's link (`b2b`) the bar
#: names both of the card's *for* answers in the present -- *Holds if at least 2 in 3 {deciders} say they could sign off
#: on it themselves, or that {who} would have to agree.*; *Nobody else* tested there, its one *for* answer alone (no
#: *Decided alone counts as support.*); before a pick *..., or that the one you pick would have to agree.*
BUYER_PAYER_BAR_B2B = re.compile(r"^Holds if at least 2 in 3(?: (?P<deciders>.+?))? say they could sign off on it "
                                 r"themselves(?:, or that (?P<who>.+?) would have to agree)?\.$")
#: Spec 139 FR-3 (keel-web 175 FR-1): Buyer and payer's Check draws the wire's fixed first row, *Nobody else*, locked and
#: first, before *{problem actor} · has the problem*, *{decider} · decides to buy* and the role boxes.
CHECK_NOBODY_ELSE_TESTID = "check-nobody-else"
#: Spec 139 FR-3 (keel-web 175 FR-6): a row Keel suggests on a Check that tags suggestions (every list but
#: Compatibility) is set apart (`li.listrow--suggested`) with its served why under it (`check-suggestion`).
LIST_ROW_SUGGESTED = "listrow--suggested"
CHECK_SUGGESTION_TESTID = "check-suggestion"
#: keel-web 149 FR-1 / FR-2: the recall line under the title and the belief under each radio.
CHOOSE_RECALL_TESTID = "choose-recall"
CHOOSE_BELIEF_TESTID = "choose-belief"
#: Spec 132 FR-10 (keel-web 168 FR-3, T004-T006): Buyer and payer's Choose holds two options at most -- *Nobody else*
#: (index 0) first, then one option (index 1) holding every role named, joined with *and*, tagged *· has to agree*
#: outside the radio's name; a list holding only *Nobody else* draws no radiogroup but a statement to confirm, and
#: Continue sends 0. The walker picks by index, never by a role's label.
CHOOSE_CONFIRM_TESTID = "choose-confirm"
#: Spec 132 FR-9 (keel-web 166 FR-2, `KeelTest`'s `waiting`): Purchase friction's Choose holds the belief and the bar
#: until the founder gives the time -- one muted line in their place (`PURCHASE_FRICTION_TIME_OWED`, the picked step
#: filled; `KEEL_TEST_PENDING` before a step is picked) and no `.keeltest__b`.
KEEL_TEST_WAITING_TESTID = "keeltest-waiting"
PURCHASE_FRICTION_TIME_OWED = "Say how long {value} takes on their side, or that you're not sure."
KEEL_TEST_PENDING = "Pick one and the test appears here."
CHOOSE_STATEMENT_TESTID = "choose-statement"
NOBODY_ELSE_LABEL = "Nobody else"
BUYER_PAYER_CONFIRM_ONLY = ("You named nobody else who has to agree, so there is nothing to pick. Continue to test this, "
                            "or go back and name who has to agree.")
BUYER_PAYER_NOBODY_INDEX, BUYER_PAYER_ROLES_INDEX = 0, 1


def roles_joined(roles: list[str]) -> str:
    """keel-web 168 `agreeingRoles` / `joined` (keel-cloud `BeliefSentence.agreeing`): the one option holding every role,
    each as the clause's subject, joined with *and* -- *The CFO and the project executive*; three or more with commas,
    the last with *and*. The label is capitalised (the radio's name: the words alone, the tag `aria-hidden`)."""
    from instructions import chain as chain_mod                       # noqa: PLC0415
    said = [chain_mod.the_role(r) for r in roles if r and r.strip()]
    if not said:
        return ""
    text = said[0] if len(said) == 1 else ", ".join(said[:-1]) + " and " + said[-1]
    return text[0].upper() + text[1:]
#: The two calibration writes the walk keeps: Choose's `PUT calibration/{vector}` (the list with its `pickedIndex`) and
#: an Answer's `POST calibration/{vector}/draft` (`{dimension, answer}`).
CALIBRATION_PUT = re.compile(r"/v2/projects/[^/?#]+/calibration/(?:PROBLEM|SOLUTION|COMMERCIAL)$")
CALIBRATION_DRAFT = re.compile(r"/v2/projects/[^/?#]+/calibration/(?:PROBLEM|SOLUTION|COMMERCIAL)/draft$")
#: Spec 116 FR-2 (keel-web 150 FR-2): Current solution's two boxes -- what they do (the one `.calib__answerbox`, test id
#: `answer-what`) and, under its own heading, how well it goes (`.calib__howbox`, `answer-how`, may be empty).
ANSWER_WHAT_TESTID = "answer-what"
ANSWER_HOW_TESTID = "answer-how"
ANSWER_HOW_Q_TESTID = "answer-how-q"
CURRENT_SOLUTION_HOW_QUESTION = "And how well does that usually go?"
#: Spec 132 FR-10 (keel-web 168 FR-1, proposal 22): the second prompt -- how the act goes, from good to bad, and where
#: good enough stops (150's *Where it falls short, in a sentence. Up to 25 words.*, `CURRENT_SOLUTION_HOW_HINT_150`).
CURRENT_SOLUTION_HOW_HINT = "How it usually goes, from a good time to a bad one, and where good enough stops."
CURRENT_SOLUTION_HOW_HINT_150 = "Where it falls short, in a sentence. Up to 25 words."
#: keel-web 150 FR-1 (`currentSolutionQuestion`): *How do {actor_plural} {job} today?*.
CURRENT_SOLUTION_ASKED = re.compile(r"^How do \S.* \S.* today\?$")
#: keel-web 150 FR-3 (`splitAnswer`): a full stop followed by a space ends the first box's sentence.
_FIRST_STOP = re.compile(r"\.\s+")

# ------------------------------------------------- spec 117: keel-web 153's belief screens, keel-cloud 179's prompt

#: Spec 117 FR-3 (keel-web 153 FR-4, `ANSWER_HINT` + `answerHint`): Importance's Answer hint, the page's word limit after
#: it (was *Name the other difficulties of the same moment. Up to 25 words.*).
#: Spec 132 FR-10 (keel-web 168 FR-1, `ANSWER_HINT_OF`): no hint says *Up to 25 words* -- the list's own count and row
#: cap (the served `saves`: Importance's four besides its own item, nine words each); 153's
#: (`IMPORTANCE_ANSWER_HINT_153`) read *... around this. Up to 25 words.*
#: Spec 137 FR-3 (keel-web 173 FR-5, keel-cloud 213 FR-9): the difficulties at that moment, never the job as a whole
#: (168's *... each up to 9 words.* is `IMPORTANCE_ANSWER_HINT_168`).
IMPORTANCE_ANSWER_HINT = ("Name up to four other difficulties they meet around this, each up to 9 words: the "
                          "difficulties at that moment, not the job as a whole.")
IMPORTANCE_ANSWER_HINT_168 = "Name up to four other difficulties they meet around this, each up to 9 words."
IMPORTANCE_ANSWER_HINT_153 = "Name up to four other difficulties they meet around this. Up to 25 words."
#: keel-web 153 FR-3 (`compatibilityHint`): *What must already be true at {segment} for this to work? Tools they use,
#: time they can wait, rules they work under. Two to four things.* then *Up to 25 words.* -- `{segment}` the context's
#: `segment.core` (else the typed segment) as a sentence takes it, and no *at ...* where the context gives none (was
#: *What they already have or do that it plugs into. Up to 25 words.*).
COMPATIBILITY_ANSWER_HINT_153 = re.compile(r"^What must already be true(?: at (?P<segment>.+?))? for this to work\? "
                                           r"Tools they use, time they can wait, rules they work under\. Two to four "
                                           r"things\. Up to 25 words\.$")
#: Spec 132 FR-10 (keel-web 168 FR-1, proposal 41): the people once, by their short name (never the whole segment, never
#: *true at* it), the list's own count and cap (Compatibility's two to four rows of up to 16 words) -- *What must
#: already be true in their day for this to work? Two to four lines of up to 16 words, each reading on from "Most
#: {people} ...", e.g. "have their phone with them at that moment".* -- *of them* where no people are read.
#: Spec 147 FR-1 (keel-web 181 FR-1, a defect: the old example was a row all but every one of them already has, the
#: card's own pitfall): the example is a condition true for some of them, not all -- *... e.g. "could talk over the
#: noise on site" (true for some of them, not all).* (`ANSWER_HINT_OF["solution.compatibility"]`, keel-web `b8682c4f`).
COMPATIBILITY_ANSWER_HINT = re.compile(r'^What must already be true in their day for this to work\? Two to four lines '
                                       r'of up to 16 words, each reading on from "Most (?P<people>.+?) \.\.\.", e\.g\. '
                                       r'"could talk over the noise on site" \(true for some of them, not all\)\.$')
COMPATIBILITY_ANSWER_HINT_WANT = ('What must already be true in their day for this to work? Two to four lines of up to 16 '
                                  'words, each reading on from "Most {people} ...", e.g. "could talk over the noise on '
                                  'site" (true for some of them, not all).')
#: keel-web 168 to 180's example (*e.g. "have their phone with them at that moment".*) -- a fault since 181.
COMPATIBILITY_ANSWER_HINT_168 = ('What must already be true in their day for this to work? Two to four lines of up to 16 '
                                 'words, each reading on from "Most {people} ...", e.g. "have their phone with them at '
                                 'that moment".')
#: Spec 117 FR-1 / FR-3: the Choose title the walk reads (`.listcheck__title`) on the three Choose screens that moved --
#: Buyer and payer (keel-web 149, spec 116), Purchase friction (keel-web 153 FR-2, was *Which one is most likely to slow
#: it down?*) and Compatibility (keel-cloud 179 FR-1's served `choose.prompt`, `SavedList.COMPATIBILITY_CHOOSE_PROMPT`,
#: which the page draws over its own; was the served *Which of these is most likely to be missing?*). Adoption
#: friction's (*Which one is most likely to stop them?*) did not move and is not held.
CHOOSE_PROMPT = {"commercial.buyer_payer_alignment": BUYER_PAYER_CHOOSE_PROMPT,
                 "commercial.purchase_friction": "Which one do you want to test?",
                 "solution.compatibility": "Which one do you want to test?"}
#: keel-web 157 FR-2 (`LIST_CHOOSE_INTRO`, `.corridor__intro`; keel-cloud 182's question): Purchase friction's Choose
#: intro (153's was *..., would this step be needed, and how long would it take. ...*; DRIFT #102). Spec 137 FR-3
#: (keel-web 173 FR-5, keel-cloud 213 FR-7): never *before it went through* (157's is `..._157`).
PURCHASE_FRICTION_CHOOSE_INTRO = ("The person who decides gets one question for this: if they bought it, how long would "
                                  "this one step take them. Pick the step.")
PURCHASE_FRICTION_CHOOSE_INTRO_157 = ("The person who decides gets one question for this: if they bought it, how long "
                                      "would this step take before it went through. Pick the one step.")
#: keel-web 157 FR-1 (`HOLDS` / `purchaseFrictionBar(true)`, `.keeltest__b`): Purchase friction's Choose bar from 157
#: to 164 -- keel-cloud 182's words (*... say it would take longer than you expect*), history since spec 129. The brief's
#: `keelBar` keeps them (`instructions/brief_facts.KEEL_BAR`; keel-cloud 202 D1(b): *`BriefFacts.keelBar` unchanged*).
PURCHASE_FRICTION_CHOOSE_BAR_157 = "Holds if no more than 1 in 3 say it would take longer than you expect."
PURCHASE_FRICTION_CHOOSE_BAR_UNDATED_157 = "Holds if no more than 1 in 3 say it would take a long time."
#: Spec 129 (keel-web 164 W8, keel-cloud 202 D1(b) `PurchaseFriction.cardBar`): the Choose bar in the stage card's
#: framing, the count within the founder's time -- before the time is typed (`LIST_HOLDS`' entry) ...
PURCHASE_FRICTION_CHOOSE_BAR_YOUR_TIME = "Holds if at least 2 in 3 say under your time or not needed."
#: ... with no time asked (a lock before keel-cloud 182) or the founder *not sure* (`PURCHASE_FRICTION_BAR_UNDATED`):
#: spec 132 FR-10 (keel-web 168 FR-4, cycle 9's proposal 14: never *quick*) -- keel-cloud 182's `BAR_UNDATED` in the
#: screen's tense, 157's words again (164 W8's *quick or not needed* is `PURCHASE_FRICTION_CHOOSE_BAR_UNDATED_164`) ...
PURCHASE_FRICTION_CHOOSE_BAR_UNDATED = PURCHASE_FRICTION_CHOOSE_BAR_UNDATED_157
PURCHASE_FRICTION_CHOOSE_BAR_UNDATED_164 = "Holds if at least 2 in 3 say quick or not needed."
#: ... and with the time as typed (`durationSaid`: *6 weeks*, *1 month*).
PURCHASE_FRICTION_CHOOSE_BAR_TIMED = "Holds if at least 2 in 3 say under {said} or not needed."
#: keel-web `DURATION_UNIT_WORDS`.
DURATION_UNIT_WORDS = {"DAYS": ("day", "days"), "WEEKS": ("week", "weeks"), "MONTHS": ("month", "months")}


def duration_said(duration: dict | None) -> str:
    """keel-web `durationSaid`: the founder's time as said -- *6 weeks*, *1 month* -- or "" where none is typed whole."""
    if not isinstance(duration, dict) or str(duration.get("unit") or "") not in DURATION_UNIT_WORDS:
        return ""
    try:
        count = int(str(duration.get("count") or "").strip())
    except ValueError:
        return ""
    return f"{count} {DURATION_UNIT_WORDS[str(duration['unit'])][0 if count == 1 else 1]}"


def purchase_friction_choose_bar(timed: bool, said: str | None = "") -> str:
    """Spec 129 (keel-web 164 W8, `purchaseFrictionBar(timed, said)`): the bar no time is asked for (`timed` False) or
    the founder is not sure of (`said` None) -- *no more than 1 in 3 say it would take a long time* since keel-web 168
    FR-4 (*quick or not needed* before); with the time said, *under {said}*; before it is typed (`said` ""), *under your
    time* -- which keel-web 166 FR-2 no longer draws on Choose (the held box: `KEEL_TEST_WAITING_TESTID`)."""
    if not timed or said is None:
        return PURCHASE_FRICTION_CHOOSE_BAR_UNDATED
    return PURCHASE_FRICTION_CHOOSE_BAR_TIMED.format(said=said) if said else PURCHASE_FRICTION_CHOOSE_BAR_YOUR_TIME


#: Spec 129 (keel-web 164 W5, `calibrationIntro(vector, n, chip)` / `unsureChipOf`): a single question's intro says the
#: escape only where the screen draws the chip, in the chip's words -- *I'm not sure*, Price's *No price yet* --
#: and none on a question served `unsureAllowed: false` (Prevalence, founder decision 11).
CALIBRATION_ESCAPE = 'Pick "{chip}" and Keel leaves that dimension out of the study.'
CALIBRATION_ESCAPE_ANY = re.compile(r'Pick "[^"]*" and Keel leaves that dimension out of the study\.')


def unsure_chip_of(question: dict | None) -> str | None:
    """keel-web 164 `unsureChipOf`: the chip a single question draws -- None where `unsureAllowed` is false, *No price
    yet* on Price's `price_range`, else *I'm not sure*."""
    if not (question or {}).get("unsureAllowed"):
        return None
    return PRICE_NONE_CHIP if (question or {}).get("control") == "price_range" else UNSURE_CHIP


#: keel-web 153 FR-1 (`commitmentHolds`, `KEEL_TEST_SET_BY_KEEL`): Commitment's Check bar -- on a B2B study (the page's
#: `hourlyRate`, keel-cloud's `isB2b()`) *Set by Keel. Holds if no more than 1 in 3 {deciders} say probably not or no.*,
#: `{deciders}` the persona's title (else role) plural (149's `deciderPlural`; not held to a word, as 116 holds Buyer
#: and payer's), *of them* where the persona gives none; on any other study today's bar, byte for byte.
COMMITMENT_BAR = "Set by Keel. Holds if no more than 1 in 3 say probably not or no."
COMMITMENT_DECIDER_BAR = re.compile(r"^Set by Keel\. Holds if no more than 1 in 3 (?P<deciders>\S.*?) say probably not "
                                    r"or no\.$")
#: keel-web 153 FR-3 (`KEEL_TEST_COMPATIBILITY_KEPT`, `p.keeltest__n[data-testid=keeltest-note]`): the box's last line on
#: Compatibility's Choose, before and after a pick; on no other screen.
KEEL_TEST_NOTE_TESTID = "keeltest-note"
#: Spec 154 FR-0 (keel-web 186 FR-2, keel-cloud 245 FR-3): under the picked radio on Compatibility's and Adoption
#: friction's Choose -- `choose-asked` *Asked as "<served question>"* (lead `.calib__asked-k`, question `.calib__asked-q`),
#: or `choose-asked-as-written` *Keel will ask this row as written.*, or, while the Save's asked job writes,
#: `choose-asked-writing` (`role=status`). The walk waits for the writing line to leave: polled every 2 s, capped 90 s.
CHOOSE_ASKED_TESTID = "choose-asked"
CHOOSE_ASKED_AS_WRITTEN_TESTID = "choose-asked-as-written"
CHOOSE_ASKED_WRITING_TESTID = "choose-asked-writing"
CHOOSE_ASKED_LEAD = "Asked as"
CHOOSE_ASKED_AS_WRITTEN = "Keel will ask this row as written."
CHOOSE_ASKED_WRITING = "Keel is writing the stranger's question"
CHOOSE_ASKED_POLL_S = 2.0
CHOOSE_ASKED_CAP_S = 90.0
#: The two lists whose Choose draws the line (keel-web `asksStrangersQuestion`).
ASKED_LINE_KEYS = ("solution.compatibility", "solution.adoption_friction")
#: keel-web 186 FR-1: the reword line (*Keel couldn't phrase this as a question; reword it*) is gone from the Check.
REWORD_WORDS = "reword it"
#: Spec 134 FR-2 (keel-web 168 FR-4, `ListQuestion.tsx`): the redraft's note about a row the founder typed and Keel left
#: off (L32, purchase friction's *Your own offer ... stays off this list*), drawn as an `li.listrow` in the list where the
#: row would have stood -- read as the screen's `note`, never as a row (`LIST_ROW` leaves it out).
LIST_FOUNDER_NOTE = "li.listrow--note, [data-testid=list-founder-note]"
#: The Check screen's rows: every `li.listrow` of the list but the founder note -- and (spec 143 FR-2, keel-web 179 FR-3)
#: the rows the review put aside (`li.listrow.listrow--aside` in their own `ul.listrows` under *Put aside*).
LIST_ROW = ".listcheck ul.listrows li.listrow:not(.listrow--note):not(.listrow--aside)"
#: Spec 137 FR-3 (keel-web 173 FR-5a, keel-cloud 213 FR-5a): a role row carries its tag on the row -- `li.listrow[data-tag]`
#: (*· has to agree*), the box's `aria-describedby` -- so the row is read with it: *The CFO · has to agree*.
ROW_TAG_ATTR = "data-tag"
#: Spec 137 FR-3 (keel-web 173 FR-1, keel-cloud 213 FR-8, contract 59): Commitment's Check block -- the four answers
#: strangers get, in served order, as fixed pills titled *What strangers can answer*, and the served note beside the step.
COMMITMENT_ANSWERS_TESTID = "commitment-answers"
COMMITMENT_ANSWER_TESTID = "commitment-answer"
COMMITMENT_NOTE_TESTID = "commitment-note"
COMMITMENT_ANSWERS_TITLE = "What strangers can answer"


#: Spec 137 FR-3 (keel-web 173 FR-2, keel-cloud 213 FR-1, contract 59): the up-front-then price's plan boxes -- the low
#: (`chain-plan`), the high (`chain-plan-high`, aria *Then, up to*, after *to*) -- and the *Optional plan* checkbox
#: (`chain-plan-optional`), sent as `price.low` / `high` / `optional` (`optional` only there, never on *then nothing*).
CHAIN_PLAN_TESTID = "chain-plan"
CHAIN_PLAN_HIGH_TESTID = "chain-plan-high"
CHAIN_PLAN_OPTIONAL_TESTID = "chain-plan-optional"
CHAIN_PLAN_OPTIONAL = "Optional plan"


def plan_boxes_drawn(page) -> dict:
    """Spec 137 FR-3: the up-front-then plan's boxes as the walk left them -- the low, the high (None where the page
    draws no second box: a web before 173) and whether the checkbox is drawn and ticked."""
    high = page.get_by_test_id(CHAIN_PLAN_HIGH_TESTID)
    optional = page.get_by_test_id(CHAIN_PLAN_OPTIONAL_TESTID)
    box = optional.first.locator("input[type=checkbox]") if optional.count() else None
    return {"low": _value(page.get_by_test_id(CHAIN_PLAN_TESTID).first),
            "high": _value(high.first) if high.count() else None,
            "optional_drawn": optional.count() > 0,
            "optional": bool(box is not None and box.count() and box.first.is_checked())}


def sent_price(dimension: str | None, writes: list[dict]) -> dict | None:
    """Spec 137 FR-3: the `price` of `dimension`'s answer in the last `PUT calibration/{vector}` the press sent, else
    None."""
    for write in reversed(writes):
        body = write.get("body")
        for answer in (body.get("answers") or []) if isinstance(body, dict) else []:
            if isinstance(answer, dict) and answer.get("dimension") == dimension and isinstance(answer.get("price"), dict):
                return answer["price"]
    return None


def price_sent_faults(price: dict, sent: dict | None) -> list[dict]:
    """Spec 137 FR-3 (keel-web 173 FR-2, contract 59): the PUT's price held to the entry's -- on up front then a plan,
    the plan's `low` and `high` as the entry states them (one number sent as both) and `optional` true exactly where the
    entry's plan is optional (absent or false elsewhere; never sent on another shape). `[]` where it holds."""
    if not isinstance(price, dict) or price.get("shape") != "UPFRONT_THEN" or price.get("thenNothing"):
        if isinstance(sent, dict) and sent.get("optional"):
            return [{"what": "optional sent off the up-front-then plan", "sent": sent.get("optional")}]
        return []
    if not isinstance(sent, dict):
        return [{"what": "no price was PUT", "sent": sent}]
    faults = []
    high = price.get("high") if price.get("high") is not None else price.get("low")
    for field, want in (("low", price.get("low")), ("high", high)):
        try:
            same = float(sent.get(field)) == float(want)
        except (TypeError, ValueError):
            same = False
        if not same:
            faults.append({"what": f"the plan's {field}", "sent": sent.get(field), "want": want})
    if bool(sent.get("optional")) != bool(price.get("optional")):
        faults.append({"what": "the optional plan", "sent": sent.get("optional"), "want": bool(price.get("optional"))})
    return faults


def row_said(text: str | None, tag: str | None) -> str:
    """Spec 137 FR-3 (keel-web 173 FR-5a): a row read with its tag -- *The CFO* and *· has to agree* read *The CFO · has
    to agree*; the value alone where the row carries no tag."""
    value = " ".join(str(text or "").split())
    said = " ".join(str(tag or "").split())
    if not said:
        return value
    return f"{value} {said}" if said.startswith("\u00b7") else f"{value} \u00b7 {said}"
COMPATIBILITY_KEPT_NOTE = ("Your other conditions stay in the brief as what you believe must be true; only this one is "
                           "asked.")
#: keel-web 153 FR-5 (`FREQUENCY_RANGE_HINT`): under Frequency's two boxes -- a second `.calib__hint` where the screen
#: had none, so a first-`.calib__hint` reader there (`evals/backtest.py`'s screen of record) now reads it.
FREQUENCY_RANGE_HINT_TESTID = "frequency-range-hint"
FREQUENCY_RANGE_HINT = "Your estimate from what you have seen and heard. A range is fine."
#: keel-web 153 FR-4 (`countFreeSentence`): Importance's box before the list exists (the own item alone, or while Keel
#: writes it) -- 174's second sentence alone, *{Item} is one of the two they would most like made easier.* (was the
#: pending *Pick one and the test appears here.*). The walk reads the box once the list holds more, so a count-free box
#: there is what the hold names (`evals/corpus_scenario.importance_count`).
#: keel-web 178 FR-1 (spec 141 FR-8): the served note under a row (Check) or an option (Choose, by its describedby id).
ROW_NOTE_TESTID = "row-note"
#: Spec 143 FR-2 (keel-web 179 at master `ed646e8d`, `ListQuestion.tsx`; its tasks.md's owed list): a row the review
#: changed carries the tag `row-changed` (*changed*, in place of the word count -- no `.listrow__wc` on it), its why
#: `row-why` (also a `.listrow__warn`, read apart), and `row-was` (*Was:* + the founder's words in `.listrow__was-said`
#: + Put back, `row-put-back`, never pressed); the band over the list is `list-changed` (`role=status`, the line
#: `.calib__changed-line`, the why `.calib__changed-why`); the put-aside rows are `put-aside-row` inside `put-aside`,
#: their words in `s`, their why in `[role=note]`.
REVIEW_CHANGED_TAG = "changed"
REVIEW_WAS = "Was:"
ROW_CHANGED_TESTID = "row-changed"
ROW_WHY_TESTID = "row-why"
ROW_WAS_TESTID = "row-was"
REVIEW_BAND = "[data-testid=list-changed]"
PUT_ASIDE_ROW = "[data-testid=put-aside] [data-testid=put-aside-row]"
#: Spec 149 FR-3 (keel-web 184 at master `82a746d9`, `KeelChanged.tsx` / `ListQuestion.tsx`; its tasks.md's owed list,
#: keel-cloud 243): one pattern for every row Keel changed, on all four reviewed Checks. Keel's row is
#: `li.listrow.listrow--keel[data-keel=reworded|in-place|suggestion]` (`data-n` where numbered to its record entry), its
#: pill `row-keel` (*Keel*) and number `row-num` inside the row's box (`span.listrow__box`, the textarea in it); the line
#: under it `row-line[data-kind]` (`p.listrow__keel`), its lead `.listrow__keel-k` (*Reworded from "..."*, *In place of
#: "..."*, *Keel's suggestion.*), the served why `row-why` (a span in the line, no longer a `.listrow__warn`) and Put
#: back `row-put-back` (none on a suggestion; never pressed). The record under the rows is `keel-changed` (*What Keel
#: changed*), each entry `keel-changed-entry[data-kind=replaced|aside|reworded|scale][data-whose=yours|keels][data-n]`:
#: the struck words `s.keelrecord__struck`, the tag `keel-changed-tag` (*yours* / *Keel's draft*), the reason
#: `[role=note]`, `keel-changed-as` (*Replaced by ...* / *Reworded as ...*), and on `aside` alone `put-aside-back` (never
#: pressed). Gone: `row-changed`, `row-was`, `put-aside`, `put-aside-row`, `.listrow__was`, `li.listrow--aside` -- read
#: still where a web before 184 draws them (179's path, kept by name).
KEEL_ROW = "listrow--keel"
KEEL_KIND_ATTR = "data-keel"
KEEL_KINDS = ("reworded", "in-place", "suggestion")
KEEL_N_ATTR = "data-n"
ROW_KEEL_TESTID = "row-keel"
ROW_NUM_TESTID = "row-num"
ROW_LINE_TESTID = "row-line"
ROW_LINE_LEAD = ".listrow__keel-k"
ROW_PUT_BACK_TESTID = "row-put-back"
KEEL_CHANGED_TESTID = "keel-changed"
KEEL_CHANGED_ENTRY_TESTID = "keel-changed-entry"
KEEL_CHANGED_TAG_TESTID = "keel-changed-tag"
KEEL_CHANGED_AS_TESTID = "keel-changed-as"
PUT_ASIDE_BACK_TESTID = "put-aside-back"
#: keel-web 184 (`translate.ts`): the pattern's fixed words.
LIST_KEEL_PILL = "Keel"
LIST_REWORDED_FROM = "Reworded from"
LIST_IN_PLACE_OF = "In place of"
LIST_KEEL_SUGGESTION = "Keel's suggestion"
LIST_KEEL_CHANGED = "What Keel changed"
LIST_KEELS_DRAFT = "Keel's draft"
LIST_REPLACED_BY = "Replaced by"
LIST_REWORDED_AS = "Reworded as"
#: keel-web 184 `keelLineLead`: *Reworded from "{words}".* / *In place of "{words}".* -- the words behind Keel's row.
KEEL_LINE_LEAD = re.compile(r'^\s*(?P<kind>Reworded from|In place of)\s*["\u201c](?P<words>.*)["\u201d]\.?\s*$', re.DOTALL)


def keel_line_words(lead: str | None) -> str | None:
    """Spec 149 FR-3 (keel-web 184 `keelLineLead`): the words behind Keel's row off its line's lead -- *Reworded from
    "{typed}".* or *In place of "{inPlaceOf}".* -- or None (a suggestion's *Keel's suggestion.*, or no line)."""
    found = KEEL_LINE_LEAD.match(" ".join(str(lead or "").split()))
    return (found.group("words").strip() or None) if found else None


def record_now(said: str | None) -> str | None:
    """Spec 149 FR-3 (keel-web 184 `KeelRecord`): what stands now off an entry's *Replaced by ...* / *Reworded as ...*
    line, its lead taken off; None where none is drawn."""
    text = " ".join(str(said or "").split())
    for lead in (LIST_REPLACED_BY, LIST_REWORDED_AS):
        if text.startswith(lead):
            return text[len(lead):].strip() or None
    return text or None


def record_put_aside(record) -> list[dict]:
    """Spec 149 FR-3 (keel-web 184 FR-1): the rows the review put aside, off the record's *replaced* and *aside* entries
    -- `{typed, why}` as 179's put-aside rows read, with `replaced_by` (Keel's row in its place) and `keels` (*Keel's
    draft*) where drawn; in the record's order."""
    out = []
    for entry in record or []:
        if not isinstance(entry, dict) or entry.get("kind") not in ("replaced", "aside"):
            continue
        row = {"typed": (entry.get("struck") or [None])[0], "why": entry.get("why")}
        if entry.get("kind") == "replaced" and entry.get("now"):
            row["replaced_by"] = entry["now"]
        if entry.get("whose") == "keels":
            row["keels"] = True
        out.append(row)
    return out
#: Spec 144 FR-4 (keel-cloud 233 FR-6): the HTTP contract the walk's hold reads -- `x-keel-contract` 63: the Check Save's
#: answer (`PUT calibration/{vector}`, `AnsweredRows`) names the read-back it started (`review: {interactionId}`), and
#: Compatibility's Check saves the list with no `pickedIndex` (the pick pending until Choose). Spec 149 FR-1 (keel-cloud
#: 243 FR-4): 64 -- `SavedList.items[i].inPlaceOf` / `.typedKeels`, `putAside[k].replacedBy` / `.keels`; the Save's
#: `review` unchanged.
REVIEW_CONTRACT = 71  # keel-cloud 251 (spec 154): 66 at 245, 67 at 247, 68 at 250, 69 at 248, 70 at 249, 71 at 251
#: Spec 144 FR-1 (keel-cloud 233 FR-1, keel-web 180 FR-1 / FR-2 / FR-4): the lists whose Check Save may hold for the
#: review -- Importance, Current solution and Compatibility. Spec 147 FR-2 (keel-cloud 237 FR-1, keel-web 181 FR-2): and
#: Relative advantage, the fourth -- its Save names its `review` and the Check holds like the three (`list-reviewing`,
#: then the band and *Continue*); its put-aside benefits are `put-aside-row`, no row carries `row-changed` (a benefit is
#: never reworded); the *Keel will test* box reads the served belief while the rows are the saved ones.
REVIEWED_LISTS = ("problem.importance", "solution.compatibility", "solution.relative_advantage")
#: Spec 161 FR-2 (keel-cloud 269 FR-5): Current solution left the PROBLEM study -- no screen, no list, no review.
REVIEWED_LISTS_RETIRED = ("problem.current_solution_satisfaction",)
#: keel-web 180 FR-4: `LIST_REVIEWING` -- the held Check's words (the primary disabled, the `calib__drafting` register,
#: `role="status"`); `LIST_CONTINUE` / `LIST_CONTINUE_CHOOSE` -- the primary once the review changed a row and the Check
#: stays with the band. Pinned to the texts (180's test ids are read off its branch when it lands; see tasks.md).
LIST_REVIEWING = "Keel is reading your answers"
LIST_CONTINUE = "Continue"
LIST_CONTINUE_CHOOSE = "Continue to choose"
#: keel-web 180 as built (merged on keel-web master `fbfe96a2`, `ListQuestion.tsx`): the hold's status line
#: (`p.calib__drafting.calib__reviewing[role=status]`, exactly `LIST_REVIEWING`) and the Check's primary (reading the same
#: words while it holds, disabled, `aria-busy="true"`; then *Continue* / *Continue to choose*, enabled, sending no PUT).
#: The walk reads the status by its id and the words beside it (a page that draws either is holding).
LIST_REVIEWING_TESTID = "list-reviewing"
LIST_PRIMARY_TESTID = "list-primary"
#: Spec 144 FR-1: the review's cap -- 90 s (keel-cloud 233's *Open 1*: no server-side ceiling on a read-back nobody
#: claims). keel-web 180 holds at most `REVIEW_HOLD_MS` (90 s) after the Save's answer and then moves on as if no review
#: ran, so a hold that ends by moving on within `REVIEW_HOLD_GRACE_S` of the cap is the page's cap: a `DEFECT (keel-cloud
#: 233)` finding and the walk stops by name. The walk's own ceiling on a hold still drawn is `REVIEW_HOLD_CEILING_S`
#: (above the page's, so the page's cap ends it first; past it, the same defect and stop).
REVIEW_HOLD_CAP_S = 90
REVIEW_HOLD_GRACE_S = 5
REVIEW_HOLD_CEILING_S = 120
#: Spec 144 FR-1: the second founder shot of a Check the review changed, taken after the band -- `check-{dim}` + this.
REVIEWED_SUFFIX = "-reviewed"


def keel_row(li, kind: str) -> dict:
    """Spec 149 FR-3 (keel-web 184 FR-1, FR-3): one of Keel's rows as drawn -- `keel` its kind (*reworded*,
    *in-place*, *suggestion*), `n` the number it shares with its record entry, `line` the lead as drawn, the words
    behind it (`was` on a reworded row, as 179's *Was:*; `in_place_of` on a row in place), `why` the served why, and
    `put_back` whether Put back is drawn (never pressed). A reworded row reads `changed`, a row in place and a
    suggestion `suggested` (Keel's), as the walk read them before 184."""
    n = li.get_attribute(KEEL_N_ATTR)
    lead = " ".join(_first_text(li, f"[data-testid={ROW_LINE_TESTID}] {ROW_LINE_LEAD}").split())
    out: dict = {"keel": kind, "line": lead or None,
                 "put_back": bool(li.locator(f"[data-testid={ROW_PUT_BACK_TESTID}]").count())}
    if n and n.isdigit():
        out["n"] = int(n)
    why = " ".join(_first_text(li, f"[data-testid={ROW_WHY_TESTID}]").split())
    if why:
        out["why"] = why
    words = keel_line_words(lead)
    if kind == "reworded":
        out["changed"] = True
        if words:
            out["was"] = words
    else:
        out["suggested"] = True
        if kind == "in-place" and words:
            out["in_place_of"] = words
    return out


def keel_record(page) -> list[dict]:
    """Spec 149 FR-3 (keel-web 184 FR-1, FR-3): *What Keel changed* as drawn -- each entry `{kind, whose, n, struck,
    tag, why, now, put_back}` (`struck` every original, one but on *scale*; `now` what stands, its *Replaced by* /
    *Reworded as* taken off); `[]` where none is drawn (a web before 184, or nothing changed)."""
    out = []
    for li in page.locator(f"[data-testid={KEEL_CHANGED_TESTID}] [data-testid={KEEL_CHANGED_ENTRY_TESTID}]").all():
        n = li.get_attribute(KEEL_N_ATTR)
        struck = [" ".join(t.split()) for t in li.locator("s.keelrecord__struck").all_inner_texts()]
        entry = {"kind": li.get_attribute("data-kind"), "whose": li.get_attribute("data-whose"),
                 "struck": [t for t in struck if t],
                 "tag": " ".join(_first_text(li, f"[data-testid={KEEL_CHANGED_TAG_TESTID}]").split()) or None,
                 "why": " ".join(_first_text(li, "[role=note]").split()) or None,
                 "now": record_now(_first_text(li, f"[data-testid={KEEL_CHANGED_AS_TESTID}]")),
                 "put_back": bool(li.locator(f"[data-testid={PUT_ASIDE_BACK_TESTID}]").count())}
        if n and n.isdigit():
            entry["n"] = int(n)
        out.append(entry)
    return out


def review_of_answer(body) -> str | None:
    """Spec 144 FR-4 (contract 63): the read-back a Check Save's answer names (`review.interactionId`), or None where the
    answer names none (the switch off, a put-back-only Save, a list already read back at these words, a stack before
    233)."""
    review = (body or {}).get("review") if isinstance(body, dict) else None
    found = (review or {}).get("interactionId") if isinstance(review, dict) else None
    return str(found) if found else None


def reviewed_slug(name: str) -> str:
    """Spec 144 FR-1: the camera's slug for the second shot of `name`'s Check -- `check-{name}-reviewed`."""
    return f"check-{name}{REVIEWED_SUFFIX}"


def unreviewed(slug_or_key: str | None) -> str | None:
    """Spec 144 FR-3: a screen slug or dimension with the second shot's suffix taken off (`check-x-reviewed` ->
    `check-x`, `x-reviewed` -> `x`); as given otherwise."""
    if isinstance(slug_or_key, str) and slug_or_key.endswith(REVIEWED_SUFFIX):
        return slug_or_key[: -len(REVIEWED_SUFFIX)]
    return slug_or_key


class GateStillDrawn(AssertionError):
    """Spec 155 FR-2: keel-web's corridor gate (*Keel is finishing the previous step…*) still drawn under a primary past
    the walk's step budget -- the walk stops here, naming the screen and the line (`gate_waits` keeps the row)."""


class ReviewHoldStop(AssertionError):
    """Spec 144 FR-1: a Check Save held on *Keel is reading your answers* past `REVIEW_HOLD_CAP_S` -- the walk stops here
    by name, a `DEFECT (keel-cloud 233)` finding (`hold` carries what the walk saw: the dimension, the read-back the
    Save's answer named, the seconds)."""

    def __init__(self, message: str, hold: dict):
        super().__init__(message)
        self.hold = hold


#: Spec 144 FR-1: what the walk reads of a Check while its Save holds -- the address, the hold's words anywhere on the
#: page as drawn (`innerText`: the status line or the primary's own words), the band (`list-changed`), the primary.
_HOLD_JS = """([reviewing, band, testid]) => {
  const text = document.body ? document.body.innerText : "";
  const status = !!document.querySelector(`[data-testid=${testid}]`);
  const btn = document.querySelector(".ccard__foot button.btn.primary");
  return {url: window.location.href, reviewing: status || text.includes(reviewing), band: !!document.querySelector(band),
          label: btn ? btn.innerText.trim() : null, disabled: btn ? !!btn.disabled : null};
}"""


def _was_line(text: str | None) -> str | None:
    """Spec 143 FR-2 (keel-web 179 FR-2): the founder's words off a changed row's *Was: <typed>* line (the *Put back*
    button's words after it left off); None where the row draws none."""
    for line in (text or "").splitlines():
        found = re.match(r"^\s*Was:\s*(.+?)\s*(?:Put back)?\s*$", line)
        if found:
            return found.group(1).strip() or None
    return None


#: keel-web 178 FR-2: the Current solution line the founder may place (`data-line` on it and on its words).
LINE_CONTROL_TESTID = "line-control"
IMPORTANCE_COUNT_FREE = re.compile(r"^(?P<item>(?:(?!\.\s).)+?) is one of the two they would most like made "
                                   r"easier\.$")


def commitment_bar(text: str | None) -> dict | None:
    """Spec 117 FR-3: Commitment's Check bar read into its case -- `decider` (153's, naming the deciders or *of them*),
    `same` (today's bar) -- or None where it is neither."""
    said = " ".join((text or "").split())
    if said == COMMITMENT_BAR:
        return {"case": "same", "deciders": None}
    found = COMMITMENT_DECIDER_BAR.match(said)
    return {"case": "decider", "deciders": found["deciders"]} if found else None


def importance_count_free(belief: str | None) -> str | None:
    """Spec 117 FR-3 (keel-web 153 FR-4): the own item where Importance's box reads the count-free sentence, else None."""
    found = IMPORTANCE_COUNT_FREE.match(" ".join((belief or "").split()))
    return found["item"] if found else None


def buyer_payer_bar(text: str | None) -> dict | None:
    """Spec 116 FR-1: Buyer and payer's bar read into its case -- `unpicked` (*the one you pick*), `nobody` (*nobody
    else*) or `role` (a role in a sentence) -- with the deciders named, or None where the line is not the page's (the old
    *... say they had to agree last time.* / *... say they decided on their own.* read None). Spec 137 FR-3 (keel-web
    173 FR-5): the purchase it names (`purchase`: *something for this*, or the founder's purchase noun) and whether it
    says *Decided alone counts as support.* (`alone`); 149's *... the last time they bought {offer}.* reads None."""
    said = " ".join((text or "").split())
    found = BUYER_PAYER_BAR.match(said)
    if not found:
        # spec 139 FR-3 (keel-web 175 FR-3): the decision-maker's link's present-tense form (`b2b`); *Nobody else* names
        # no one after *or that*
        b2b = BUYER_PAYER_BAR_B2B.match(said)
        if not b2b:
            return None
        who = b2b["who"]
        case = "nobody" if who is None else "unpicked" if who == BUYER_PAYER_UNPICKED else "role"
        return {"case": case, "who": who or BUYER_PAYER_NOBODY, "deciders": b2b["deciders"], "purchase": None,
                "alone": False, "b2b": True}
    who = found["who"]
    case = "unpicked" if who == BUYER_PAYER_UNPICKED else "nobody" if who == BUYER_PAYER_NOBODY else "role"
    return {"case": case, "who": who, "deciders": found["deciders"], "purchase": found["purchase"],
            "alone": found["alone"] is not None, "b2b": False}


#: Spec 139 FR-3 (keel-web 175 FR-4, keel-cloud 185 `ItemFrames.FACT_THREE`): Compatibility's bar on a fact row has one
#: answer against, its last -- never 128's *say partly, or no.*; an ability's and a permission's bars are unchanged.
COMPATIBILITY_FACT_BAR = "Holds if no more than 1 in 3 say no."
COMPATIBILITY_FACT_BAR_128 = "Holds if no more than 1 in 3 say partly, or no."
COMPATIBILITY_ABILITY_BAR = "Holds if no more than 1 in 3 say only sometimes, or no."
COMPATIBILITY_PERMISSION_BAR = "Holds if no more than 1 in 3 say only with help or approval, or no."


def compatibility_bar_faults(bar: str | None) -> list[dict]:
    """Spec 139 FR-3 (keel-web 175 FR-4): Compatibility's Choose bar as drawn is one of the three kinds' -- a fact's *...
    say no.*, an ability's, a permission's -- and never 128's *say partly, or no.* (the kind itself is the page's own
    reading, keel-web 175's *Left open*: its `isFact` is 128's modal test, so the walk holds the words, not the kind).
    `[]` where it holds or no bar was read."""
    said = " ".join(str(bar or "").split())
    if not said:
        return []
    if said in (COMPATIBILITY_FACT_BAR, COMPATIBILITY_ABILITY_BAR, COMPATIBILITY_PERMISSION_BAR):
        return []
    return [{"what": "Compatibility's bar", "drawn": said,
             "want": [COMPATIBILITY_FACT_BAR, COMPATIBILITY_ABILITY_BAR, COMPATIBILITY_PERMISSION_BAR]}]


#: Spec 139 FR-3 (keel-web 175 FR-5): where the user pays (`locked.unit` null) the price step draws neither *Free to
#: them* nor its hint -- absent, never greyed -- unless the saved price already holds FREE.
CHAIN_FREE_TESTID = "chain-shape-FREE"
CHAIN_FREE_HINT_TESTID = "chain-free-hint"


def free_drawn_faults(seen: dict | None, b2b: bool, price: dict | None) -> list[dict]:
    """Spec 139 FR-3 (keel-web 175 FR-5): on a study where the user pays, `chain-shape-FREE` and `chain-free-hint` are
    absent from the price step (`seen["free_drawn"]`, `seen["free_hint_drawn"]`) -- unless the entry's own price is FREE
    (a saved FREE is drawn, 168 FR-5's rule). `[]` where it holds, on B2B, or where the step was not read for it."""
    if not seen or b2b or "free_drawn" not in seen or (price or {}).get("shape") == "FREE":
        return []
    faults = []
    for key, testid in (("free_drawn", CHAIN_FREE_TESTID), ("free_hint_drawn", CHAIN_FREE_HINT_TESTID)):
        if seen.get(key):
            faults.append({"what": f"{testid} drawn where the user pays (keel-web 175 FR-5)", "drawn": True,
                           "want": False})
    return faults


def role_in_sentence(label: str) -> str:
    """keel-web `founderLists.lowerFirst`: a role inside the bar loses its leading capital unless it opens on an acronym
    (*The CFO* -> *the CFO*, *HR director* kept)."""
    label = (label or "").strip()
    if len(label) < 2:
        return label.lower()
    return label if re.match(r"^[A-Z][A-Z]", label) else label[0].lower() + label[1:]


def split_answer(text: str) -> tuple[str, str]:
    """keel-web 150 FR-3 (`splitAnswer`): the Answer at its first full stop followed by a space -- the first box keeps
    the stop, the rest is the second; no such stop, the whole is the first."""
    said = (text or "").strip()
    stop = _FIRST_STOP.search(said)
    if not stop:
        return said, ""
    return said[:stop.start() + 1], said[stop.end():].strip()


def join_answer(what: str, how: str) -> str:
    """keel-web 150 FR-3 (`joinAnswer`): the two boxes as the one Answer text -- the first, a full stop (none added where
    the first already ends a sentence), the second; the first alone where the second is empty."""
    first, second = (what or "").strip(), (how or "").strip()
    if not second:
        return first
    if not first:
        return second
    return f"{first} {second}" if re.search(r"[.!?]$", first) else f"{first}. {second}"


#: Spec 118 FR-2 (keel-web 155 T021): the founder's time beside Purchase friction's picked step on Choose.
#: Spec 119 FR-8: the idea step's served lines are drawn -- the how and the belief boxes hold Keel's text (the what box
#: is the founder's, empty until named, keel-cloud 097).
IDEA_LINES_DRAWN = ("() => ['#idea-how', '#idea-belief'].every((sel) => "
                    "(document.querySelector(sel)?.value || '').trim() !== '')")
DURATION_INPUT_TESTID = "duration-input"
DURATION_COUNT_TESTID = "duration-count"
DURATION_UNIT_TESTID = "duration-unit"
#: Spec 130 (keel-cloud 199 FR-8, `AnswerPrompts`): Compatibility's Answer question -- never *the way they work* of
#: people whose use is not work (it read *How does it fit into the way they work today?*).
COMPATIBILITY_ANSWER_QUESTION = "How does it fit into what they already do today?"
COMPATIBILITY_ANSWER_QUESTION_198 = "How does it fit into the way they work today?"
#: Spec 132 FR-5 (keel-cloud 205 FR-1, `AnswerPrompts`): the two Answer questions 205 moved -- Purchase friction's the
#: buyer's own steps before paying, never the founder's trial (it read *What could slow down or stop a purchase?*), and
#: Commitment's the step and where any money goes (it read *What's the first real step you'd want them to take?*).
PURCHASE_FRICTION_ANSWER_QUESTION = "What must the buyer's own side clear before they pay?"
PURCHASE_FRICTION_ANSWER_QUESTION_204 = "What could slow down or stop a purchase?"
#: Spec 133 FR-3 (keel-cloud 211 FR-7, `AnswerPrompts`; cycle 10, proposal 9): Commitment's the step and what it would
#: cost them (205's read *..., and where would any money go?*, `COMMITMENT_ANSWER_QUESTION_205`).
COMMITMENT_ANSWER_QUESTION = "What's the first real step you'd want them to take, and what would it cost them?"
COMMITMENT_ANSWER_QUESTION_205 = "What's the first real step you'd want them to take, and where would any money go?"
COMMITMENT_ANSWER_QUESTION_204 = "What's the first real step you'd want them to take?"
#: Spec 130 (keel-cloud 199 FR-4, owed by keel-web): the time box's *not sure* -- ticked where the founder's time is not
#: sure (`vectors_script.walker_duration`); a page that draws none is typed the recorded time and says so.
DURATION_UNSURE_TESTID = "duration-unsure"


def sent_duration(writes: list[dict], dimension: str | None) -> dict | None:
    """Spec 118 FR-2: the `SavedList.duration` the Choose press's `PUT calibration/{vector}` carried for `dimension`
    (`{count, unit}`), or None."""
    for write in reversed(writes or []):
        body = write.get("body") if isinstance(write, dict) and isinstance(write.get("body"), dict) else {}
        for answer in body.get("answers") or []:
            if isinstance(answer, dict) and answer.get("dimension") == dimension:
                return (answer.get("list") or {}).get("duration") or None
    return None


def distinct_follow_up(line: str | None, typed: list) -> str | None:
    """Spec 118 FR-4d: the line a follow-up is answered with, or None (*Skip this one*) where this person already typed
    those words on an earlier follow-up of the same interview -- one scripted line per follow-up, never the same why on
    two rungs (keel-cloud 180 not foreseen 3: the AirCaps walk filed Walter's Price why under Buyer and payer too)."""
    if not line:
        return None
    said = " ".join(str(line).split()).lower()
    return None if any(" ".join(str(t or "").split()).lower() == said for t in typed or [] if t) else line


def _asked_items(items: list, wire_answers: dict) -> list:
    from harness import vectors_script as vs                       # noqa: PLC0415
    return vs.asked_items(items, wire_answers)


def _pointed_back(item: dict, wire_answers: dict) -> str | None:
    from harness import vectors_script as vs                       # noqa: PLC0415
    return vs.asked_after(item, wire_answers)[1]


def _sent_picks(row: dict, dimension: str | None) -> bool:
    """Spec 144 FR-1 (keel-cloud 233 FR-2): whether one kept PUT (`_request_row`) carried a `pickedIndex` for
    `dimension`'s list -- Compatibility's Check sends none since 233."""
    body = (row or {}).get("body") or {}
    for answer in body.get("answers") or [] if isinstance(body, dict) else []:
        if isinstance(answer, dict) and answer.get("dimension") == dimension:
            return (answer.get("list") or {}).get("pickedIndex") is not None
    return False


def served_picked_index(writes: list[dict], dimension: str | None) -> int | None:
    """Spec 116 FR-1: the `pickedIndex` Choose sent for `dimension` -- read off the last 2xx `PUT calibration/{vector}`
    the press kept (the last one where none was answered 2xx), never off the drawn list's position. None where no write
    carried it."""
    ok = [w for w in writes if isinstance(w.get("status"), int) and 200 <= w["status"] < 300]
    for write in reversed(ok or writes):
        body = write.get("body") if isinstance(write.get("body"), dict) else {}
        for answer in body.get("answers") or []:
            if isinstance(answer, dict) and answer.get("dimension") == dimension:
                return (answer.get("list") or {}).get("pickedIndex")
    return None


def sent_answer(writes: list[dict]) -> str | None:
    """Spec 116 FR-2: the one Answer text the Answer screen's Continue sent (`POST calibration/{vector}/draft`'s
    `answer`), the last such write's; None where none was kept."""
    for write in reversed(writes):
        body = write.get("body")
        if isinstance(body, dict) and "answer" in body:
            return body.get("answer")
    return None


def sent_how(writes: list[dict]) -> str | None:
    """Spec 140 FR-4b (keel-web 177 FR-1, `draftBody`; keel-cloud 228): the second field the Answer screen's Continue
    sent on Current solution -- `how`, `""` where the second box was empty -- from the same write `sent_answer` reads;
    None where that write carried none (an older web, every other dimension, the API path)."""
    for write in reversed(writes):
        body = write.get("body")
        if isinstance(body, dict) and "answer" in body:
            return body.get("how") if "how" in body else None
    return None
COST_MODE_GROUP = "Measured as"
#: keel-web 094 FR-1 (spec 064 FR-2): the chain's cost step -- the three ways, by their pills. Spec 090 FR-1 (keel-web
#: 134 FR-1, `CHAIN_COST_MODE_WORD`): RATE is *A share they lose* (was *A rate they lose*), and the modes are asked first
#: and alone, under the page's own line `chain-cost-line` (`costHowLine`, `cost_how_line` below).
CHAIN_COST_HOW = "How would you put what it costs them?"
#: Spec 179 FR-1 (keel-web 293 FR-5b, keel-cloud 295 FR-10): each mode says the cost is the EXTRA the issue causes --
#: *Extra money they spend*, *Extra time they spend* (they read *Money they spend*, *Time it takes*); the order the
#: registry's.
CHAIN_MODE_WORD = {"MONEY": "Extra money they spend", "HOURS": "Extra time they spend", "RATE": "A share they lose"}
CHAIN_MODE_WORD_BEFORE_293 = {"MONEY": "Money they spend", "HOURS": "Time it takes", "RATE": "A share they lose"}
#: keel-web 134 FR-1 (`COST_PAYER_B2B`, keel-cloud 152's `CostEstimate.B2B_PAYER`): who pays on a B2B study.
COST_PAYER_B2B = "the buyer's organisation"


def cost_how_line(payer: str | None, core: str | None) -> str:
    """keel-web 134 FR-1 (`translate.ts` `costHowLine`): the cost box's line names the cost, who pays it and the core of
    the loss -- *How would you put the cost of {core} to {payer}?*; without a payer *How would you put the cost of
    {core}?*; without a core *How would you put what it costs {payer}?*; with neither `CHAIN_COST_HOW`. Never the
    circumstance."""
    if not payer:
        return f"How would you put the cost of {core}?" if core else CHAIN_COST_HOW
    return f"How would you put the cost of {core} to {payer}?" if core else f"How would you put what it costs {payer}?"


def _sentence_lower(said: str | None) -> str | None:
    """keel-web `thePeople` / `costCore`'s case: collapsed spaces, the first letter lower-cased unless the words open on
    an acronym (*HR leads* keeps its capitals)."""
    text = " ".join(str(said or "").split())
    if not text:
        return None
    return text if len(text) > 1 and text[0].isupper() and text[1].isupper() else text[:1].lower() + text[1:]


def cost_line_parts(b2b: bool, context: dict | None, base: str | None) -> tuple[str | None, str | None]:
    """keel-web 134 `lib/costLine.ts`: who pays (`costPayer`: the buyer's organisation on a B2B study, else the context's
    people, `segment.core`, as a sentence takes them) and the core of the loss (`costCore` on a fresh draft: *each
    <occasion>*, the occasion the *of* box arrives with -- `corpus_scenario.chain_fill`'s `base`)."""
    payer = COST_PAYER_B2B if b2b else _sentence_lower(((context or {}).get("segment") or {}).get("core"))
    core = _sentence_lower(base)
    return payer, (f"each {core}" if core else None)


#: keel-web 134 FR-2 (J-4): the price step's six named choices, one radiogroup -- each shape's first choice keeps
#: `chain-shape-<SHAPE>`; the share's second base and up front's second outcome keep the ids of the controls they
#: replaced, `chain-share-RECOVERED` and `chain-then-nothing`. `chain-share-COST_BASE` is gone: `chain-shape-SHARE` is
#: that choice.
CHAIN_PRICE_CHOICE = {("AMOUNT_PERIOD", None): "chain-shape-AMOUNT_PERIOD", ("SHARE", "COST_BASE"): "chain-shape-SHARE",
                      ("SHARE", "RECOVERED"): "chain-share-RECOVERED",
                      ("UPFRONT_THEN", False): "chain-shape-UPFRONT_THEN", ("UPFRONT_THEN", True): "chain-then-nothing",
                      ("FREE", None): "chain-shape-FREE"}


def idea_boxes_text(lines: dict | None) -> str:
    """Spec 132 FR-13: the idea screen's boxes as drawn, one a line -- *Name: ...*, *What it is: ...* (the box beside the
    name, Keel's `idea_what` since keel-cloud 207), *How: ...*, *Belief: ...*; a box the page did not draw left out."""
    lines = lines or {}
    said = (("Name", lines.get("what")), ("What it is", lines.get("whatItIs")), ("How", lines.get("how")),
            ("Belief", lines.get("belief")))
    return "\n".join(f"{label}: {text}" for label, text in said if text is not None)


#: Spec 132 FR-14 (keel-web 169 FR-1, `contextIntro(windowShown)`): the context screen's intro counts the answers the
#: step holds -- five where the recall window is drawn (`servesGate(scope)`: every scope but money alone -- ALL, PROBLEM,
#: SOLUTION, SOLUTION_COMMERCIAL), four on money alone (COMMERCIAL), the shared second sentence once.
CONTEXT_INTRO_BOUNDARY = ("Every belief you give later, and every answer a stranger gives, is read inside this boundary "
                          "and nowhere else.")
CONTEXT_INTRO = f"Four short answers, a phrase each. {CONTEXT_INTRO_BOUNDARY}"
CONTEXT_INTRO_WITH_WINDOW = f"Five short answers, a phrase each. {CONTEXT_INTRO_BOUNDARY}"


def context_intro(scope: str = "ALL") -> str:
    """keel-web 171 `contextIntro(windowServed && !twoScreens)`: the intro counts the boxes on the screen it heads --
    *Four ...* on every screen a founder fills (1 of 2 with four boxes; money alone), on every scope. *Five ...*
    (`CONTEXT_INTRO_WITH_WINDOW`) is drawn only on a locked, unconfirmed context's single screen, which no walk fills."""
    return CONTEXT_INTRO


#: Spec 132 FR-10 (keel-web 168 FR-5, J-4): *A percent of what it gets back* -- absent on a fresh study (the wire serves
#: no name for RECOVERED as the payers say it; owed by keel-cloud), drawn only over a saved price that holds it.
CHAIN_RECOVERED_TESTID = "chain-share-RECOVERED"
RECOVERED_NOT_DRAWN = ("the price is a percent of what it gets back, and keel-web 168 draws no `chain-share-RECOVERED` on "
                       "a fresh study (J-4: keel-cloud owes the payers' name for it) -- the entry's price shape cannot "
                       "be picked")


def recovered_drawn_faults(seen: dict | None, fresh: bool = True) -> list[str]:
    """Spec 132 FR-10: on a fresh study the price step draws no `chain-share-RECOVERED` (`seen["recovered_drawn"]`)."""
    if not seen or "recovered_drawn" not in seen or not fresh:
        return []
    return ["chain-share-RECOVERED is drawn on a fresh study (keel-web 168 FR-5)"] if seen["recovered_drawn"] else []


#: keel-web 134 T002: the period chips (`chain-period-<period>`), not their label `chain-period-label`.
CHAIN_PERIOD_CHIPS = "[data-testid^=chain-period-]:not([data-testid=chain-period-label])"


def chain_price_choice(price: dict) -> str:
    """The test id of the one choice a chain price is (keel-web 134 FR-2's six)."""
    shape = price["shape"]
    if shape == "SHARE":
        return CHAIN_PRICE_CHOICE[("SHARE", price.get("shareBase") or "COST_BASE")]
    if shape == "UPFRONT_THEN":
        return CHAIN_PRICE_CHOICE[("UPFRONT_THEN", bool(price.get("thenNothing")))]
    return CHAIN_PRICE_CHOICE[(shape, None)]


#: keel-web 094 FR-2: the chain's price step.
CHAIN_SHAPE_GROUP = "The shape of your price"
COST_MODE_WORD = {"AMOUNT": "Fixed amount", "HOURS": "Hours"}
#: Spec 090 FR-4 (keel-web 130 FR-1, `personaQuestion` / `personaSame`): the question names the typed WHO and the idea
#: (*Would {actor} decide to use and pay for {idea}, or would someone else?*; was *Who makes the buying decision?*), so
#: the radiogroup is found by the question's shape; the first option is *{Actor} decides* (*decide* on a plural WHO;
#: was *The same person would decide to pay*), the second *Someone else decides* (was *Someone else would decide*).
PERSONA_QUESTION = re.compile(r"^Would .+ decide to use and pay for .+, or would someone else\?$")
PERSONA_SAME = re.compile(r"^(?!Someone else ).+ decides?$")
PERSONA_SOMEONE_ELSE = "Someone else decides"
PERSONA_ROLE = "If someone else, what role would that person typically have?"
#: keel-web 099 FR-6 (`PERSONA_TITLE_LABEL`): the decider's job title, one to five words; Continue waits for it.
PERSONA_TITLE = "What is their job title?"
#: Spec 175 FR-5 (keel-web 284 FR-9, keel-cloud 288 FR-12, contract 99): one box on *Someone else decides* -- the job
#: title; the role box is gone and the cloud derives the role (*the {title}*). A page still drawing the role box is
#: walked as before.
PERSONA_TITLE_284 = "Who decides? Their job title"
BEFORE_CONTINUE = "Continue"
BEFORE_LOCK = "Lock and write the questions"           # until keel-web 069
#: keel-web 069 `translate.ts`: L1, the last screen of step 5 (2 of 2 since keel-web 113 hid the word; alone in the
#: problem study). Spec 090 FR-4 (keel-web 130 FR-2): the title names the people (`beforeInterviewerTitle`, `l1_title`;
#: was *Who asks the questions*), the button the face it records (*Lock and record {face}*; was *Lock and record the
#: interviewer*), an account on its own AI *Lock and write the questions* (was *Lock and approve*) under its own line.
L1_TITLE = "Who should ask them your questions?"
#: Spec 154 FR-1 (keel-web 187 FR-7, keel-cloud 247 FR-1): the lock screen picks no face -- on both doors its title is
#: *Lock your answers*, its one line says who asks is chosen on Sent kind by kind, no carousel, no switch, and the button
#: *Lock and write the questions* (`BEFORE_LOCK_APPROVE`); the body `{expectedRevision}` alone.
L1_TITLE_187 = "Lock your answers"
BEFORE_INTERVIEWER_SUB_187 = ("Keel writes the questions people will be asked from your answers as they stand. Who asks them, "
                              "and how, you choose on Sent, kind by kind.")
#: Spec 154 (keel-web 191 FR-1, keel-cloud 251): the lock screen says what it saves -- *Save your answers*, no sub, the
#: problem as typed (`lock-problem`, its one *Change*), the plan's rows read-only (`lock-plan-row`), one sentence
#: (`lock-sentence`) above *Save and write the questions*, its price after it while the project is unpaid on Keel's AI
#: (`data-price` *shown*: *· 1,000 credits* / *· your first project is free*), none on its own AI; no Back.
L1_TITLE_191 = "Save your answers"
LOCK_SENTENCE_191 = "Keel writes the questions people will be asked from these answers. You can't change them after this."
BEFORE_LOCK_191 = "Save and write the questions"
BEFORE_BACK_WORD = "Back"
LOCK_PROBLEM_KICKER_191 = "The problem, as you wrote it"
BEFORE_LOCK_RECORD = re.compile(r"^Lock and record \S.*$")
BEFORE_LOCK_APPROVE = "Lock and write the questions"
BEFORE_INTERVIEWER_OWN = ("This account runs on its own AI, so people read the questions and tap their answers. The AI "
                          "interviewer needs Keel's credits.")
#: keel-web 130 FR-3 (`BEFORE_SCREEN.pilot`): the pilot screen's title (was *The pilot*), read into the step's record.
PILOT_TITLE = "Offer a pilot?"
#: Spec 114 FR-1 (keel-web 146 FR-2, `BeforeStep`, `translate.ts`): the pilot screen is one question and two option
#: cards -- `[data-testid=pilot-pick]` (`role=radiogroup`) holding `pilot-yes` *Yes, ask them* (`BEFORE_PILOT_YES`) and
#: `pilot-no` *No pilot* (`BEFORE_PILOT_NO`), each `role=radio`, neither `aria-checked` on open; the step's
#: `[data-testid=before-continue]` reads *Continue* and is disabled until a pick, then *Continue · Yes* / *Continue · No*
#: (`beforePilotContinue`). Where the money is in scope and Commitment's step is stored, `pilot-first-step` reads *Your
#: first step: {step}* (`beforePilotFirstStep`). No textbox, no checkbox.
PILOT_PICK_TESTID = "pilot-pick"
PILOT_CARDS = {"pilot-yes": "Yes, ask them", "pilot-no": "No pilot"}
PILOT_FIRST_STEP = "Your first step: "
BEFORE_CONTINUE_TESTID = "before-continue"
#: The founder's word (`PUT /v2/projects/{id}/word`): a pilot pick that differs from the stored opt-in writes it at once.
WORD_PATH = re.compile(r"/v2/projects/[^/]+/word$")
#: How long a pick is given to send a write it should not send (*Yes* on a new project writes nothing).
PILOT_SETTLE_MS = 1_500


def pilot_continue(yes: bool) -> str:
    """keel-web 146 `beforePilotContinue`: *Continue · Yes* / *Continue · No*."""
    return f"{BEFORE_CONTINUE} · {'Yes' if yes else 'No'}"


def pilot_testid(yes: bool) -> str:
    return "pilot-yes" if yes else "pilot-no"


def l1_title(people: str | None) -> str:
    """keel-web 130 FR-2 (`beforeInterviewerTitle`): *Who should ask {people} your questions?*. Spec 118 FR-4c(f)
    (keel-web 156 FR-1, T001): `people` is `{actor_plural}` -- the typed WHO in the plural, as keel-cloud fills it -- at
    any length (130's ten-word cap and its *them* are gone); *them* only with no people to name."""
    return f"Who should ask {people.strip()} your questions?" if people and people.strip() else L1_TITLE


# keel-web 156 FR-1 (J-6; spec 118 FR-4c(f)): `actor_plural` is not on the wire, so the lock step says the context's
# `actor` in the plural by keel-web's grammar (`translate.ts` `peoplePlural` / `pluralOfWords` / `readsPlural`, ported
# word for word): the article dropped, a WHO already plural kept, else its head noun (the last word before a
# preposition, a relative or a participle) pluralised and a *who/that/which* verb agreed; the first letter lowered
# unless the WHO opens on an acronym. The cloud's own `actor_plural` (the context job's, spec 123) can differ --
# 03-lullaby's is *parents of babies under six months* where the page says *parents* -- so the mirror follows the page
# (the matrix's s012 of 2026-11-01). No trade is special-cased.
_HEAD_ENDS = re.compile(r"^(of|at|in|on|for|with|who|whose|that|which|from|to|under|over|across|by|near|without|"
                        r"[^\W\d_]+ing)$", re.IGNORECASE)
_PLURAL_ALWAYS = {"people", "children", "men", "women", "folks"}
#: keel-web 159 J-2 (`PLURAL_IRREGULAR`): *someone* / *somebody* read *people* (keel-cloud's *Someone who runs ...* label).
_PLURAL_IRREGULAR = {"person": "people", "man": "men", "woman": "women", "child": "children", "someone": "people",
                     "somebody": "people"}
_VERB_PLURAL = {"has": "have", "is": "are", "was": "were", "does": "do"}


def _head_cut(words: list[str]) -> int:
    return next((i for i, w in enumerate(words) if i > 0 and _HEAD_ENDS.match(w)), -1)


def reads_plural(actor: str) -> bool:
    """keel-web `readsPlural`: the head noun ends in a plural *s* (*parents*, never *boss* or *bus*)."""
    words = actor.strip().split()
    if not words:
        return False
    cut = _head_cut(words)
    head = (words[cut - 1] if cut > 0 else words[-1]).lower()
    head = "".join(ch for ch in head if ch.isalpha() or ch in "'\u2019")
    if head in _PLURAL_ALWAYS:
        return True
    return re.search(r"[^siu'\u2019]s$", head) is not None


def _plural_word(word: str) -> str:
    if sum(1 for ch in word if ch.isupper()) >= 2:
        return word + "s"
    irregular = _PLURAL_IRREGULAR.get(word.lower())
    if irregular:
        return irregular
    if re.search(r"(s|x|z|ch|sh)$", word, re.IGNORECASE):
        return word + "es"
    if re.search(r"[^aeiou]y$", word, re.IGNORECASE):
        return word[:-1] + "ies"
    return word + "s"


def _verb_plural(word: str) -> str:
    said = _VERB_PLURAL.get(word.lower())
    if said:
        return said
    if re.search(r"(ch|sh|ss|x|z)es$", word, re.IGNORECASE):
        return word[:-2]
    return word[:-1] if re.search(r"[^s]s$", word, re.IGNORECASE) else word


def _plural_of_words(said: str) -> str | None:
    words = [w for w in re.sub(r"^(the|a|an)\s+", "", said, flags=re.IGNORECASE).split() if w]
    if not words:
        return None
    if reads_plural(" ".join(words)):
        return " ".join(words)
    cut = _head_cut(words)
    head = cut - 1 if cut > 0 else len(words) - 1
    words[head] = _plural_word(words[head])
    if cut > 0 and re.match(r"^(who|that|which)$", words[cut], re.IGNORECASE) and cut + 1 < len(words):
        words[cut + 1] = _verb_plural(words[cut + 1])
    return " ".join(words)


#: keel-web `founderLists.ts`: a list item's cap where the wire serves none (`saves.maxWords` absent).
DEFAULT_ITEM_WORDS = 9


def served_word_cap(question: dict | None) -> int:
    """Spec 119 (keel-cloud 187 FR-1, keel-web 158 T006): a list's item cap as the wire serves it -- `saves.maxWords`
    (Compatibility's 16 since 187, every other list's 9) -- or 9 where none is served."""
    cap = ((question or {}).get("saves") or {}).get("maxWords")
    return int(cap) if isinstance(cap, int) and cap > 0 else DEFAULT_ITEM_WORDS


def check_intro_cap(intro: str | None) -> int | None:
    """keel-web 158 T006 (`listCheckIntro(dimension, maxWords)`): the *under {n} words each* the Check intro says, or None
    where it says none."""
    found = re.search(r"\bunder (\d+) words each\b", intro or "")
    return int(found.group(1)) if found else None


def people_plural(actor: str | None) -> str | None:
    """keel-web `peoplePlural`: the typed WHO in the plural, mid-sentence -- *parent* -> *parents*, *HR manager* ->
    *HR managers*, *person who has a baby* -> *people who have a baby*, *parents of babies under six months* kept."""
    said = re.sub(r"^(the|a|an)\s+", "", re.sub(r"\s+", " ", (actor or "").strip()), flags=re.IGNORECASE)
    if not said:
        return None
    acronym = len(said) >= 2 and said[0].isupper() and said[1].isupper()
    return _plural_of_words(said if acronym else said[0].lower() + said[1:])


def before_lock_record(face: str) -> str:
    """keel-web 130 FR-2 (`beforeLockRecord`): the lock names the face it records."""
    return f"Lock and record {face}"


#: keel-web 132 FR-2 (spec 094 FR-2): where the server serves `recordOnSend: true` (staging alone) the lock card's
#: first child is one switch, on by default -- `<label class="before__switch" data-testid="record-at-lock"><input
#: type="checkbox" role="switch" checked> <span>Record {face} at lock · 400 credits</span></label>`. On, the lock
#: records and its body carries no `recordOnSend`; off, it carries `recordOnSend: true`. The harness reads it and never
#: turns it off.
RECORD_AT_LOCK = "record-at-lock"


def record_at_lock_switch(face: str, credits: int) -> str:
    """keel-web 132 FR-2 (`recordAtLockSwitch(face, credits)`): the switch's label -- the face picked (*the
    interviewer* before one is) and the served `changePrice`."""
    return f"Record {face} at lock · {credits} credits"
NAV_LOCK_LINE = "Opens once you start recruiting"
NAV_LOCKED_LABEL = "Project sections, locked until recruiting starts"
SEND_THE_QUESTIONS = "Send the questions"
SEND_NAME = "Their name"
SEND_NEXT = re.compile(r"Next — see what they.ll be asked")
MAKE_THEIR_LINK = "Make their link"

#: keel-web 123 (spec 075 FR-2), `translate.ts`: the chain cost step's helper lines and the rate's default note.
CHAIN_UNIT_HELP = "What you count it against: a person, a site, a company."
CHAIN_HOURS_BASE_HELP = "What the time goes on."
#: Spec 132 FR-10 (keel-web 168 FR-6, `chainBaseHelp(base)`): the rate's line under *of* names the base as the box holds
#: it -- *The part of the balance they lose.*, *The part they lose.* with none (`chain_base_help`); 123's *What they
#: lose a share of.* is `CHAIN_BASE_HELP_123`. The count chip (`chain-measure-count`, clicked by id) reads the count word.
CHAIN_BASE_HELP = "The part of {base} they lose."
CHAIN_BASE_HELP_NONE = "The part they lose."
CHAIN_BASE_HELP_123 = "What they lose a share of."


def chain_base_help(base: str | None) -> str:
    """keel-web 168 `chainBaseHelp`: *The part of {base} they lose.*, the base trimmed; *The part they lose.* with none."""
    said = str(base or "").strip()
    return CHAIN_BASE_HELP.format(base=said) if said else CHAIN_BASE_HELP_NONE
HOURLY_RATE_DEFAULTED = "Keel's default for this market. Change it if yours differs."
#: keel-cloud 141 (`CommercialChain.KEEL_READS`, `countsSentence`): Keel's own reading of Ability to pay, and which of the
#: budget question's answers count, by kind of study. Since keel-cloud 145 FR-1 (spec 076 FR-1) the said line of a row
#: read off the budget question is the counts sentence alone (the row's subtitle carries Keel's reading).
KEEL_READS = "Keel reads "
COUNTS_SENTENCE = {True: "Counts for you: a budget line they already had, or other spending. Counts against: a new "
                         "budget line, or none.",
                   False: "Counts for you: money they already spend. Counts against: new money, or couldn't pay it."}
#: keel-cloud 145 FR-1 (`CommercialChain.BUDGET_SUPPORTS`): the budget question's answers that count for the founder --
#: the bars drawn on (green) on a row read off the budget question, every other bar muted.
BUDGET_SUPPORTS = ("from_spend", "existing_line", "charged_to_users", "taken_from_other_spend")  # + keel-cloud 198 FR-5
#: keel-cloud's sub-line for a named set's other bars -- never on a fixed set (145 FR-1: the budget bars).
DIDNT_NAME = "which you didn't name"
#: keel-web `priceCostBox`: the Price step's cost box around the served `costEstimate.said`.
PRICE_COST_BOX = "You estimate the problem costs them {said}."
IV_BEGIN = "Begin"
IV_CONTINUE = "Continue"
IV_NEXT = "Next"
IV_SEND = "Send my answers"
IV_YES = "Yes"
IV_NO = "No"
IV_COST_MODE_GROUP = "Measured as"
IV_COST_MODE_WORD = {"AMOUNT": "Amount", "HOURS": "Hours"}
#: keel-web 135 H-5 (`RESPONDENT_PICK_ONE`): the hint over every one-pick screen -- Importance's `pick_one_then_one` and
#: Relative advantage's `scale_four` included. *Pick two.* (`IV_PICK_TWO`) is never drawn on contract 47 (spec 090 FR-2).
IV_PICK_ONE = "Pick one."
#: Spec 089 FR-3 (keel-cloud 158, keel-web 135 FR-2): Importance's control since contract 46, and its second ask's
#: prompt and escape as the item serves them (`secondAsk`), read from the item where served.
PICK_ONE_THEN_ONE = "pick_one_then_one"
IV_ONE_MORE = "And one more?"
IV_NOTHING_ELSE = "Nothing else"
#: keel-web 099 FR-6 (`GATE_RATHER_NOT_SAY`): the gate story's second chip, after the occasion's.
GATE_RATHER_NOT_SAY = "I'd rather not say"
#: keel-web 096: the segment chip's answers are the gate's own Yes / No.
IV_CHIP_WORD = {"YES": "Yes", "NO": "No"}
IV_TWO_PICKED = "2 of 2 picked. Untick one to change."


def gate_chip_word(occasion: str | None) -> str:
    """keel-web `gateChipWord`: the gate story's one chip (contract 13: CANT_RECALL alone)."""
    return f"I can't recall one particular {(occasion or '').strip() or 'time'}"


def _wait_url(page: Page, pattern: str, *, timeout_s: float = 30) -> None:
    page.wait_for_url(re.compile(pattern), timeout=timeout_s * 1000)


#: Spec 096 FR-1: where the idea card's Save lands after a refused lock's edit -- the solution's first question where
#: the solution is in scope, who decides (`/define/persona`) in the money-only study (keel-web 109 FR-3,
#: `IdeaCheck.tsx`). One pattern for the wait, read back by `idea_save_landing`.
IDEA_SAVE_LANDINGS = {"solution": r"/define/solution/q/\d+$", "persona": r"/define/persona$"}
IDEA_SAVE_LANDS = "|".join(f"(?:{p})" for p in IDEA_SAVE_LANDINGS.values())


def idea_save_landing(url: str | None) -> str | None:
    """Spec 096 FR-1: which of the scope's next screens the idea's Save landed on (`solution` / `persona`), or None."""
    for landed, pattern in IDEA_SAVE_LANDINGS.items():
        if re.search(pattern, str(url or "")):
            return landed
    return None


def _button(page, name, *, exact: bool = True):
    return page.get_by_role("button", name=name, exact=exact) if isinstance(name, str) else \
        page.get_by_role("button", name=name)


def _input_value(page, testid: str) -> str | None:
    """An input's value by its test id, or None where it is not drawn."""
    box = page.get_by_test_id(testid)
    return box.first.input_value() if box.count() else None


def _line_text(scope, selector: str) -> str:
    """Spec 125 FR-3 (keel-web 161 FR-2): one line read whole -- the first match's `textContent`, whitespace folded --
    since the stranger's first line is split around `b.iv-mark[data-testid=idea-mark]` (*Imagine <b>Titam</b>, a ...*)
    and a single text node of it is never the line. "" where nothing matches."""
    try:
        found = scope.locator(selector)
        return " ".join(str(found.first.text_content() or "").split()) if found.count() else ""
    except Exception:  # noqa: BLE001 - a read, never load-bearing
        return ""


def idea_mark(scope) -> str | None:
    """Spec 125 FR-3 (keel-web 161 FR-2): the name the stranger's line marks (`[data-testid=idea-mark]`), or None where
    the line carries no mark (*Imagine Fresco.* with no served name, a line from before 185)."""
    try:
        found = scope.get_by_test_id("idea-mark")
        return " ".join(str(found.first.text_content() or "").split()) if found.count() else None
    except Exception:  # noqa: BLE001 - a read
        return None


def _first_text(scope, selector: str) -> str:
    """The first match's text, or "" at once when nothing matches -- never Playwright's thirty-second
    wait for an element a screen variant does not draw (the decider banner on a B2C page)."""
    try:
        found = scope.locator(selector)
        return found.first.inner_text() if found.count() else ""
    except Exception:  # noqa: BLE001 - a read, never load-bearing
        return ""


def _text(page: Page) -> str:
    """The rendered words of the page's working region: `main` where keel-web draws one, the body
    otherwise (the founder's shell has no `<main>`)."""
    return _screen_text(page, "main") or _screen_text(page, "body")


def _number(value) -> str:
    value = float(value)
    return str(int(value)) if value.is_integer() else str(value)


def _tc(locator) -> str:
    """The first match's DOM words (`text_content`, not the CSS's capitals), "" at once when nothing matches."""
    try:
        return " ".join((locator.first.text_content() or "").split()) if locator.count() else ""
    except Exception:  # noqa: BLE001 - a read
        return ""


def _words(locator) -> str:
    """The first match's DOM words with a space between every text node (`_SCREEN_TEXT_JS`), so two elements' words
    never run together ("Low." + "Smallest" reads "Low. Smallest", not "Low.Smallest"): what a token is cut from."""
    try:
        return (locator.first.evaluate(_SCREEN_TEXT_JS) or "") if locator.count() else ""
    except Exception:  # noqa: BLE001 - a read
        return ""


def _value(locator) -> str:
    try:
        return locator.input_value()
    except Exception:  # noqa: BLE001 - a read
        return ""


def boxes_overlap(a: dict | None, b: dict | None) -> bool:
    """Whether two bounding boxes (`{x, y, width, height}`) share any area -- keel-web 106 FR-5's friction row: the
    value and the status columns side by side, or wrapped one under the other, never over each other."""
    return bool(a and b and a["x"] < b["x"] + b["width"] and b["x"] < a["x"] + a["width"]
                and a["y"] < b["y"] + b["height"] and b["y"] < a["y"] + a["height"])


def _json_body(response) -> dict:
    try:
        body = response.json()
    except Exception:  # noqa: BLE001 - an empty or non-JSON body
        return {}
    return body if isinstance(body, dict) else {"body": body}


# ------------------------------------------------------------------- keel-web 080's guide (spec 054)
#
# The six test ids, the seam's name and the files, spelled once (keel-web `specs/080-guide-welcome/spec.md` FR-6,
# FR-1, FR-2.7). The page objects press and read by these and never by words (054 judgement call 2).

GUIDE_WELCOME = "[data-testid='guide-welcome']"
GUIDE_FACE = "[data-testid='guide-face']"
GUIDE_CAPTION = "[data-testid='guide-caption']"
GUIDE_SNIPPET = "[data-testid='guide-snippet']"
GUIDE_SKIP = "[data-testid='guide-skip']"
GUIDE_REPLAY = "[data-testid='guide-replay']"
#: `window.__keelGuide {seek(seconds), cuesFired[]}` -- keel-web's test build only (`import.meta.env.MODE === "test"`).
GUIDE_SEAM = "__keelGuide"
#: The welcome's files, keel-web's own `public/guide/` (design D29).
WELCOME_CUES_PATH = "/guide/welcome.cues.json"
WELCOME_CAPTIONS = "welcome.vtt"
#: keel-web 080 judgement call 2: *Play the welcome again* lives at the foot of the Feedback panel; the panel's trigger
#: is `FeedbackTab`'s one button (`.fb-tab`, `aria-haspopup="dialog"`), the right-edge tab above 720 px.
FEEDBACK_TRIGGER = "button.fb-tab[aria-haspopup='dialog']"
#: The project's first screen has drawn: the shell's main column holds something.
PROJECT_SCREEN = ".shell--project .shell__main > *"
GUIDE_SEEN_PATH = re.compile(r"/v2/projects/[^/?#]+/guide-seen(?:[?#]|$)")
OVERVIEW_PATH = re.compile(r"/v2/projects/([^/?#]+)/overview(?:[?#]|$)")
#: A founder write: anything but a read under one project (the create, `POST /v2/projects`, has no id segment).
PROJECT_WRITE = re.compile(r"/v2/projects/[^/?#]+(?:/[^?#]*)?(?:[?#]|$)")
#: After a press that should post nothing, how long a `guide-seen` request is waited for before "none" is read.
GUIDE_SETTLE_MS = 750

#: One read of the sheet's face, in one round trip: the `<video>`'s state, its captions track, and `currentTime` again
#: 600 ms later (054 judgement call 1: whether the clock moves is recorded, and required only where it decodes).
_FACE_JS = r"""async (sel) => {
  const v = document.querySelector(sel);
  if (!v) return null;
  const track = v.querySelector('track');
  const tt = v.textTracks && v.textTracks.length ? v.textTracks[0] : null;
  const first = {paused: v.paused, muted: v.muted, autoplay: v.autoplay, readyState: v.readyState,
                 currentTime: v.currentTime, error: v.error ? v.error.code : null,
                 duration: Number.isFinite(v.duration) ? v.duration : null, src: v.currentSrc || v.src || ''};
  await new Promise((r) => setTimeout(r, 600));
  return {...first, currentTimeLater: v.currentTime, pausedLater: v.paused, readyStateLater: v.readyState,
          errorLater: v.error ? v.error.code : null,
          track: track ? {src: track.src, kind: track.kind, mode: tt ? tt.mode : null} : null};
}"""

#: Skip's box against the viewport, and what `elementFromPoint` finds at its centre.
_SKIP_JS = r"""(sel) => {
  const s = document.querySelector(sel);
  const vw = window.innerWidth, vh = window.innerHeight;
  if (!s) return {present: false, visible: false, enabled: false, in_view: false, hit: false,
                  viewport: {width: vw, height: vh}};
  const r = s.getBoundingClientRect();
  const cs = getComputedStyle(s);
  const visible = r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'
                  && parseFloat(cs.opacity || '1') > 0;
  const at = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
  return {present: true, visible, enabled: !s.disabled && s.getAttribute('aria-disabled') !== 'true',
          in_view: r.top >= 0 && r.left >= 0 && r.bottom <= vh && r.right <= vw,
          hit: !!at && (at === s || s.contains(at)), focused: document.activeElement === s,
          words: (s.innerText || '').replace(/\s+/g, ' ').trim(),
          box: {x: r.left, y: r.top, width: r.width, height: r.height}, viewport: {width: vw, height: vh},
          scroll: {x: window.scrollX, y: window.scrollY}};
}"""

#: Every control inside the sheet, with its words and its accessible label.
_CONTROLS_JS = r"""(sel) => {
  const root = document.querySelector(sel);
  if (!root) return [];
  const all = root.querySelectorAll('button, a, input, select, textarea, label, [role=button], [role=link], '
                                    + '[role=checkbox], [role=switch], [tabindex]:not([tabindex="-1"])');
  return Array.from(all).map((el) => ({
    tag: el.tagName.toLowerCase(), testid: el.getAttribute('data-testid'), role: el.getAttribute('role'),
    words: (el.innerText || '').replace(/\s+/g, ' ').trim(), label: el.getAttribute('aria-label'),
    visible: !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length)}));
}"""


def _guide_of(response) -> dict | None:
    """The `Overview.guide` a response carried, `None` when it carried none (a cloud before contract 20)."""
    body = _json_body(response)
    guide = body.get("guide")
    return guide if isinstance(guide, dict) else None


def _request_row(request) -> dict:
    """A request as the record keeps it: method, path, body, and the status it was answered (read after the event)."""
    try:
        body = request.post_data_json
    except Exception:  # noqa: BLE001 - a body that is not JSON
        body = request.post_data
    try:
        response = request.response()
        status = response.status if response is not None else None
    except Exception:  # noqa: BLE001 - a request that failed has no response
        status = None
    return {"method": request.method, "path": request.url.split("?")[0], "body": body, "status": status}


class GuideWire:
    """What the founder's page sent and received about the guide while attached (spec 054): every `guide-seen`
    request, every overview it read (its `guide` and `revision`), and every founder write under the project -- kept as
    Playwright objects in the order they came and read after, never inside the handler (a body read there waits on the
    handler itself). Machinery: it asserts nothing."""

    def __init__(self, page: Page):
        self.page = page
        self.events: list[tuple[str, Any]] = []
        self._on = False

    def attach(self) -> "GuideWire":
        if not self._on:
            self.page.on("request", self._request)
            self.page.on("response", self._response)
            self._on = True
        return self

    def detach(self) -> None:
        if self._on:
            self.page.remove_listener("request", self._request)
            self.page.remove_listener("response", self._response)
            self._on = False

    def _request(self, request) -> None:
        if request.method == "POST" and GUIDE_SEEN_PATH.search(request.url):
            self.events.append(("guide", request))

    def _response(self, response) -> None:
        url, method = response.url, response.request.method
        if method == "GET" and OVERVIEW_PATH.search(url):
            self.events.append(("overview", response))
        elif method in ("PUT", "POST", "PATCH", "DELETE") and PROJECT_WRITE.search(url) \
                and not GUIDE_SEEN_PATH.search(url):
            self.events.append(("write", response))

    def guide_posts(self) -> list[dict]:
        return [_request_row(r) for kind, r in self.events if kind == "guide"]

    def overviews(self) -> list[dict]:
        """Each overview the page received, in order: its `guide` (or None) and `revision`."""
        out = []
        for kind, response in self.events:
            if kind == "overview":
                body = _json_body(response)
                out.append({"guide": _guide_of(response), "revision": body.get("revision"),
                            "status": response.status})
        return out

    def received(self) -> dict | None:
        """The `guide` of the first overview the page received, or None."""
        seen = self.overviews()
        return seen[0]["guide"] if seen else None

    def writes_after_guide(self) -> list[dict]:
        """The founder writes the page made after its first `guide-seen` request, in order."""
        out, after = [], False
        for kind, obj in self.events:
            if kind == "guide":
                after = True
            elif kind == "write" and after:
                out.append({"method": obj.request.method, "path": obj.url.split("?")[0], "status": obj.status})
        return out

    def wait_overview(self, timeout_s: float) -> bool:
        """Waits for the page's first overview response (an event, never a bare sleep); True when one came."""
        if any(kind == "overview" for kind, _ in self.events):
            return True
        try:
            self.page.wait_for_event("response", predicate=lambda r: r.request.method == "GET"
                                     and bool(OVERVIEW_PATH.search(r.url)), timeout=timeout_s * 1000)
        except Exception:  # noqa: BLE001 - none came: the caller reads that
            pass
        return any(kind == "overview" for kind, _ in self.events)


class GuideWelcome:
    """keel-web 080's welcome sheet (spec 054 FR-1): the face, the caption, the snippet, Skip, *Play the welcome again*
    and the test build's seam. Acts and reads; asserts nothing (this module's rule) -- `evals/corpus_scenario.
    leg_welcome` judges what it reads, `evals/guide_marks.py` scores it."""

    def __init__(self, page: Page, recorder: Recorder, base_url: str = "", *, sheet: str = ""):
        self.page = page
        #: The sheet this object reads: the welcome by default; spec 057 hands it 086's report or opener sheet (the
        #: same `GuideSheet`, another test id) and reads it with the same calls.
        self.sheet = sheet or GUIDE_WELCOME
        self.base = (base_url or "").rstrip("/")
        self._b = _BrowserStep(recorder, page, "founder")
        self.recorder = recorder

    # --------------------------------------------------------------------------------------------- reads

    def present(self, timeout_s: float = 10) -> bool:
        """True once the sheet is visible, False if it never was within `timeout_s`."""
        try:
            self.page.locator(self.sheet).first.wait_for(state="visible", timeout=timeout_s * 1000)
            return True
        except Exception:  # noqa: BLE001 - absence is a reading, not a crash
            return False

    def count(self) -> int:
        return self.page.locator(self.sheet).count()

    def clip(self) -> dict:
        """keel-web 114 FR-1 (spec 073 FR-4): the sheet's clip key (`data-clip`) and the face's files -- the video's
        `src` and `poster` and its captions track's `src` -- as drawn."""
        none = {"clip": None, "src": None, "poster": None, "track": None}
        try:
            return self.page.evaluate("""([sheet, face]) => {
              const s = document.querySelector(sheet); const v = document.querySelector(face);
              const t = v && v.querySelector('track');
              return {clip: s ? s.getAttribute('data-clip') : null, src: v ? v.getAttribute('src') : null,
                      poster: v ? v.getAttribute('poster') : null, track: t ? t.getAttribute('src') : null};
            }""", [self.sheet, GUIDE_FACE]) or none
        except Exception:  # noqa: BLE001 - a read
            return none

    def absent(self, after: Callable[[], Any] | None = None, *, timeout_s: float = 15,
               grace_s: float = 5, seen_key: str = "welcomeSeen", screen: str = "") -> dict:
        """The sheet's count, read only once the page has received the overview that carries `guide` and drawn the
        project's first screen (never a bare sleep). `after` opens the page (a `goto`); the overview is listened for
        from before it. When the overview the page received does not say `welcomeSeen: true` the page could still open
        the sheet (its chunk is lazy), so the sheet is waited for up to `grace_s` before the count is read."""
        responses: list = []

        def keep(response) -> None:
            if response.request.method == "GET" and OVERVIEW_PATH.search(response.url):
                responses.append(response)

        self.page.on("response", keep)
        try:
            if after is not None:
                after()
            if not responses:
                try:
                    self.page.wait_for_event("response", predicate=lambda r: r.request.method == "GET"
                                             and bool(OVERVIEW_PATH.search(r.url)), timeout=timeout_s * 1000)
                except Exception:  # noqa: BLE001 - recorded as no overview
                    pass
            try:
                self.page.locator(screen or PROJECT_SCREEN).first.wait_for(state="visible",
                                                                           timeout=timeout_s * 1000)
                drawn = True
            except Exception:  # noqa: BLE001 - recorded
                drawn = False
            guide = _guide_of(responses[0]) if responses else None
            if not (guide or {}).get(seen_key) is True:
                try:
                    self.page.locator(self.sheet).first.wait_for(state="attached", timeout=grace_s * 1000)
                except Exception:  # noqa: BLE001 - the expected outcome
                    pass
            count = self.count()
        finally:
            self.page.remove_listener("response", keep)
        return {"count": count, "received": guide, "screen": drawn, "overviews": len(responses),
                "url": self.page.url}

    def face(self) -> dict | None:
        """`guide-face`: paused, muted, autoplay, readyState, currentTime and again 600 ms later, the media error's code,
        the duration, and the captions track's src, kind and mode -- one round trip."""
        try:
            return self.page.evaluate(_FACE_JS, GUIDE_FACE)
        except Exception:  # noqa: BLE001 - a read
            return None

    def clock(self) -> float | None:
        """The face's `currentTime` alone (a cheap read, for "before any cue")."""
        try:
            return self.page.evaluate("(sel) => { const v = document.querySelector(sel); "
                                      "return v ? v.currentTime : null; }", GUIDE_FACE)
        except Exception:  # noqa: BLE001 - a read
            return None

    def wait_cue(self, cue_id: str, *, timeout_s: float = 2.0) -> str | None:
        """Waits (a condition, bounded) for the snippet to draw `cue_id` after a seek, then reads `data-cue`."""
        try:
            self.page.locator(f"{GUIDE_SNIPPET}[data-cue='{cue_id}']").first.wait_for(state="attached",
                                                                                     timeout=timeout_s * 1000)
        except Exception:  # noqa: BLE001 - read whatever is drawn
            pass
        return self.cue()

    def caption(self) -> str:
        """The live caption line as drawn (`guide-caption`)."""
        return _tc(self.page.locator(GUIDE_CAPTION))

    def caption_visible(self) -> bool:
        try:
            found = self.page.locator(GUIDE_CAPTION)
            return bool(found.count()) and found.first.is_visible()
        except Exception:  # noqa: BLE001 - a read
            return False

    def cue(self) -> str | None:
        """The snippet's `data-cue`, or None while no cue has fired."""
        try:
            found = self.page.locator(GUIDE_SNIPPET)
            return found.first.get_attribute("data-cue") if found.count() else None
        except Exception:  # noqa: BLE001 - a read
            return None

    def controls(self) -> list[dict]:
        """Every button, link, field and label inside the sheet, with its words and its `aria-label`."""
        try:
            return self.page.evaluate(_CONTROLS_JS, self.sheet) or []
        except Exception:  # noqa: BLE001 - a read
            return []

    def skip_in_view(self) -> dict:
        """Skip's box inside the viewport, and `elementFromPoint` at its centre is Skip (or inside it)."""
        try:
            return self.page.evaluate(_SKIP_JS, GUIDE_SKIP)
        except Exception:  # noqa: BLE001 - a read
            return {"present": False, "visible": False, "enabled": False, "in_view": False, "hit": False}

    def served_cues(self) -> list[dict]:
        """`{web_base}/guide/welcome.cues.json`, as the site serves it."""
        response = self.page.context.request.get(f"{self.base}{WELCOME_CUES_PATH}", timeout=10_000)
        body = response.json() if response.ok else []
        return body if isinstance(body, list) else []

    # ------------------------------------------------------------------------------------------ the seam

    def seam(self) -> bool:
        """True where keel-web's test build put `window.__keelGuide` (absent from a production build)."""
        try:
            return bool(self.page.evaluate("(n) => !!window[n]", GUIDE_SEAM))
        except Exception:  # noqa: BLE001 - a read
            return False

    def seek(self, seconds: float) -> bool:
        """`__keelGuide.seek(seconds)`; False where there is no seam."""
        return bool(self.page.evaluate("([n, s]) => window[n] ? (window[n].seek(s), true) : false",
                                       [GUIDE_SEAM, seconds]))

    def cues_fired(self) -> list[str] | None:
        """`__keelGuide.cuesFired`, or None where there is no seam."""
        try:
            return self.page.evaluate("(n) => window[n] ? Array.from(window[n].cuesFired) : null", GUIDE_SEAM)
        except Exception:  # noqa: BLE001 - a read
            return None

    def hold_face(self) -> bool:
        """Pauses the face so the page's own clock cannot run past a seam walk (the seam drives the cues either way)."""
        try:
            return bool(self.page.evaluate("(sel) => { const v = document.querySelector(sel); "
                                           "if (!v) return false; v.pause(); return true; }", GUIDE_FACE))
        except Exception:  # noqa: BLE001 - a face that would not pause is recorded as False
            return False

    # ------------------------------------------------------------------------------------------- actions

    def _close(self, press: Callable[[], None]) -> dict:
        """Presses, waits for the sheet to go, and returns the `guide-seen` requests the press caused (method, body,
        status) and how long the sheet took to go (None when it never went)."""
        seen: list = []

        def keep(request) -> None:
            if request.method == "POST" and GUIDE_SEEN_PATH.search(request.url):
                seen.append(request)

        self.page.on("request", keep)
        try:
            started = time.monotonic()
            press()
            try:
                self.page.locator(self.sheet).first.wait_for(state="detached", timeout=5_000)
                gone_ms = round((time.monotonic() - started) * 1000)
            except Exception:  # noqa: BLE001 - recorded as never gone
                gone_ms = None
            if not seen:
                try:
                    self.page.wait_for_event("request", predicate=lambda r: r.method == "POST"
                                             and bool(GUIDE_SEEN_PATH.search(r.url)), timeout=GUIDE_SETTLE_MS)
                except Exception:  # noqa: BLE001 - none went out: the reading
                    pass
        finally:
            self.page.remove_listener("request", keep)
        return {"gone_ms": gone_ms, "requests": [_request_row(r) for r in seen]}

    def _press_skip(self) -> None:
        self.page.locator(GUIDE_SKIP).first.click()

    def skip(self) -> dict:
        """Presses Skip; returns `{door, gone_ms, requests}`."""
        with self._b.step("founder presses Skip on the guide's welcome") as h:
            out = {"door": "skip", **self._close(self._press_skip)}
            h.add_screenshot(self._b.screenshot("guide-skipped"))
        return out

    def escape(self) -> dict:
        """Presses Escape (keel-web 080 FR-2.6: Escape is Skip); returns `{door, gone_ms, requests}`."""
        with self._b.step("founder presses Escape on the guide's welcome") as h:
            out = {"door": "escape", **self._close(lambda: self.page.keyboard.press("Escape"))}
            h.add_screenshot(self._b.screenshot("guide-escaped"))
        return out

    def end(self, seconds: float) -> dict:
        """Seeks to the video's end through the seam (local only); the sheet closes by itself. `{door: end, ...}`."""
        # the clip's own length where the sheet's media says it (spec 154: the welcome grew past the 86 s of record, so a
        # seek to 86.5 s left it a few seconds short of its end and the sheet open)
        try:
            media = float(self.page.evaluate(
                "(sel) => { const v = document.querySelector(sel + ' video'); return v && isFinite(v.duration) ? "
                "v.duration : 0; }", self.sheet) or 0)
        except Exception:  # noqa: BLE001 - a read
            media = 0.0
        seconds = max(seconds, media + 0.5)
        with self._b.step(f"the welcome plays to its end ({seconds:.1f} s, through the seam)") as h:
            out = {"door": "end", **self._close(lambda: self.seek(seconds))}
            h.add_screenshot(self._b.screenshot("guide-ended"))
        return out

    def replay(self) -> dict:
        """*Play the welcome again*: `guide-replay` if it is visible, else the Feedback panel's trigger first (080
        judgement call 2), then `guide-replay`. Returns `{found, via, opened, requests}` -- the `guide-seen` requests the
        press and the opening caused."""
        with self._b.step("founder presses Play the welcome again") as h:
            target = self.page.locator(GUIDE_REPLAY).first
            via = "guide-replay"
            if not (self.page.locator(GUIDE_REPLAY).count() and target.is_visible()):
                trigger = self.page.locator(FEEDBACK_TRIGGER)
                if not trigger.count():
                    return {"found": False, "via": None, "opened": False, "requests": []}
                trigger.first.click()
                via = "the Feedback panel"
                try:
                    target.wait_for(state="visible", timeout=5_000)
                except Exception:  # noqa: BLE001 - not there: the reading
                    return {"found": False, "via": via, "opened": False, "requests": []}
            seen: list = []

            def keep(request) -> None:
                if request.method == "POST" and GUIDE_SEEN_PATH.search(request.url):
                    seen.append(request)

            self.page.on("request", keep)
            try:
                target.click()
                opened = self.present(timeout_s=10)
            finally:
                self.page.remove_listener("request", keep)
            h.add_screenshot(self._b.screenshot("guide-replayed"))
        return {"found": True, "via": via, "opened": opened, "requests": [_request_row(r) for r in seen]}

    def pass_by(self, wire: GuideWire, *, timeout_s: float = 5.0) -> dict:
        """Spec 054 FR-6, for every journey that does not judge the welcome: decided from the overview the page received
        (no wait when it says `welcomeSeen: true` or carries no `guide`), else the sheet waited for up to `timeout_s`
        and, if it comes, Skip pressed -- in one `note` step. Absence is not a failure."""
        deadline = time.monotonic() + timeout_s
        received = wire.received() if wire.wait_overview(timeout_s) else None
        overviews = wire.overviews()
        if overviews and (received is None or received.get("welcomeSeen") is True):
            return {"shown": False, "received": received}
        if not self.present(timeout_s=max(0.1, deadline - time.monotonic())):
            return {"shown": False, "received": received}
        with self.recorder.step("the guide's welcome opened over the project's first screen; this journey does not "
                                "judge it and passes it by with Skip (spec 054 FR-6)",
                                party="founder", kind="note") as h:
            drawn = self.clip()                     # spec 073 FR-4: the clip per scope, read before Skip
            out = {"shown": True, "received": received, **drawn, **self._close(self._press_skip)}
            h.request = {"received": received}
            h.response = out
        return out


# ------------------------------------------------------------- keel-web 086's teaching videos (spec 057)
#
# The report sheet, the openers, the pills and the band (keel-web `specs/086-guide-teaching/spec.md` FR-3 to FR-8),
# spelled once. **The test ids are this spec's reading of 086 as specified** (built in parallel): the report and the
# opener play in 080's `GuideSheet` under their own `testId`; a pill carries its clip's key in `data-clip` and the
# fresh dot as `data-fresh`; the band and its chapter chip have their own ids. tasks.md names any not yet in 086.

GUIDE_REPORT = "[data-testid='guide-report']"
GUIDE_OPENER = "[data-testid='guide-opener']"
#: keel-web 086 `GuidePill`: a pressable pill is `button.guide-pill` (its test id, if any, is per placement); the fresh
#: dot is `guide-pill-new`, named *new* (D45). The pill carries no clip key: it is known by its words.
GUIDE_PILL = "button.guide-pill"
GUIDE_PILL_NEW = "[data-testid='guide-pill-new']"
GUIDE_BAND = "[data-testid='guide-band']"
GUIDE_CHAPTER = "[data-testid='guide-chapter']"
#: keel-web 086 FR-1: every clip key with `present` and its duration; a placement whose clip is absent draws no pill.
GUIDE_MANIFEST_PATH = "/guide/manifest.json"
#: The calibration card's primary (the one `Corridor._primary` presses), read while an explainer band is open.
CALIB_PRIMARY = ".ccard__foot button.btn.primary"

_PILLS_JS = r"""(sel) => Array.from(document.querySelectorAll(sel)).filter(
    (el) => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length)).map((el) => ({
  clip: el.getAttribute('data-clip'), testid: el.getAttribute('data-testid'),
  words: (el.innerText || '').replace(/\s+/g, ' ').trim(), label: el.getAttribute('aria-label'),
  fresh: !!el.querySelector('[data-testid="guide-pill-new"], [aria-label="new" i]')}))"""


def _safe_eval(page: Page, js: str, arg: Any) -> list:
    try:
        return page.evaluate(js, arg) or []
    except Exception:  # noqa: BLE001 - a read on a page mid-navigation
        return []


def normal_manifest(body: Any) -> dict:
    """keel-web 086's `manifest.json` as `{key: {present, duration}}`, whatever its outer shape: a map of key to entry,
    the same under `clips`, or a list of entries carrying `key`. Anything else (a web before 086, a 404) is `{}` --
    every clip absent."""
    if isinstance(body, dict) and isinstance(body.get("clips"), (dict, list)):
        body = body["clips"]
    rows = body.items() if isinstance(body, dict) else (
        ((r.get("key"), r) for r in body if isinstance(r, dict)) if isinstance(body, list) else ())
    out = {}
    for key, row in rows:
        if isinstance(key, str) and isinstance(row, dict):
            out[key] = {"present": row.get("present") is True, "duration": row.get("duration")}
    return out


class GuideTeaching:
    """keel-web 086's teaching videos (spec 057): the served manifest and captions, the pills on a page, the band a pill
    opens (its chapter chip, its face, its snippet's words), and the calibration primary under an open band. Acts and
    reads; asserts nothing -- `evals/corpus_scenario` judges, `evals/guide_marks.py` scores."""

    def __init__(self, page: Page, recorder: Recorder, base_url: str = ""):
        self.page = page
        self.base = (base_url or "").rstrip("/")
        self._b = _BrowserStep(recorder, page, "founder")
        self._manifest: dict | None = None

    # ------------------------------------------------------------------------------------------ served

    def _get(self, path: str):
        try:
            return self.page.context.request.get(f"{self.base}{path}", timeout=10_000)
        except Exception:  # noqa: BLE001 - not served: the reading
            return None

    def manifest(self) -> dict:
        """`/guide/manifest.json` as the web serves it, normalised (`normal_manifest`); read once per object."""
        if self._manifest is None:
            response = self._get(GUIDE_MANIFEST_PATH)
            try:
                body = response.json() if response is not None and response.ok else None
            except Exception:  # noqa: BLE001 - not JSON (a SPA fallback page)
                body = None
            self._manifest = normal_manifest(body)
        return self._manifest

    def present(self, key: str) -> bool:
        return (self.manifest().get(key) or {}).get("present") is True

    def vtt(self, key: str) -> str | None:
        """`/guide/{key}.vtt` as served, or None (absent, or the SPA's HTML fallback)."""
        response = self._get(f"/guide/{key}.vtt")
        if response is None or not response.ok:
            return None
        text = response.text()
        return text if text.lstrip().startswith("WEBVTT") else None

    # -------------------------------------------------------------------------------------------- reads

    def pills(self) -> list[dict]:
        """Every visible pill: its clip (`data-clip`), words, label and fresh dot."""
        try:
            return self.page.evaluate(_PILLS_JS, GUIDE_PILL) or []
        except Exception:  # noqa: BLE001 - a read
            return []

    def band(self) -> dict:
        """The open band: present, its chapter chip's words, its face's source, its snippet's words."""
        band = self.page.locator(GUIDE_BAND)
        if not band.count():
            return {"present": False}
        face = band.first.locator(GUIDE_FACE)
        src = None
        if face.count():
            try:
                src = face.first.evaluate("(v) => v.currentSrc || v.src || ''")
            except Exception:  # noqa: BLE001 - a read
                src = None
        return {"present": True, "chip": _tc(band.first.locator(GUIDE_CHAPTER)), "src": src,
                "snippet": _tc(band.first.locator(GUIDE_SNIPPET))}

    def fields(self) -> int:
        """The question's visible answer fields (inputs, boxes, lists, radios) -- 086 FR-5 hides them under a band."""
        try:
            return int(self.page.evaluate(
                "() => Array.from(document.querySelectorAll('.ccard input, .ccard textarea, .ccard select, "
                ".ccard [role=radio]')).filter((el) => !!(el.offsetWidth || el.offsetHeight "
                "|| el.getClientRects().length)).length"))
        except Exception:  # noqa: BLE001 - a read
            return -1

    def primary_disabled(self) -> bool | None:
        primary = self.page.locator(CALIB_PRIMARY)
        if not primary.count():
            return None
        try:
            return bool(primary.first.evaluate("(b) => b.disabled || b.getAttribute('aria-disabled') === 'true'"))
        except Exception:  # noqa: BLE001 - a read
            return None

    # ------------------------------------------------------------------------------------------ actions

    def _posts_during(self, act: Callable[[], Any], settle_ms: int = GUIDE_SETTLE_MS) -> list[dict]:
        seen: list = []

        def keep(request) -> None:
            if request.method == "POST" and GUIDE_SEEN_PATH.search(request.url):
                seen.append(request)

        self.page.on("request", keep)
        try:
            act()
            if not seen:
                try:
                    self.page.wait_for_event("request", predicate=lambda r: r.method == "POST"
                                             and bool(GUIDE_SEEN_PATH.search(r.url)), timeout=settle_ms)
                except Exception:  # noqa: BLE001 - none went out
                    pass
        finally:
            self.page.remove_listener("request", keep)
        return [_request_row(r) for r in seen]

    def open_pill(self, pill_id: str) -> dict:
        """Presses keel-web 086's pill `guide-pill-{pill_id}` (`report-read`, `report-fails`, `stage`, `explain`);
        `{opened, band}`."""
        clip = pill_id
        with self._b.step(f"founder presses the guide pill {pill_id}") as h:
            pills = self.page.locator(f"{GUIDE_PILL}[data-testid='guide-pill-{pill_id}']")
            if not pills.count():
                return {"opened": False, "band": {"present": False}}
            pills.first.click()
            try:
                self.page.locator(GUIDE_BAND).first.wait_for(state="visible", timeout=5_000)
            except Exception:  # noqa: BLE001 - recorded
                pass
            band = self.band()
            h.add_screenshot(self._b.screenshot(f"guide-band-{clip or 'pill'}"))
        return {"opened": band["present"], "band": band}

    def _gone(self) -> bool:
        try:
            self.page.locator(GUIDE_BAND).first.wait_for(state="detached", timeout=5_000)
            return True
        except Exception:  # noqa: BLE001 - recorded
            return False

    def band_skip(self) -> dict:
        """Skip inside the band; `{closed, requests}` (the `guide-seen` posts the press caused)."""
        out: dict = {}

        def press() -> None:
            self.page.locator(f"{GUIDE_BAND} {GUIDE_SKIP}").first.click()
            out["closed"] = self._gone()

        requests = self._posts_during(press)
        return {"closed": bool(out.get("closed")), "requests": requests}

    def seek(self, seconds: float) -> bool:
        return bool(self.page.evaluate("([n, s]) => window[n] ? (window[n].seek(s), true) : false",
                                       [GUIDE_SEAM, seconds]))

    def seam(self) -> bool:
        try:
            return bool(self.page.evaluate("(n) => !!window[n]", GUIDE_SEAM))
        except Exception:  # noqa: BLE001 - a read
            return False

    def band_end(self, seconds: float) -> dict:
        """Seeks the band's current clip to `seconds` (its end) through the seam; `{closed, requests}`."""
        out: dict = {}

        def end() -> None:
            self.seek(seconds)
            out["closed"] = self._gone()

        requests = self._posts_during(end)
        return {"closed": bool(out.get("closed")), "requests": requests}

    def wait_chip(self, words: str, *, timeout_s: float = 3.0) -> str:
        """Waits (bounded) for the chip to carry `words`; returns what it carries."""
        try:
            self.page.locator(GUIDE_CHAPTER, has_text=words).first.wait_for(state="visible",
                                                                            timeout=timeout_s * 1000)
        except Exception:  # noqa: BLE001 - read whatever is drawn
            pass
        return _tc(self.page.locator(GUIDE_CHAPTER))


# ------------------------------------------------- spec 057: passing 086's opener and report sheets by

#: keel-web 086 FR-8: each founder stage's opener clip; `stageOfPath`'s reading of the address (086 `ProjectShell`).
OPENER_CLIPS = {"PROBLEM": "opener-the-problem", "SOLUTION": "opener-your-solution",
                "COMMERCIAL": "opener-will-they-pay"}
_STAGE_OF_PATH = {"problem": "PROBLEM", "solution": "SOLUTION", "persona": "COMMERCIAL", "commercial": "COMMERCIAL"}
_PROJECT_OF_URL = re.compile(r"/p/([^/?#]+)")
#: One served manifest per web base for the run (the pass-by reads it on every stage and report open).
_MANIFESTS: dict = {}


def _due_guide(page: Page, base: str) -> dict | None:
    """The project's `Overview.guide` off the page's own origin (keel-web proxies `/v2`), or None."""
    found = _PROJECT_OF_URL.search(page.url or "")
    if not found:
        return None
    try:
        response = page.context.request.get(f"{base}/v2/projects/{found.group(1)}/overview", timeout=10_000)
        guide = (response.json() or {}).get("guide") if response.ok else None
    except Exception:  # noqa: BLE001 - not readable: nothing is due
        return None
    return guide if isinstance(guide, dict) else None


def pass_teaching_sheet(page: Page, recorder: Recorder, base: str, kind: str, stage: str | None = None, *,
                        timeout_s: float = 10.0) -> dict:
    """The coordinator's pass-by for spec 057: every journey that does not judge keel-web 086's teaching sheets (all
    but S-005's measured founder journey) skips them as `MarketStep.start` skips the welcome. `kind` is `"opener"`
    (with the founder `stage`, or the one the address names) or `"report"`. Decided without a wait from the served
    manifest and the project's `guide` (contract 22): a sheet already up is skipped; one that is due (clip present,
    the stage not in `openersSeen` / `reportSeen` false) is waited for up to `timeout_s` and skipped in one `note`
    step; nothing due, no wait. Absence is never a failure."""
    base = (base or "").rstrip("/")
    if kind == "opener" and stage is None:
        part = re.search(r"/define/([a-z]+)", page.url or "")
        stage = _STAGE_OF_PATH.get(part.group(1)) if part else None
    if kind == "opener" and stage not in OPENER_CLIPS:
        return {"shown": False, "why": "not a founder stage"}
    selector, clip = (GUIDE_REPORT, "report-read") if kind == "report" else (GUIDE_OPENER, OPENER_CLIPS[stage])
    sheet = GuideWelcome(page, recorder, base, sheet=selector)
    if not sheet.count():
        if base not in _MANIFESTS:
            _MANIFESTS[base] = GuideTeaching(page, recorder, base).manifest()
        if not (_MANIFESTS[base].get(clip) or {}).get("present"):
            return {"shown": False, "why": f"{clip} absent from the manifest"}
        guide = _due_guide(page, base)
        if guide is None or "reportSeen" not in guide:
            return {"shown": False, "why": "no contract-22 guide"}
        due = guide.get("reportSeen") is False if kind == "report" else stage not in (guide.get("openersSeen") or [])
        if not due or not sheet.present(timeout_s=timeout_s):
            return {"shown": False, "due": due}
    with recorder.step(f"keel-web 086's {kind} sheet{f' ({stage})' if stage else ''} opened; this journey does not "
                       "judge it and passes it by with Skip (spec 057)", party="founder", kind="note") as h:
        out = {"shown": True, "kind": kind, "stage": stage, **sheet._close(sheet._press_skip)}
        h.request = {"kind": kind, "stage": stage}
        h.response = out
    return out


# --------------------------------------------------------------------------------------- Corridor

#: Spec 073 FR-1 (keel-web 113 FR-1): every state the context step's root names from the moment it is installed, one
#: row a state as it is entered (`data-context-state`), with what that state draws -- the wait's status line, counter,
#: phase bar and truth card, and no field or Save; the card's sentence, its two buttons and no box; the form's four
#: boxes and Save. A MutationObserver, so a wait that lasts one render is still seen; a state's booleans and counts are
#: merged over its whole stay (the counter mounts with the block) and its words are the last it drew (the card's first
#: render reads *Save and continue* until its occasion field is pre-filled, then *Yes, that's it*).
#: Spec 097 (keel-web 141): installed on 1 of 2, before *Continue*, so the one form row spans both screens (the client
#: route keeps the document and the root) -- its four boxes 1 of 2's, its Save 2 of 2's, and `fields_screen` /
#: `window_screen` say both were drawn.
_CONTEXT_STATES_JS = """() => {
  const words = (el) => el ? (el.textContent || '').replace(/\\s+/g, ' ').trim() : null;
  const read = () => {
    const root = document.querySelector('[data-testid=context-step]');
    if (!root) return null;
    const state = root.getAttribute('data-context-state');
    const out = {state};
    if (state === 'wait') {
      const block = root.querySelector('.waitco-block');
      out.status = words(block && block.querySelector('p.cnote[role=status]'));
      out.elapsed = !!root.querySelector('.waitco .waitco__elapsed');
      out.phasebar = !!root.querySelector('.waitco .phasebar');
      out.truth = !!root.querySelector('.waitco .truth');
      out.fields = root.querySelectorAll('.cfield').length;
      out.save = root.querySelectorAll('[data-testid=context-save]').length;
    } else if (state === 'card') {
      const card = root.querySelector('.understands');
      out.big = words(card && card.querySelector('.understands__big'));
      out.yes = words(card && card.querySelector('.actions .btn.primary'));
      out.edit = words(card && card.querySelector('.actions .btn:not(.primary)'));
      out.boxes = root.querySelectorAll('textarea.cfield__input').length;
    } else {
      out.boxes = root.querySelectorAll('textarea.cfield__input').length;
      out.save = root.querySelectorAll('[data-testid=context-save]').length;
      // spec 097 (keel-web 141): the form's two screens -- merged over the stay, so 1 of 2's four boxes and 2 of 2's
      // Save are one form row; money alone names no screen and draws both on one
      const screen = root.getAttribute('data-context-screen');
      out.fields_screen = screen === 'fields';
      out.window_screen = screen === 'window';
    }
    return out;
  };
  const seen = window.__keelContextStates = [];
  const keep = () => {
    const r = read();
    if (!r) return;
    const last = seen[seen.length - 1];
    if (!last || last.state !== r.state) { seen.push(r); return; }
    for (const [k, v] of Object.entries(r)) {
      if (typeof v === 'boolean') last[k] = last[k] || v;
      else if (typeof v === 'number') last[k] = Math.max(last[k] || 0, v);
      else if (v) last[k] = v;                // words: the state's settled ones (an effect fills the card's field)
    }
  };
  window.__keelContextKeep = keep;
  if (window.__keelContextObserver) window.__keelContextObserver.disconnect();
  window.__keelContextObserver = new MutationObserver(keep);
  window.__keelContextObserver.observe(document.body, {subtree: true, childList: true, characterData: true,
                                                       attributes: true});
  keep();
  return seen.length;
}"""
_CONTEXT_STATES_READ_JS = """() => {
  if (window.__keelContextKeep) window.__keelContextKeep();
  if (window.__keelContextObserver) window.__keelContextObserver.disconnect();
  return window.__keelContextStates || [];
}"""

#: Spec 067 FR-5: how often the context card's wait looks at the CONTEXT_INTERPRET job (ms).
CONTEXT_POLL_MS = 5_000
#: Spec 140 FR-3: the primary's wait for the next address -- the seed's budget (`60 s * patience`, 660 s on a back-test),
#: looked at every `SAVE_POLL_MS`; past `SLOW_SAVE_S` the Save's seconds are noted; the writes it started settle for at
#: most `SAVE_SETTLE_S` after the address moved.
SAVE_BUDGET_S = 60
SAVE_POLL_MS = 2_000
SLOW_SAVE_S = 10
SAVE_SETTLE_S = 10
#: Spec 155 FR-1 (keel-web 083 FR-1, `StepWaiting`): the line keel-web draws under a corridor primary while a step is
#: open or the screen is behind the overview -- keel-web `CORRIDOR_WAITING`, copied exactly -- read by its text, as drawn.
GATE_LINE = "Keel is finishing the previous step…"
#: Spec 155 FR-1: how often the gate is looked at while it is drawn -- the page's own cadence (keel-web
#: `OVERVIEW_QUESTIONS_POLL_MS`, the overview poll that lifts the gate).
GATE_POLL_MS = 3_000
#: Spec 155 FR-1: a primary disabled with no gate line under it is a screen waiting for input the walk did not give --
#: today's 30 s (each press site's own where it had another), looked at every `PRIMARY_POLL_MS`, then today's failure.
PRIMARY_ENABLED_MS = 30_000
PRIMARY_POLL_MS = 250
#: keel-web 191 FR-1: how long `l1()` waits for each of the lock screen's late parts (the problem box, the plan's rows),
#: which load after the frame on their own reads; spec 155 FR-5 shoots the screen after these waits.
LOCK_PARTS_WAIT_MS = 15_000


class Corridor:
    """The founder's corridor screens. One instance per founder page.

    `patience` scales the waits that wait on a **model** -- a card landing, questions or a list being
    written -- and nothing else: 1 on the scripted journeys, where the scripted executor answers in
    well under a second, more on S-012, where a host's model writes each one."""

    def __init__(self, page: Page, recorder: Recorder, base_url: str, *, patience: float = 1.0):
        self.page = page
        self.base = base_url.rstrip("/")
        self.patience = patience
        self._b = _BrowserStep(recorder, page, "founder")
        self.conflicts = []
        #: Spec 140 FR-3: every primary press that took past `SLOW_SAVE_S` to move the page (screen, label, seconds).
        self.slow_saves = []
        #: Spec 155 FR-2: every wait on keel-web's gate before a primary press that ran past `SLOW_SAVE_S` (screen,
        #: label, seconds, budget_s) -- evidence beside `slow_saves`, never a stop.
        self.gate_waits = []
        self.saves = []
        #: Spec 073 FR-1: each context Save's states as the step's root named them (`_CONTEXT_STATES_JS`).
        self.context_states = []
        self.resent = []
        #: Spec 071: whether the context step drew the recall window (none on money alone, keel-web 109 FR-3).
        self.window_drawn = None
        #: Spec 097 (keel-web 141): what 2 of 2 drew before the pick (nothing pre-filled) and how the window was picked;
        #: None on money alone's one screen.
        self.window_page = None
        #: Spec 062 FR-3: the back-test's camera, called with a slug on every founder screen as it is about to be
        #: answered (`evals/backtest.Camera`); None on every other journey, where `_shot` does nothing.
        self.camera = None

    def _shot(self, slug: str) -> None:
        if self.camera is not None:
            self.camera(slug)

    def _reshot(self, slug: str) -> None:
        """Spec 134 FR-3: the screen `slug` shot again as the founder left it (after their edit), where the camera can
        (`evals/backtest.Camera.after_edit`, reached through the bound `camera`); nothing otherwise."""
        owner = getattr(self.camera, "__self__", None)
        if owner is not None and hasattr(owner, "after_edit"):
            owner.after_edit(slug)

    def _evidence(self, slug: str, why: str) -> None:
        """Spec 144 FR-1: the page as it stood when the review's hold ran past its cap -- kept apart from the founder's
        screens (`evals/backtest.Camera.evidence`, spec 119 FR-8: a waiting state, never scored); nothing elsewhere."""
        owner = getattr(self.camera, "__self__", None)
        if owner is not None and hasattr(owner, "evidence"):
            owner.evidence(slug, why)

    # ------------------------------------------------------------------------ every screen's frame

    def frame(self) -> dict:
        """What frames the screen on display (keel-web 063 FR-003, FR-009): the kicker, *Problem · k of n*
        and its dots (how many, which one is now), the side nav's lock, and (spec 054 FR-2 e) how many welcome
        sheets cover it -- 0 on every frame after the welcome was seen."""
        dots = self.page.locator(".calib__progress .calib__dots i")
        classes = [dots.nth(i).get_attribute("class") or "" for i in range(dots.count())]
        nav = self.page.locator(f"nav[aria-label='{NAV_LOCKED_LABEL}']")
        return {"kicker": _first_text(self.page, ".corridor__kicker"),
                "progress": _first_text(self.page, ".calib__progress > span"),
                "dots": len(classes),
                "now": next((i + 1 for i, c in enumerate(classes) if "now" in c.split()), None),
                "done": sum(1 for c in classes if "done" in c.split()),
                "nav_locked": nav.count() > 0 and NAV_LOCK_LINE in _first_text(self.page, ".side-nav__lockline"),
                "nav_links": self.page.locator("nav.side-nav a").count(),
                "welcome": self.page.locator(GUIDE_WELCOME).count(),
                # spec 057 G10 / G11: the pills under the question (each clip's key) and the opener sheets over it
                "pills": _safe_eval(self.page, _PILLS_JS, GUIDE_PILL),
                "openers": self.page.locator(GUIDE_OPENER).count()}

    def _primary(self):
        return self.page.locator(".ccard__foot button.btn.primary").first

    #: Every write a corridor screen's primary refused 409 CONCURRENCY and pressed again (runs/DRIFT.md #80).
    conflicts: list

    def _gate_drawn(self) -> bool:
        """Spec 155 FR-1: whether the screen draws keel-web's gate line (`GATE_LINE`) -- read by its text, as drawn."""
        try:
            return bool(self.page.evaluate("(line) => ((document.body && document.body.innerText) || '').includes(line)",
                                           GATE_LINE))
        except Exception:  # noqa: BLE001 - a page between two documents draws nothing yet; the next look decides
            return False

    @staticmethod
    def _enabled(button) -> bool:
        """The button drawn and not disabled, re-read through its locator each time (a screen re-keyed by the gate's
        re-read draws a new element)."""
        try:
            return bool(button.count()) and not button.first.is_disabled(timeout=PRIMARY_POLL_MS)
        except Exception:  # noqa: BLE001 - detached between the count and the read: not yet
            return False

    def _wait_for_the_gate(self, label: str | None = None, button=None, *, timeout_ms: float | None = None,
                           enabled: bool = True) -> float:
        """Spec 155 FR-1: the wait before every press of a corridor primary, as the founder waits.

        While the screen draws keel-web's gate line (`GATE_LINE`, keel-web 083 FR-1) the walk waits, looking every
        `GATE_POLL_MS` (the page's own cadence), up to the walk's step budget (`SAVE_BUDGET_S * patience`, 660 s on a
        back-test); then (`enabled`) for the primary to be enabled. A primary disabled WITHOUT the line is not the gate:
        it is a screen waiting for input the walk did not give, and keeps today's limit (`timeout_ms`, else
        `PRIMARY_ENABLED_MS`) and today's failure, a Playwright timeout naming the press. `enabled=False` waits out the
        line alone (before a pick a re-keyed screen would drop). FR-2: past `SLOW_SAVE_S` the seconds waited are noted
        in the transcript and kept in `gate_waits`; past the budget `GateStillDrawn` names the screen and the line.
        Returns the seconds waited on the line."""
        button = button if button is not None else self._primary()
        label = label if label is not None else _safe_text(lambda: button.first.inner_text()).strip()
        plain_ms = PRIMARY_ENABLED_MS if timeout_ms is None else timeout_ms
        budget_s = SAVE_BUDGET_S * self.patience
        screen = self.page.url
        gated_s = 0.0
        plain_from = time.monotonic()
        while True:
            if self._gate_drawn():
                seen = time.monotonic()
                while self._gate_drawn():
                    if gated_s + (time.monotonic() - seen) > budget_s:
                        gated_s += time.monotonic() - seen
                        self._gate_row(screen, label, gated_s, budget_s)
                        raise GateStillDrawn(
                            f"the founder's {label!r} on {self.page.url}: *{GATE_LINE}* still drawn after "
                            f"{gated_s:.0f} s (keel-web 083's gate, waited up to the step budget {budget_s:.0f} s) "
                            "-- the walk stops here")
                    self.page.wait_for_timeout(GATE_POLL_MS)
                gated_s += time.monotonic() - seen
                plain_from = time.monotonic()
                continue
            if not enabled or self._enabled(button):
                break
            if (time.monotonic() - plain_from) * 1000 >= plain_ms:
                raise PlaywrightTimeoutError(
                    f"Timeout {plain_ms:.0f}ms exceeded: the founder's {label!r} stayed disabled with no *{GATE_LINE}* "
                    f"under it -- the screen waits for input the walk did not give ({self.page.url})")
            self.page.wait_for_timeout(PRIMARY_POLL_MS)
        if gated_s > SLOW_SAVE_S:
            self._gate_row(screen, label, gated_s, budget_s)
        return gated_s

    def _gate_row(self, screen: str, label: str | None, seconds: float, budget_s: float) -> None:
        """Spec 155 FR-2: one gate wait kept (`gate_waits`) and noted in the transcript."""
        self.__dict__.setdefault("gate_waits", []).append(
            {"screen": screen, "label": label, "seconds": round(seconds, 1), "budget_s": round(budget_s)})
        self._b.recorder.note(f"founder's {label} waited {seconds:.0f} s on *{GATE_LINE}* before the press (past "
                              f"{SLOW_SAVE_S} s: keel-web's gate, waited up to {budget_s:.0f} s) -- {screen}",
                              party="founder")

    def _press_primary(self, expected_label: str | None = None) -> str:
        """Presses the card's primary and waits for the next address; returns the label it carried.

        runs/DRIFT.md #80: a write the page posts at a revision the server has moved past is answered 409
        CONCURRENCY and the screen says nothing -- the founder presses again once the page's 3-second poll
        has the new revision. So does this, once, and keeps the refusal in `conflicts` for the leg to name.

        Spec 140 FR-3: the wait for the next address is the walk's step budget -- `SAVE_BUDGET_S * patience`, the seed's
        (660 s on a back-test) -- never a fixed 10 s: a Save the writer answers with a refuse-and-repair turn (17-expanse's
        idea Save, ~17 s) is waited out. The press is done when the address has moved and the writes it started have
        settled. Past `SLOW_SAVE_S` the seconds it took are noted in the transcript and kept in `slow_saves`, so a slow
        writer shows in the record without stopping the walk."""
        primary = self._primary()
        primary.wait_for(state="visible", timeout=20_000)
        label = _safe_text(lambda: primary.inner_text()).strip()
        if expected_label is not None and label != expected_label:
            raise AssertionError(f"the primary reads {label!r}, not {expected_label!r}")
        before = self.page.url
        refused: list = []
        pending: set = set()
        budget_s = SAVE_BUDGET_S * self.patience

        def writes(request) -> bool:
            return request.method in ("PUT", "POST", "PATCH", "DELETE") and "/v2/" in request.url

        def on_request(request) -> None:
            if writes(request):
                pending.add(request)

        def on_done(request) -> None:
            pending.discard(request)

        def on_response(response) -> None:
            if response.status == 409 and response.request.method in ("PUT", "POST") \
                    and "/v2/projects/" in response.url:
                refused.append({"url": response.url, "method": response.request.method})

        self.page.on("request", on_request)
        self.page.on("requestfinished", on_done)
        self.page.on("requestfailed", on_done)
        self.page.on("response", on_response)
        try:
            self._wait_for_the_gate(label, primary)                   # spec 155 FR-1: as the founder waits
            started = time.monotonic()
            primary.click()
            pressed_again = False
            while True:
                left_ms = budget_s * 1000 - (time.monotonic() - started) * 1000
                try:
                    self.page.wait_for_function("(u) => window.location.href !== u", arg=before,
                                                timeout=max(1.0, min(left_ms, SAVE_POLL_MS)))
                    break
                except Exception:  # noqa: BLE001 - the budget, or a refused write's second press, decides
                    if refused and not pressed_again:
                        pressed_again = True
                        self.page.wait_for_timeout(4_000)
                        self._wait_for_the_gate(label)                # spec 155 FR-1: before the second press too
                        self._primary().click()
                        self.conflicts.append({"screen": before, "refused": refused, "label": label})
                        continue
                    if left_ms <= SAVE_POLL_MS:
                        raise
            # the address moved: the writes the press started settle (bounded by what is left of the budget)
            settle = time.monotonic() + max(0.0, min(SAVE_SETTLE_S, budget_s - (time.monotonic() - started)))
            while pending and time.monotonic() < settle:
                self.page.wait_for_timeout(200)
            took = time.monotonic() - started
        finally:
            for event, handler in (("request", on_request), ("requestfinished", on_done), ("requestfailed", on_done),
                                   ("response", on_response)):
                self.page.remove_listener(event, handler)
        if took > SLOW_SAVE_S:
            slow = self.__dict__.setdefault("slow_saves", [])
            slow.append({"screen": before, "label": label, "seconds": round(took, 1), "budget_s": round(budget_s)})
            self._b.recorder.note(f"founder's {label} took {took:.0f} s to move the page (past {SLOW_SAVE_S} s: a slow "
                                  f"writer, waited up to {budget_s:.0f} s) -- {before}", party="founder")
        return label

    # ------------------------------------------------------------------------ step 1: context

    def context(self, project_id: str, fields: dict, window: dict, *,
                on_wait: Callable[[str | None], None] | None = None) -> str:
        """Types the four fields and the window, saves, and waits for the *Keel understands* card.
        Returns the card's sentence as drawn.

        Spec 097 (keel-web 141 FR-1): where a gate is served (`window` given) step 1 is two screens -- the four fields on
        1 of 2, *Continue* (`context-continue`, nothing sent), then 2 of 2 at `define/context/window`
        (`context-window-page`): its text and a shot (`context-window`), the entry's window picked with nothing
        pre-filled (`window_pick`: the chip that names it, else the count and the unit), and *Save and continue*
        (`context-save`). Money alone (`window` None) is one screen and its *Save and continue*, as before.
        `window_drawn` is whether the step drew the recall window: 1 of 2's *Continue* (a pre-141 page: the window on the
        form).

        Spec 067 FR-5 (keel-cloud 128 FR-15): while the card is awaited, `on_wait(interaction_id)` is called every few
        seconds -- the CONTEXT_INTERPRET interaction the Save started, read off its response -- so the journey can see
        a `NEEDS_INPUT` the page draws no screen for (keel-web 106 FR-7 is unbuilt) and answer it, or stop, instead of
        waiting out the card's 660 s."""
        with self._b.step("founder fills the context step: who, what, when and which people, "
                          + (f"Continue, then the recall window on its own page ({window['count']} {window['unit']}) "
                             "and Save" if window is not None
                             else "and Save on its one screen -- no recall window (money alone)")) as h:
            self.page.goto(f"{self.base}/p/{project_id}/define/context", wait_until="load")
            self.page.locator("#context-actor").wait_for(state="visible", timeout=20_000)
            self._shot("context")
            for key in ("actor", "job", "circumstance", "segment"):
                self.page.locator(f"#context-{key}").fill(fields[key])
            two_screens = self.page.get_by_test_id(CONTEXT_CONTINUE_TESTID).count() > 0
            # spec 071 / 097: money alone draws no recall window -- no Continue, no window field (keel-web 109 FR-3)
            self.window_drawn = two_screens or self.page.locator("input.cwindow__count").count() > 0
            h.add_screenshot(self._b.screenshot("context-filled"))
            self.page.evaluate(_CONTEXT_STATES_JS)
            if two_screens and window is None:
                # a window page on a study that serves no gate: nothing can be saved without a window -- recorded
                h.capture_text("stage_screen", _screen_text(self.page, ".ccard"))
                self.saves.append({"method": "PUT", "path": None, "status": None,
                                   "error": "1 of 2 drew Continue to a recall window on a study with no gate"})
                return ""
            if two_screens:
                self.window_page = self._context_window_page(window, h)
            elif window is not None and self.window_drawn:
                # before keel-web 141: the window is the form's fifth control, on the one screen
                self.page.locator("input.cwindow__count").fill(str(window["count"]))
                self.page.locator("select.cwindow__unit").select_option(window["unit"])
            saved = self._save_context()
            self.saves.append(saved)
            if isinstance(saved.get("status"), int) and saved["status"] >= 400:
                # A refused Save never brings the card (and the screen has no second press): the leg reads
                # `saves` and names what refused it rather than a minute's timeout (spec 054 FR-2 d).
                h.capture_text("stage_screen", _screen_text(self.page, ".ccard"))
                return ""
            card = self.page.locator(".understands").first
            if on_wait is None:
                card.wait_for(state="visible", timeout=60_000 * self.patience)
            else:
                deadline = time.monotonic() + 60 * self.patience
                while True:
                    try:
                        card.wait_for(state="visible", timeout=CONTEXT_POLL_MS)
                        break
                    except Exception:  # noqa: BLE001 - Playwright's timeout: look at the job, then wait again
                        if time.monotonic() > deadline:
                            raise
                        on_wait(saved.get("interaction_id"))
            self.context_states.append(self.page.evaluate(_CONTEXT_STATES_READ_JS))
            h.capture_text("stage_screen", _screen_text(self.page, ".ccard"))
            h.add_screenshot(self._b.screenshot("context-card"))
            self._shot("context-card")
            return _first_text(self.page, ".understands__big")

    def _context_window_page(self, window: dict, h) -> dict:
        """Spec 097 FR-1 (keel-web 141): *Continue* on 1 of 2, then 2 of 2 -- the recall window's own page, read as drawn
        (the counter, its question, the chips and any pressed, the count and the unit: nothing pre-filled), shot, and
        the entry's window picked: the chip whose words are the window's (keel-web `RECALL_WINDOW_WORDS`), else the
        count typed and the unit chosen. What the pick left in the count and the unit is read back."""
        self._wait_for_the_gate(None, self.page.get_by_test_id(CONTEXT_CONTINUE_TESTID))   # spec 155 FR-1
        self.page.get_by_test_id(CONTEXT_CONTINUE_TESTID).first.click()
        _wait_url(self.page, CONTEXT_WINDOW_PATH)
        screen = self.page.locator(CONTEXT_WINDOW_PAGE).first
        screen.wait_for(state="visible", timeout=10_000)
        self._shot("context-window")
        drawn = self._window_controls()
        drawn.update({"screen": self.page.locator(CONTEXT_STEP).first.get_attribute("data-context-screen"),
                      "counter": _tc(self.page.get_by_test_id("context-counter")) or None,
                      "question": _tc(screen.locator("#context-window-label")) or None,
                      "back": _tc(self.page.get_by_test_id("context-back")) or None})
        from harness.vectors_script import Window, window_words   # noqa: PLC0415 - the card's own words, mirrored
        words = window_words(Window(count=int(window["count"]), unit=str(window["unit"])))
        chips = self.page.locator("button.cwindow__chip")
        chip = next((chips.nth(i) for i in range(chips.count()) if _tc(chips.nth(i)) == words), None)
        if chip is not None:
            chip.click()
        else:
            self.page.locator("input.cwindow__count").fill(str(window["count"]))
            self.page.locator("select.cwindow__unit").select_option(window["unit"])
        picked = self._window_controls()
        h.capture_text("context_window", _screen_text(self.page, ".ccard"))
        h.add_screenshot(self._b.screenshot("context-window"))
        return {"drawn": drawn, "via": "chip" if chip is not None else "count and unit", "words": words,
                "picked": picked}

    def _window_controls(self) -> dict:
        """The recall window's controls as they stand: the count's text, the unit's value (`""` while *Choose*), the
        chips' words and the ones pressed."""
        count = self.page.locator("input.cwindow__count")
        unit = self.page.locator("select.cwindow__unit")
        chips = self.page.locator("button.cwindow__chip")
        words = [_tc(chips.nth(i)) for i in range(chips.count())]
        return {"count": _value(count.first) if count.count() else None,
                "unit": _value(unit.first) if unit.count() else None,
                "chips": words,
                "pressed": [w for i, w in enumerate(words) if chips.nth(i).get_attribute("aria-pressed") == "true"]}

    #: Every context Save's answer as the page received it (`PUT /v2/projects/{id}/context`): method, path, status.
    saves: list

    def _save_context(self) -> dict:
        # spec 097 FR-2: on a gate's walk this is 2 of 2's *Save and continue* (`context-save`), the only one drawn
        try:
            self._wait_for_the_gate(CONTEXT_SAVE, _button(self.page, CONTEXT_SAVE))   # spec 155 FR-1
            with self.page.expect_response(lambda r: r.request.method == "PUT"
                                           and r.url.split("?")[0].endswith("/context"), timeout=20_000) as got:
                _button(self.page, CONTEXT_SAVE).click()
            response = got.value
            body = _json_body(response)
            try:
                sent = response.request.post_data_json
            except Exception:  # noqa: BLE001 - a body the page did not send as JSON is recorded as none
                sent = None
            return {"method": "PUT", "path": response.url.split("?")[0], "status": response.status,
                    "body": body if response.status >= 400 else None,
                    # spec 068 FR-5 (contract 36, keel-cloud 129 FR-11): the fields the page sent -- the four, the
                    # window and, once the founder's occasion field holds one, `occasion`
                    "sent": sent if isinstance(sent, dict) else None,
                    "occasion": sent.get("occasion") if isinstance(sent, dict) else None,
                    # spec 067 FR-5: the CONTEXT_INTERPRET interaction this Save started (`InteractionView`)
                    "interaction_id": (body or {}).get("interaction_id") if response.status < 400
                    and isinstance(body, dict) else None}
        except GateStillDrawn:
            raise                                       # spec 155 FR-2: the gate past the budget stops the walk by name
        except Exception as missing:  # noqa: BLE001 - recorded: no Save reached the wire
            return {"method": "PUT", "path": None, "status": None, "error": repr(missing)}

    def context_occasion(self) -> dict:
        """keel-web 106 FR-1 (contract 36, keel-cloud 129 FR-11; spec 068 FR-4): the context card's *occasion*, pre-filled
        with the noun Keel found in its read-back (`occasion.noun`); absent on a contract without it.

        Spec 074 (keel-web 117): the occasion lives on the card's *I'll ask about* line, which ends with *Change*
        (`context-occasion-change`); the block under the card (`.cfield--occasion`) is gone. The walk taps *Change*
        to read the field it opens in the line's place (`[data-testid=context-occasion]`, the input
        `#context-occasion`, its hint), then Esc puts the line back with the change dropped -- nothing is edited or
        saved. Before 117 (no *Change*) the old field under the card is read as it stands."""
        change = self.page.get_by_test_id("context-occasion-change")
        blocks = self.page.locator(".cfield--occasion").count()
        if not change.count():
            node = self.page.get_by_test_id("context-occasion")
            if not node.count():
                return {"drawn": False, "value": None, "change": None, "block": blocks}
            field = self.page.locator("input#context-occasion")
            value = _value(field.first) if field.count() else _first_text(self.page, "#context-occasion")
            return {"drawn": True, "value": " ".join((value or "").split()) or None, "change": None, "block": blocks,
                    "refused": _first_text(self.page, "#context-occasion-refused") or None}
        line = _first_text(self.page, "[data-testid=context-ask-about]") or None
        label = _tc(change)
        change.first.click()
        field = self.page.locator("[data-testid=context-occasion] input#context-occasion").first
        field.wait_for(state="visible", timeout=10_000)
        value = _value(field)
        opened = {"value": " ".join((value or "").split()) or None,
                  "hint": _first_text(self.page, "#context-occasion-hint") or None,
                  "refused": _first_text(self.page, "#context-occasion-refused") or None,
                  "focused": bool(field.evaluate("(el) => document.activeElement === el")),
                  "line_while_open": self.page.get_by_test_id("context-ask-about").count()}
        field.press("Escape")
        self.page.get_by_test_id("context-occasion").first.wait_for(state="detached", timeout=10_000)
        back = _first_text(self.page, "[data-testid=context-ask-about]") or None
        return {"drawn": True, **opened, "change": label, "line": line, "line_back": back == line and back is not None,
                "block": blocks, "primary": _tc(self.page.locator(".understands .actions .btn.primary"))}

    def needs_input(self, content: str) -> dict | None:
        """keel-web 106 FR-7 (spec 068 FR-4): the needs-input screen -- the one question the interpret asked
        (`[data-testid=context-needs-input]`, `.cneeds__q`), answered once in its box and sent
        (`context-needs-input-send`); the re-ask line (`context-reasked`) read where the page reopened the fields
        instead. None where the page draws neither (the caller answers on the wire)."""
        screen = self.page.get_by_test_id("context-needs-input")
        if screen.count() and screen.first.is_visible():
            question = _first_text(screen.first, ".cneeds__q")
            with self._b.step("founder answers the one thing the context read-back asked, once, on the page "
                              "(keel-web 106 FR-7)") as h:
                screen.first.locator("textarea").first.fill(content)
                h.add_screenshot(self._b.screenshot("context-needs-input"))
                self._wait_for_the_gate(None, self.page.get_by_test_id("context-needs-input-send"))  # spec 155 FR-1
                self.page.get_by_test_id("context-needs-input-send").first.click()
            return {"via": "page", "question": question or None}
        reasked = self.page.get_by_test_id("context-reasked")
        if reasked.count() and reasked.first.is_visible():
            return {"via": "reasked", "line": _tc(reasked)}
        return None

    def context_window_line(self) -> str:
        return _first_text(self.page, ".understands__window")

    def context_lines(self) -> dict:
        """keel-web 096 FR-2 (spec 064 FR-4c): the card's two muted lines -- *I'll ask about: <stem>.* (absent with no
        stem) and *Only people who: <condition>.* (absent with no condition) -- and the proposed window's line."""
        out = {}
        for key, testid in (("ask_about", "context-ask-about"), ("only_people_who", "context-only-people-who"),
                            ("window_proposed_from", "window-proposed-from")):
            node = self.page.get_by_test_id(testid)
            out[key] = " ".join((node.first.text_content() or "").split()) if node.count() else None
        return out

    def context_confirmed(self, project_id: str) -> dict:
        """keel-web 113 FR-1 (spec 073 FR-1): the context step re-opened once confirmed -- the confirmed state (the
        sentence, the window line, *Continue to the problem* and *Edit*, no box) -- then *Edit*: the form again, its
        four boxes, the occasion and the window filled with what was confirmed. Nothing is saved; the walk goes on
        from another address. Spec 097 FR-2 (keel-web 141 FR-2): where a gate is served Edit opens 1 of 2 filled, and
        *Continue* (`edited.continue`) opens 2 of 2, where the saved window and *Save and continue* are read."""
        with self._b.step("founder re-opens the confirmed context and presses Edit: the form comes back filled -- the "
                          "four fields, then Continue to the saved window (keel-web 113 FR-1, 141 FR-2)") as h:
            self.page.goto(f"{self.base}/p/{project_id}/define/context", wait_until="load")
            root = self.page.locator(f"{CONTEXT_STEP}[data-context-state=confirmed]").first
            root.wait_for(state="visible", timeout=20_000)
            understood = root.locator("[data-testid=context-understood]")
            edit = self.page.get_by_test_id("context-edit")
            out = {"state": root.get_attribute("data-context-state"),
                   "understands": _tc(understood.locator(".understands__big")),
                   "window": _tc(understood.locator(".understands__window")) or None,
                   "continue": _tc(root.locator(".ccard__foot .btn.primary")),
                   "edit": _tc(edit), "boxes": root.locator("textarea.cfield__input").count()}
            h.capture_text("stage_screen", _screen_text(self.page, ".ccard"))
            h.add_screenshot(self._b.screenshot("context-confirmed-reopened"))
            edit.first.click()
            form = self.page.locator(f"{CONTEXT_STEP}[data-context-state=form]").first
            form.wait_for(state="visible", timeout=10_000)
            # keel-web 117 FR-2: Edit's form draws no occasion block (the occasion is the card's); read for its absence
            occasion = form.locator("input#context-occasion")
            out["edited"] = {
                "state": form.get_attribute("data-context-state"),
                "fields": {k: _value(form.locator(f"textarea#context-{k}").first)
                           for k in ("actor", "job", "circumstance", "segment")},
                "occasion": _value(occasion.first) if occasion.count() else None}
            h.add_screenshot(self._b.screenshot("context-edit-filled"))
            go_on = self.page.get_by_test_id(CONTEXT_CONTINUE_TESTID)
            if go_on.count():
                # spec 097 FR-2 (keel-web 141 FR-2): Edit opens 1 of 2 filled; Continue: 2 of 2 holds the saved window
                out["edited"]["screen"] = form.get_attribute("data-context-screen")
                out["edited"]["continue"] = _tc(go_on)
                self._wait_for_the_gate(out["edited"]["continue"], go_on)          # spec 155 FR-1
                go_on.first.click()
                _wait_url(self.page, CONTEXT_WINDOW_PATH)
                self.page.locator(CONTEXT_WINDOW_PAGE).first.wait_for(state="visible", timeout=10_000)
                h.add_screenshot(self._b.screenshot("context-edit-window"))
            count = self.page.locator(f"{CONTEXT_STEP} input.cwindow__count")
            unit = self.page.locator(f"{CONTEXT_STEP} select.cwindow__unit")
            raw = _value(count.first) if count.count() else None
            out["edited"]["window"] = {"count": int(raw) if raw and raw.isdigit() else raw, "unit": _value(unit.first)} \
                if raw is not None else None
            out["edited"]["save"] = _tc(self.page.get_by_test_id("context-save"))
            return out

    def confirm_context(self) -> None:
        with self._b.step("founder confirms: Yes, that's it") as h:
            self._wait_for_the_gate(CONTEXT_YES, _button(self.page, CONTEXT_YES))   # spec 155 FR-1
            _button(self.page, CONTEXT_YES).click()
            _wait_url(self.page, r"/define/problem/seed")
            h.add_screenshot(self._b.screenshot("context-confirmed"))

    # --------------------------------------------------------------------- steps 2-3: the seeds

    def seed(self, project_id: str, vector: str, text: str, *, resend: int = 0) -> dict:
        """Types the seed into the chat and waits for the card. Returns what the card draws.

        `resend` (spec 062, the back-test only; 0 everywhere else, where nothing below the send changes): when the chat
        opens its composer again instead of drawing the card -- the model's answer refused (*came back in a shape this
        step can't use ... Start the step again*) or a clarifying question asked -- the founder sends the seed again,
        up to `resend` times, and each time the chat's last words are kept in `self.resent`."""
        slug = vector.lower()
        kicker = KICKER_INTERPRETATION if vector == "PROBLEM" else KICKER_MECHANISM
        with self._b.step(f"founder types the {slug} seed and sends it") as h:
            if f"/define/{slug}/seed" not in self.page.url:
                self.page.goto(f"{self.base}/p/{project_id}/define/{slug}/seed", wait_until="load")
            box = self.page.get_by_role("textbox", name=SEED_SEND)
            box.wait_for(state="visible", timeout=20_000)
            pass_teaching_sheet(self.page, self._b.recorder, self.base, "opener", vector)
            self._shot(f"{slug}-seed")
            box.fill(text)
            self._wait_for_the_gate(SEED_SEND, _button(self.page, SEED_SEND))   # spec 155 FR-1
            _button(self.page, SEED_SEND).click()
            for attempt in range(resend + 1):
                if not resend:
                    self.page.get_by_text(kicker).first.wait_for(state="visible",
                                                                 timeout=60_000 * self.patience)
                    break
                if self._card_or_composer(kicker, box) == "card":
                    break
                said = _text(self.page)[-600:]
                self._shot(f"{slug}-seed-again")
                self.resent.append({"vector": vector, "chat said": said})
                if attempt == resend:
                    raise AssertionError(f"the {slug} seed drew no card after {resend} resends: {said}")
                box.fill(text)
                self._wait_for_the_gate(SEED_SEND, _button(self.page, SEED_SEND))   # spec 155 FR-1
                _button(self.page, SEED_SEND).click()
            h.add_screenshot(self._b.screenshot(f"{slug}-card"))
            self._shot(f"{slug}-card")
            claim = _first_text(self.page, ".understood__claim")
            rows = {}
            for row in self.page.locator(".mrow").all():
                label = _first_text(row, ".mrow__label")
                rows[label] = _safe_text(lambda: row.inner_text())
            h.capture_text("stage_screen", _text(self.page))
            return {"claim": claim, "rows": rows, "text": _text(self.page)}

    #: Spec 062: what the chat said each time the back-test sent a seed again (`seed(..., resend=n)`).
    resent: list

    def _card_or_composer(self, kicker: str, box) -> str:
        """After a send: "card" once the card's kicker is drawn, "composer" once the composer opened again (the send
        settled with no card), waited for as long as the card is."""
        try:
            box.wait_for(state="hidden", timeout=15_000)          # the composer closes while the step runs
        except Exception:  # noqa: BLE001 - a step quick enough never shows it closed
            pass
        deadline = time.monotonic() + 60 * self.patience
        while time.monotonic() < deadline:
            if self.page.get_by_text(kicker).first.is_visible():
                return "card"
            if box.is_visible() and box.is_enabled():
                return "composer"
            self.page.wait_for_timeout(1_000)
        raise AssertionError(f"neither the card ({kicker!r}) nor the composer came back")

    def confirm_seed(self, vector: str, scope: str = "ALL") -> None:
        """The card confirmed: the problem's opens Prevalence; the solution's is the idea's Answer (keel-web
        063 call 1), so it opens S2, the idea's Check screen. Spec 071 (keel-web 109 FR-3): where the scope does not
        calibrate the problem, its card goes on to the solution's seed (money alone's *Your idea*)."""
        slug = vector.lower()
        name = CARD_YES_PROBLEM if vector == "PROBLEM" else CARD_LOOKS_RIGHT
        nxt = (r"/define/problem/q/1" if calibrates("PROBLEM", scope) else r"/define/solution/seed") \
            if vector == "PROBLEM" else r"/define/solution/idea"
        with self._b.step(f"founder confirms the {slug} card: {name}") as h:
            self._wait_for_the_gate(name, _button(self.page, name))   # spec 155 FR-1
            _button(self.page, name).click()
            _wait_url(self.page, nxt)
            h.add_screenshot(self._b.screenshot(f"{slug}-confirmed"))

    def idea_check(self, name: str | None = None, *, next_url: str = r"/define/solution/q/\d+$") -> dict:
        """S2 (keel-web 063 FR-007; 070 F7): the idea's three lines, read as drawn, and saved -- Save is the approval --
        and on to the solution's first question. Since keel-cloud 097 the what line is never Keel's draft: it is empty
        with its placeholder (*Name it in up to five words*) and Save off until the founder types a name, which is
        `name`. Returns the lines as drawn (before any edit), the what box's own state, the name typed and the frame."""
        title = ("founder names the idea on S2 and saves it (Save approves)" if name else
                 "founder checks the idea's three lines and saves them (S2: Save approves)")
        with self._b.step(title) as h:
            _wait_url(self.page, r"/define/solution/idea")
            self.page.locator("#idea-what").wait_for(state="visible", timeout=20_000)
            reloaded = False
            # spec 119 FR-8: the idea step is captured once, when the served lines are drawn -- the how and the belief
            # (the what box opens empty for the founder's name since keel-cloud 097) -- never its waiting state
            served = IDEA_LINES_DRAWN
            try:
                self.page.wait_for_function(served, timeout=5_000)
            except Exception:  # noqa: BLE001 - runs/DRIFT.md #78: the stale plan's empty lines
                h.add_screenshot(self._b.screenshot("idea-check-empty"))
                self.page.reload(wait_until="load")
                self.page.locator("#idea-what").wait_for(state="visible", timeout=20_000)
                self.page.wait_for_function(served, timeout=20_000)
                reloaded = True
            lines = {line: _value(self.page.locator(f"#idea-{line}")) for line in ("what", "how", "belief")}
            # spec 118 FR-4c(d) (keel-web 156 FR-3): the second box, *What it is* (`idea-what-it-is`), prefilled with
            # Keel's suggestion (the mechanism's short name) -- read and accepted as drawn; absent on a page before 156
            plain = self.page.get_by_test_id("idea-what-it-is")
            lines["whatItIs"] = _value(plain.first) if plain.count() else None
            what = self.page.locator("#idea-what")
            unnamed = {"value": lines["what"], "placeholder": what.get_attribute("placeholder") or "",
                       "save_enabled": self._primary().is_enabled()}
            # keel-web 106 FR-6 (spec 068 FR-4): the box opens empty and the seed's name is offered under it
            hint = self.page.locator("[data-testid=idea-name-suggestion] button")
            suggestion = _tc(hint) if hint.count() else None
            frame = self.frame()
            counter = {"drawn": self._name_counter()}
            # spec 125 FR-3 (keel-web 161 FR-1): no brand plate while the name box is empty
            plate = {"before": self.brand_plate()}
            h.capture_text("stage_screen", _text(self.page))
            # spec 132 FR-13 (keel-cloud 207): the boxes' own words beside the page text -- the what-it-is box holds
            # Keel's suggestion (`idea_what`), which the page's text alone never carries
            h.capture_text("stage_screen", idea_boxes_text(lines))
            h.add_screenshot(self._b.screenshot("idea-check"))
            self._shot("idea")
            if name:
                # keel-web 066 (D14): the counter is live and Save is off over five words -- typed once one word past
                # five, read, then the name itself.
                over = f"{name} {' '.join(['for', 'every', 'single', 'day', 'and', 'night'][:6 - len(name.split())])}"
                what.fill(over)
                counter["over"] = {"typed": over, **self._name_counter()}
                h.add_screenshot(self._b.screenshot("idea-named-over-five"))
                what.fill(name)
                # keel-web 083 (D33): Save waits while a step is open or the screen's revision lags the overview
                # (`corridor-waiting`), and lights within one poll; give it that poll before reading the named state.
                try:
                    self.page.locator("[data-testid=idea-save]:enabled, button:enabled:has-text('Save')").first.wait_for(
                        state="visible", timeout=15_000)
                except Exception:
                    pass
                counter["named"] = {**self._name_counter(),
                                    "waiting": self.page.locator("[data-testid=corridor-waiting]").count() > 0}
                plate["named"] = self.brand_plate()
                plate["whatItIs"] = _value(plain.first) if plain.count() else None
                h.add_screenshot(self._b.screenshot("idea-named"))
            label = self._press_primary(SAVE)
            # spec 071 (keel-web 109 FR-3): on money alone the idea card's Save goes to who decides
            _wait_url(self.page, next_url)
            return {"lines": lines, "unnamed": unnamed, "typed": name, "frame": frame, "primary": label,
                    "reloaded": reloaded, "counter": counter, "suggestion": suggestion or None, "plate": plate}

    def brand_plate(self) -> dict:
        """Spec 125 FR-3 (keel-web 161 FR-1): the idea check's brand plate (`[data-testid=brand-plate]`) -- whether it is
        drawn, its mark (`brand-plate-mark`, the name as typed) and its line (`brand-plate-line`, the stranger's line;
        its text read whole, the name inside a `<b>`), and whether anything in it can take focus (it must not)."""
        plate = self.page.get_by_test_id("brand-plate")
        if not plate.count():
            return {"drawn": False}
        mark, line = plate.first.get_by_test_id("brand-plate-mark"), plate.first.get_by_test_id("brand-plate-line")
        focusable = plate.first.locator("button, a, input, select, textarea, [tabindex]").count()
        return {"drawn": True, "mark": _tc(mark) if mark.count() else None,
                "line": " ".join(str(line.first.text_content() or "").split()) if line.count() else None,
                "focusable": focusable}

    def _name_counter(self) -> dict:
        """keel-web 066's S2 counter under *What it is* (`[data-testid=idea-name-words]`, *n / 5 words*), whether it
        reads over, and whether Save is enabled."""
        wc = self.page.locator("[data-testid=idea-name-words]")
        return {"text": _tc(wc) if wc.count() else None,
                "over": wc.count() > 0 and "calib__wc--over" in (wc.first.get_attribute("class") or ""),
                "save_enabled": self._primary().is_enabled()}

    # -------------------------------------------------- calibration: one screen per single question

    def wait_questions(self, *, timeout_s: float = 60) -> None:
        self.page.locator("h1.calib__q").first.wait_for(
            state="visible", timeout=timeout_s * 1000 * self.patience)

    def single(self, question: dict, answer: dict) -> dict:
        """Answers one single screen -- Prevalence, Frequency, the cost, the price -- for `question` (a
        `CalibrationQuestion` read off the wire) with `answer` (the wire's `CalibrationAnswer`), then the
        primary. Returns what the screen showed just before it: the frame, the belief line, the primary."""
        name = question.get("dimension")
        with self._b.step(f"founder answers {name}") as h:
            self.page.locator("h1.calib__q").first.wait_for(state="visible", timeout=30_000)
            self._shot(f"q-{name}")
            control = question.get("control")
            labels = {o.get("normalized"): o.get("label") for o in question.get("options") or []}
            seen_chain: dict = {}
            boxes: dict = {}
            if control == "numeric_interval":
                # spec 117 FR-3 (keel-web 153 FR-5): the range hint under the two boxes, read as the screen opens
                boxes["range_hint"] = _first_text(self.page, f"[data-testid={FREQUENCY_RANGE_HINT_TESTID}]") or None
            if control == "price_range":
                # spec 075 (keel-cloud 140, 141): as the screen opens, before anything is typed -- the cost box over the
                # price (`priceCostBox`, the served `costEstimate.said`) and the chain's Ability to pay box (the served
                # `abilityToPay.sentence`, drawn while the draft is untouched)
                try:
                    self.page.locator(".calib__costbox").first.wait_for(state="visible", timeout=5_000)
                except Exception:  # noqa: BLE001 - a screen with no cost estimate draws none
                    pass
                boxes = {"costbox": _first_text(self.page, ".calib__costbox") or None,
                         "ability": _first_text(self.page, ".calib__ability p") or None}
            if answer.get("unsure"):
                chip = PRICE_NONE_CHIP if control == "price_range" else UNSURE_CHIP
                self.page.locator("button.calib__chip", has_text=chip).first.click()
            elif control == "single_choice":
                group = self.page.get_by_role("radiogroup", name=question.get("name"), exact=True)
                group.get_by_role("radio", name=labels[answer["codes"][0]], exact=True).click()
            elif control == "numeric_interval":
                interval = answer["interval"]
                nums = self.page.locator("input.calib__num")
                nums.nth(0).fill(_number(interval["low"]))
                nums.nth(1).fill(_number(interval["high"]))
                unit = self.page.locator("select.calib__unit")
                if unit.count() and unit.first.locator(f"option[value='{interval['unit']}']").count():
                    unit.first.select_option(interval["unit"])
            elif control == "cost_estimate" and self.page.get_by_test_id("chain-cost").count():
                # spec 148 FR-6 (keel-web 183 FR-5): the served note, read before the cost is touched (an edit drops it)
                boxes["sacrifice_note"] = _first_text(self.page, f"[data-testid={SACRIFICE_NOTE_TESTID}]") or None
                seen_chain = self._chain_cost(answer["cost"])
            elif control == "price_range" and self.page.get_by_test_id("chain-price").count():
                seen_chain = self._chain_price(answer["price"])
            elif control == "cost_estimate":
                cost = answer["cost"]
                modes = self.page.get_by_role("radiogroup", name=COST_MODE_GROUP, exact=True)
                if modes.count():
                    modes.get_by_role("radio", name=COST_MODE_WORD[cost["mode"]], exact=True).click()
                nums = self.page.locator("input.calib__num")
                nums.nth(0).fill(_number(cost["low"]))
                nums.nth(1).fill(_number(cost["high"]))
                self.page.locator("select.calib__unit").first.select_option(cost["period"])
            elif control == "price_range":
                price = answer["price"]
                nums = self.page.locator("input.calib__num")
                nums.nth(0).fill(_number(price["low"]))
                nums.nth(1).fill(_number(price["high"]))
            else:
                raise AssertionError(f"no single screen for the calibration control {control!r} ({name})")
            seen = {"screen": "single", "frame": self.frame(), "question": _first_text(self.page, "h1.calib__q"),
                    "belief": _first_text(self.page, ".calib__belief-text"), **seen_chain,
                    # spec 129 (keel-web 164 W5): the intro over the question and the chip the question is served
                    "intro": " ".join(_first_text(self.page, ".corridor__intro").split()) or None,
                    "chip_served": unsure_chip_of(question)}
            seen.update(boxes)
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot(f"calibration-{name}"))
            with self._keeping("PUT", CALIBRATION_PUT) as sent:
                seen["primary"] = self._press_primary()
            if seen_chain.get("chain") and control == "price_range":
                # spec 137 FR-3 (keel-web 173 FR-2, contract 59): the price the press PUT -- `low`, `high`, `optional`
                seen["sent_price"] = sent_price(name, [_request_row(r) for r in sent])
            return seen

    def chain_screen(self, control: str) -> bool:
        """Whether keel-web 094 draws the commercial chain's screen for this control (a fresh project, or one whose
        stored answer is the chain's), rather than spec 074's controls (an answer stored before the chain)."""
        testid = "chain-cost" if control == "cost_estimate" else "chain-price"
        try:
            self.page.locator("h1.calib__q").first.wait_for(state="visible", timeout=30_000)
        except Exception:  # noqa: BLE001 - the screen's own read below says what it drew
            pass
        return self.page.get_by_test_id(testid).count() > 0

    def _chain_cost(self, cost: dict) -> dict:
        """keel-web 094 FR-1 (spec 064 FR-2): the chain's cost step -- the way (*Money they spend* / *Time it takes* /
        *A share they lose*), the unit box, the period pill, then on the equation a rate's measure (% or a count word)
        and its "of what they lose" box, the two numbers, the hourly rate on time at a B2B study; the equation line
        read back (`equation`, its words after the boxes `per`). A base on money or time is drawn read-only only where
        a stored answer carries one (094 judgement call 4): none is typed.

        Spec 090 FR-1 (keel-web 134 FR-1): the box asks the mode first and alone -- the page's line `chain-cost-line`
        (read as `line`) over the three mode chips, and nothing else drawn until one is picked (`before_mode`: what of
        *Per* and the period chips was on the page before the pick, read to hold the order). Then *Per*
        (`chain-unit`) and its helper are read as they arrive filled (spec 082 FR-2 / spec 075), the unit typed, the
        period chip pressed (*each* drawn *each time*, the id `chain-period-each` kept), and once `chain-equation` is
        visible *of* (`chain-base`, `#chain-base-help`) and on hours the rate and its note."""
        page = self.page
        line = _first_text(page, "[data-testid=chain-cost-line]") or None
        before_mode = {"unit": page.get_by_test_id("chain-unit").count(),
                       "periods": page.locator(CHAIN_PERIOD_CHIPS).count()}
        page.get_by_test_id(f"chain-mode-{'MONEY' if cost['mode'] == 'AMOUNT' else cost['mode']}").click()
        # keel-web 134 T002: the rest is drawn once a mode is picked -- *Per* arrives filled (the role word, spec 075;
        # 134 T005 fills it when the persona's read lands after the pick) with its helper line, before anything is typed
        unit = page.get_by_test_id("chain-unit")
        unit.wait_for(state="visible", timeout=10_000)
        filled = {"unit": _input_value(page, "chain-unit"), "unit_help": _first_text(page, "#chain-unit-help") or None}
        unit.fill(str(cost.get("unit") or ""))
        page.get_by_test_id(f"chain-period-{cost['period']}").click()
        page.get_by_test_id("chain-equation").wait_for(state="visible", timeout=10_000)
        # spec 082 FR-2: *of* arrives filled (the occasion) on a way with the box -- drawn with the equation, read now
        filled["base"] = _input_value(page, "chain-base")
        filled["base_help"] = _first_text(page, "#chain-base-help") or None
        if cost["mode"] == "HOURS":
            # keel-web 123 FR-2: the rate (and, while it is Keel's figure, its note) drawn whenever the view carries
            # `hourlyRate`, directly under the hours row. Spec 118 (keel-cloud 180 FR-9, keel-web 155 FR-8): gone -- the
            # view serves no rate and the step draws no box, so these read None on a stack at 180
            filled["rate"] = _input_value(page, "chain-rate") if page.get_by_test_id("chain-rate").count() else None
            filled["rate_note"] = HOURLY_RATE_DEFAULTED if page.locator(
                ".calib__note", has_text=HOURLY_RATE_DEFAULTED).count() else None
            filled["order"] = page.evaluate("""() => {
                const eq = document.querySelector('[data-testid=chain-equation]');
                if (!eq) return [];
                const at = (sel) => { const el = eq.querySelector(sel); return el ? el.getBoundingClientRect().top : null; };
                return [at('[data-testid=chain-low]'), at('[data-testid=chain-rate]'), at('[data-testid=chain-base]')];
            }""")
        if cost["mode"] == "RATE":
            if (cost.get("measure") or "%") == "%":
                page.get_by_test_id("chain-measure-percent").click()
            else:
                page.get_by_test_id("chain-measure-count").click()
                page.get_by_test_id("chain-count").fill(str(cost.get("measure")))
            page.get_by_test_id("chain-base").fill(str(cost.get("base") or ""))
            # spec 118 (keel-web 155 T022, keel-cloud 184 FR-8b (c)): the loss line is its own box (`chain-loss`, *What
            # they lose*, optional), sent as `lossPhrase` as typed -- keel-web 094's one box sent as both is retired
            loss = page.get_by_test_id("chain-loss")
            if cost.get("lossPhrase") and loss.count():
                loss.fill(str(cost["lossPhrase"]))
            filled["loss"] = _input_value(page, "chain-loss") if loss.count() else None
        elif cost["mode"] == "HOURS" and cost.get("base") and page.get_by_test_id("chain-base").count():
            # keel-web 102 FR-3c (keel-cloud 126 FR-2): on hours the founder says what the hours are spent on, so the
            # strangers' question names it ("how many hours did the daily log take your team?"); typed where the box is
            page.get_by_test_id("chain-base").fill(str(cost.get("base")))
        page.get_by_test_id("chain-low").fill(_number(cost["low"]))
        page.get_by_test_id("chain-high").fill(_number(cost["high"]))
        rate = page.get_by_test_id("chain-rate")
        if cost["mode"] == "HOURS" and cost.get("rate") is not None and rate.count():
            rate.fill(_number(cost["rate"]))
        return {"chain": True, "equation": _first_text(page, "[data-testid=chain-equation]"),
                "per": _first_text(page, "[data-testid=chain-per]"), "filled": filled, "line": line,
                "before_mode": before_mode, "order": "mode-first"}

    def _chain_price(self, price: dict) -> dict:
        """keel-web 094 FR-2: the chain's price step -- the choice, then its numbers (a fixed fee's range; a percent's
        one box; up front and the fee, or up front alone; nothing for free), the locked words read back (`locked`: the
        cost's unit and period, never typed or sent).

        Spec 090 FR-1 (keel-web 134 FR-2, J-4): the shapes are six named choices in one group, each clicked by its own
        id (`chain_price_choice`): a percent of the cost's base is `chain-shape-SHARE` alone (`chain-share-COST_BASE` is
        gone), of what it gets back `chain-share-RECOVERED`, one price then nothing more `chain-then-nothing`."""
        page = self.page
        shape = price["shape"]
        choice = chain_price_choice(price)
        # spec 132 FR-10 (keel-web 168 FR-5, J-4): on a fresh study the bare *A percent of what it gets back* is not drawn
        # (`chain-share-RECOVERED` only over a saved price that holds it), nor `chain-shape-SHARE` where the wire serves
        # no SHARE -- read before the pick; a price of that shape stops by name, never on a click's timeout
        recovered = page.get_by_test_id(CHAIN_RECOVERED_TESTID).count() > 0
        # spec 139 FR-3 (keel-web 175 FR-5): *Free to them* and its hint, absent where the user pays -- read before the pick
        free_drawn = page.get_by_test_id(CHAIN_FREE_TESTID).count() > 0
        free_hint_drawn = page.get_by_test_id(CHAIN_FREE_HINT_TESTID).count() > 0
        if choice == CHAIN_RECOVERED_TESTID and not recovered:
            raise AssertionError(RECOVERED_NOT_DRAWN)
        page.get_by_test_id(choice).click()
        if shape == "AMOUNT_PERIOD":
            page.get_by_test_id("chain-price-low").fill(_number(price["low"]))
            page.get_by_test_id("chain-price-high").fill(_number(price["high"]))
        elif shape == "SHARE":
            page.get_by_test_id("chain-share").fill(_number(price["low"]))
        elif shape == "UPFRONT_THEN":
            page.get_by_test_id("chain-upfront").fill(_number(price["upfrontLow"]))
            if not price.get("thenNothing"):
                # spec 137 FR-3 (keel-web 173 FR-2a, keel-cloud 213 FR-1a): the plan's low and high in their two boxes
                # (Codyco's *€1,000 to €1,500*: 1000 and 1500); one number typed is sent as both
                page.get_by_test_id(CHAIN_PLAN_TESTID).fill(_number(price["low"]))
                high = page.get_by_test_id(CHAIN_PLAN_HIGH_TESTID)
                if high.count():
                    high.fill(_number(price.get("high") if price.get("high") is not None else price["low"]))
                # keel-web 173 FR-2b (keel-cloud 213 FR-1c): *Optional plan* ticked where the entry's plan is optional
                optional = page.get_by_test_id(CHAIN_PLAN_OPTIONAL_TESTID)
                if optional.count():
                    box = optional.first.locator("input[type=checkbox]").first
                    if bool(price.get("optional")) != box.is_checked():
                        box.click()
        return {"chain": True, "locked": _first_text(page, "[data-testid=chain-locked]"), "choice": choice,
                "recovered_drawn": recovered, "free_drawn": free_drawn, "free_hint_drawn": free_hint_drawn,
                "plan_boxes": plan_boxes_drawn(page) if shape == "UPFRONT_THEN" and not price.get("thenNothing")
                else None}

    # ------------------------------------------- calibration: a list's Answer, Check and save, Choose

    def list_answer(self, question: dict, text: str | None) -> dict:
        """A list dimension's *Answer* (keel-web 063 FR-004): the founder's words typed and Continue --
        which posts `calibration/{vector}/draft` and opens Check -- or, `text` None, the chip (*I'm not sure* since
        keel-web 175, *Leave this out of the study* before it; spec 139 FR-3) and on past this question. Returns the frame and the prompt drawn.

        Spec 116 FR-2 (keel-web 150 FR-2, FR-3): where the screen draws Current solution's second box (`answer-how`), the
        Answer is typed as 150 splits a stored one (`split_answer`: the first box up to its first full stop, the second
        the rest, left empty where there is none) and both boxes are read back (`boxes`), with the second's heading. On
        every typed Answer the draft POST the press sent is kept (`sent`) and its one text read (`sent_answer`)."""
        name = question.get("dimension")
        with self._b.step(f"founder answers {name} in their own words" if text else
                          f"founder leaves {name} out of the study") as h:
            self.page.locator("textarea.calib__answerbox").first.wait_for(state="visible", timeout=30_000)
            self._shot(f"answer-{name}")
            seen = {"screen": "answer", "frame": self.frame(), "question": _first_text(self.page, "h1.calib__q"),
                    "hint": _first_text(self.page, ".calib__hint"),
                    "derived": _first_text(self.page, ".calib__derived")}
            # spec 139 FR-3 (keel-web 175 FR-2, FR-7): the line beside the chip, and Importance's own row above the box
            seen["leave_out_line"] = _first_text(self.page, f"[data-testid={LEAVE_OUT_LINE_TESTID}]") or None
            own = self.page.locator(f"[data-testid={ANSWER_OWN_ROW_TESTID}] li.listrow")
            if own.count():
                seen["own_row"] = {"text": _first_text(own.first, ".listrow__ed--lock"),
                                   "tag": _first_text(own.first, ".listrow__tag")}
            how_box = self.page.get_by_test_id(ANSWER_HOW_TESTID)
            two = how_box.count() > 0
            if two:
                seen["hints"] = [" ".join(t.split()) for t in self.page.locator(".calib__hint").all_inner_texts()]
                seen["how_question"] = _first_text(self.page, f"[data-testid={ANSWER_HOW_Q_TESTID}]")
            if text:
                first = self.page.locator("textarea.calib__answerbox").first
                if two:
                    what, how = split_answer(text)
                    first.fill(what)
                    if how:
                        how_box.first.fill(how)
                    seen["boxes"] = {"what": _value(first), "how": _value(how_box.first)}
                else:
                    first.fill(text)
                seen["counter"] = _first_text(self.page, ".calib__wc")
            else:
                # spec 139 FR-3 (keel-web 175 FR-2): the chip by its name, *I'm not sure* (063's *Leave this out of the
                # study* on a web before 175)
                chip = self.page.locator("button.calib__chip", has_text=LEAVE_OUT_CHIP)
                if not chip.count():
                    chip = self.page.locator("button.calib__chip", has_text=LEAVE_OUT_CHIP_063)
                seen["chip"] = " ".join(chip.first.inner_text().split())
                chip.first.click()
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot(f"answer-{name}"))
            with self._keeping("POST", CALIBRATION_DRAFT) as sent:
                seen["primary"] = self._press_primary(CONTINUE)
                if text:
                    _wait_url(self.page, r"/check")
            if text:
                seen["sent"] = [_request_row(r) for r in sent]
                seen["sent_answer"] = sent_answer(seen["sent"])
                # spec 140 FR-4b (keel-web 177): the second field, kept only where the draft carried one
                if sent_how(seen["sent"]) is not None:
                    seen["sent_how"] = sent_how(seen["sent"])
            return seen

    @contextmanager
    def _keeping(self, method: str, path: re.Pattern):
        """Spec 116: every request of `method` to `path` the page sends inside the block, kept for the record."""
        kept: list = []

        def keep(request) -> None:
            if request.method == method and path.search(request.url.split("?")[0]):
                kept.append(request)

        self.page.on("request", keep)
        try:
            yield kept
        finally:
            self.page.remove_listener("request", keep)

    def _list_rows(self) -> dict:
        """The Check screen's list as drawn: every row (`LIST_ROW`), the field, the line, the title and the guidance
        under the list. Spec 134 FR-2: keel-web 168's note in the list where the founder's own offer would have stood
        (`li.listrow--note`, *Your own offer ... stays off this list*) is never a row -- it is read into `note` with the
        guidance line `.listcheck__note`, joined (`founder_note` and `guidance` apart).

        Spec 137 FR-3 (keel-web 173 FR-5a, FR-1): a role row's tag is read off the row (`li.listrow[data-tag]`) and
        said with its value (`said`: *The CFO · has to agree*); Commitment's Check block -- the four answers strangers
        get (`commitment-answers`, each `commitment-answer`, in served order) and the served note (`commitment-note`) --
        is read into `commitment` where drawn."""
        rows = []
        for li in self.page.locator(LIST_ROW).all():
            data_tag = li.get_attribute(ROW_TAG_ATTR)
            testid = li.get_attribute("data-testid")
            suggested = LIST_ROW_SUGGESTED in (li.get_attribute("class") or "").split()
            locked = li.locator(".listrow__ed--lock")
            # spec 141 FR-8 (keel-web 178 FR-1): a served note drawn under the row (`[data-testid=row-note]`, a locked
            # row's too -- Importance's own row) is the row's own `note`, never its `warn` (the reword line)
            note = _first_text(li, f"[data-testid={ROW_NOTE_TESTID}]") or None
            if locked.count():
                row = {"text": _first_text(li, ".listrow__ed--lock"), "tag": _first_text(li, ".listrow__tag"),
                       "locked": True}
            else:
                row = {"text": _value(li.locator("textarea.listrow__ed").first),
                       "tag": _first_text(li, ".listrow__tag"), "locked": False,
                       "counter": _first_text(li, ".listrow__wc"),
                       # spec 143 FR-2 (keel-web 179): the changed row's why is a `.listrow__warn` too -- read apart
                       "warn": _first_text(li, f".listrow__warn:not([data-testid={ROW_NOTE_TESTID}])"
                                               f":not([data-testid={ROW_WHY_TESTID}])")}
                # spec 154 FR-0 (keel-web 186 FR-1): no row carries the reword line any more -- counted, owed 0
                row["reword"] = REWORD_WORDS in (row["warn"] or "").lower()
            if note:
                row["note"] = note
            # spec 149 FR-3 (keel-web 184 FR-1, keel-cloud 243): Keel's row -- its kind, its number, the line's lead and
            # the words behind it, its why and whether Put back is drawn -- read, never pressed
            kind = li.get_attribute(KEEL_KIND_ATTR) if KEEL_ROW in (li.get_attribute("class") or "").split() else None
            if kind:
                keel = keel_row(li, kind)
                row.update(keel)
            # spec 143 FR-2 (keel-web 179 FR-2, keel-cloud 232 FR-3): a row the review changed -- the tag *changed* in
            # place of the word count, and *Was: <the founder's words>* with Put back under it -- read, never pressed
            # (a web before 184)
            elif li.locator(f"[data-testid={ROW_CHANGED_TESTID}]").count():
                row["changed"] = True
                was = (_first_text(li, f"[data-testid={ROW_WAS_TESTID}] .listrow__was-said").strip()
                       or _was_line(_first_text(li, f"[data-testid={ROW_WAS_TESTID}]")))
                if was:
                    row["was"] = was
                why = _first_text(li, f"[data-testid={ROW_WHY_TESTID}]").strip()
                if why:
                    row["why"] = why
            if data_tag:
                row["data_tag"] = data_tag
                row["said"] = row_said(row["text"], data_tag)
            # spec 139 FR-3 (keel-web 175 FR-1, FR-6): Buyer and payer's fixed *Nobody else*, and Keel's suggested row
            # set apart with its served why
            if testid == CHECK_NOBODY_ELSE_TESTID:
                row["nobody_else"] = True
            if suggested:
                row["suggested"] = True
                row["why"] = _first_text(li, f"[data-testid={CHECK_SUGGESTION_TESTID}]") or None
            rows.append(row)
        # spec 149 FR-3 (keel-web 184 FR-1): the record under the rows, *What Keel changed* -- read, never pressed
        record = keel_record(self.page)
        field = self.page.locator(".listcheck .listcheck__field textarea.listrow__ed")
        founder_note = _first_text(self.page, f".listcheck {LIST_FOUNDER_NOTE}")
        guidance = _first_text(self.page, ".listcheck__note")
        # spec 141 FR-8 (keel-web 178 FR-2): the line's words sit inside the control (`line-control`) where the founder
        # may place it; the walk reads them and its place (`data-line`) and leaves it where drawn, so the Save sends the
        # served `lineAfter` unchanged
        line_at = self.page.locator(".listcheck__line").first.get_attribute("data-line") \
            if self.page.locator(".listcheck__line").count() else None
        # spec 143 FR-2 (keel-web 179 FR-1, FR-3): the band over a list the review changed, and the rows it put aside
        band = None
        if self.page.locator(REVIEW_BAND).count():
            band = {"line": " ".join(_first_text(self.page, f"{REVIEW_BAND} .calib__changed-line").split()) or None,
                    "why": " ".join(_first_text(self.page, f"{REVIEW_BAND} .calib__changed-why").split()) or None}
        put_aside = []
        for li in self.page.locator(PUT_ASIDE_ROW).all():
            put_aside.append({"typed": " ".join(_first_text(li, "s").split()) or None,
                              "why": " ".join(_first_text(li, "[role=note]").split()) or None})
        # spec 149 FR-3 (keel-web 184): the rows put aside are the record's *replaced* and *aside* entries now
        put_aside += record_put_aside(record)
        out = {"rows": rows, "field": _value(field.first) if field.count() else None,
               "line": _first_text(self.page, ".listcheck__line"),
               "line_at": int(line_at) if line_at and line_at.isdigit() else None,
               "line_control": bool(self.page.locator(f"[data-testid={LINE_CONTROL_TESTID}]").count()),
               "note": " ".join(t for t in (founder_note, guidance) if t),
               "founder_note": founder_note or None, "guidance": guidance or None,
               "title": _first_text(self.page, ".listcheck__title")}
        commitment = self._commitment_block()
        if commitment is not None:
            out["commitment"] = commitment
        if band:
            out["band"] = band
        if put_aside:
            out["put_aside"] = put_aside
        if record:
            out["keel_changed"] = record
        return out

    def _commitment_block(self) -> dict | None:
        """Spec 137 FR-3 (keel-web 173 FR-1, keel-cloud 213 FR-8, contract 59): Commitment's Check block as drawn -- the
        four answers in served order (`commitment-answer` inside `commitment-answers`) and the note beside the step
        (`commitment-note`); None where neither is drawn (an older cloud serves none)."""
        page = self.page
        block = page.get_by_test_id(COMMITMENT_ANSWERS_TESTID)
        note = page.get_by_test_id(COMMITMENT_NOTE_TESTID)
        if not block.count() and not note.count():
            return None
        answers = [" ".join(t.split()) for t in block.first.get_by_test_id(COMMITMENT_ANSWER_TESTID).all_inner_texts()] \
            if block.count() else []
        return {"answers": answers, "title": _first_text(block.first, ".listcheck__k") if block.count() else None,
                "note": _first_text(page, f"[data-testid={COMMITMENT_NOTE_TESTID}]") or None}

    def _keel_test(self) -> dict:
        return {"belief": _first_text(self.page, ".keeltest__t"), "bar": _first_text(self.page, ".keeltest__b"),
                "shown": self.page.locator(".keeltest").count() > 0}

    def importance_rows(self, add: list[str], *, one_more: bool) -> dict:
        """keel-web 070 F9 / 071 on Importance's Check screen: the counter (*yours + n*) and the one-more ask as drawn,
        then the founder's own further difficulties typed in, each into a line *+ Write a difficulty they'd recognise*
        opens. With `one_more` the list is own + 1: *Save* is disabled (keel-web 071; the server's ONE_MORE_NEEDED is
        the backstop) and the harness records that it is, presses nothing, and reads it enabled once three stand.
        Returns what each stage drew."""
        name = "problem.importance"
        counter = lambda: _first_text(self.page, "[data-testid=importance-counter]")  # noqa: E731
        ask = lambda: _first_text(self.page, "[data-testid=importance-one-more]")  # noqa: E731
        rows = self.page.locator(".listcheck ul.listrows li.listrow textarea.listrow__ed")
        out: dict = {"counter": counter(), "ask": ask(), "save_enabled": self._primary().is_enabled(), "added": []}
        with self._b.step(f"founder names {len(add)} more difficult{'y' if len(add) == 1 else 'ies'} on Importance's "
                          "Check screen" + (" while Save waits for three" if one_more else "")) as h:
            h.add_screenshot(self._b.screenshot(f"check-{name}-as-drafted"))
            if one_more:
                # keel-web 071: nothing to press -- Save is off below three; a click on a disabled button sends nothing
                out["save_disabled_below_three"] = not self._primary().is_enabled()
                h.add_screenshot(self._b.screenshot(f"check-{name}-one-more"))
            for label in add:
                before = rows.count()
                self.page.locator(".listcheck__add").first.click()
                self.page.wait_for_function("(n) => document.querySelectorAll("
                                            "'.listcheck ul.listrows li.listrow textarea.listrow__ed').length > n",
                                            arg=before, timeout=10_000)
                rows.nth(rows.count() - 1).fill(label)
                out["added"].append(label)
            out["counter_after"] = counter()
            out["ask_after"] = ask()
            out["save_enabled_after"] = self._primary().is_enabled()
            h.add_screenshot(self._b.screenshot(f"check-{name}-named"))
        return out

    def edit_rows(self, edits: list[tuple[int, str]], name: str = "list") -> dict:
        """Spec 067 FR-2: the founder's rung typed over Keel's redraft in the same row (the rows are positional), each
        `(row index, label)` into that row's `textarea.listrow__ed`; a row that is not there stops the walk by name."""
        rows = self.page.locator(".listcheck ul.listrows li.listrow textarea.listrow__ed")
        out: dict = {"edited": [], "before": [r.get("text") for r in self._list_rows()["rows"]]}
        with self._b.step(f"founder types {len(edits)} of their own rung{'s' if len(edits) != 1 else ''} over "
                          "Keel's redraft") as h:
            for index, label in edits:
                if index >= rows.count():
                    raise AssertionError(f"the Check screen has no row {index} for the founder's rung {label!r} "
                                         f"(spec 067 FR-2); edited so far: {out['edited']}")
                rows.nth(index).fill(label)
                out["edited"].append({"row": index, "was": out["before"][index] if index < len(out["before"]) else None,
                                      "now": label})
            out["after"] = [r.get("text") for r in self._list_rows()["rows"]]
            h.add_screenshot(self._b.screenshot(f"check-{name}-rungs-edited"))
        return out

    def add_rows(self, labels: list[str], name: str = "list") -> dict:
        """Spec 067 FR-2: the founder's own rungs the draft left out, each typed into a new row (*+ add*, the Check
        screen's `.listcheck__add`). The control gone before every label is typed stops the walk naming the rung."""
        rows = self.page.locator(".listcheck ul.listrows li.listrow textarea.listrow__ed")
        out: dict = {"added": [], "before": [r.get("text") for r in self._list_rows()["rows"]]}
        with self._b.step(f"founder types {len(labels)} of their own rung{'s' if len(labels) != 1 else ''} the draft "
                          "left out") as h:
            for label in labels:
                add = self.page.locator(".listcheck__add")
                if not add.count():
                    raise AssertionError(f"the Check screen offers no row for the founder's rung {label!r} "
                                         f"(spec 067 FR-2); typed so far: {out['added']}")
                before = rows.count()
                add.first.click()
                self.page.wait_for_function("(n) => document.querySelectorAll("
                                            "'.listcheck ul.listrows li.listrow textarea.listrow__ed').length > n",
                                            arg=before, timeout=10_000)
                rows.nth(rows.count() - 1).fill(label)
                out["added"].append(label)
            out["after"] = [r.get("text") for r in self._list_rows()["rows"]]
            h.add_screenshot(self._b.screenshot(f"check-{name}-rungs-typed"))
        return out

    def list_check(self, question: dict, *, timeout_s: float = 60, add: list[str] | None = None,
                   one_more: bool = False, add_rungs=None) -> dict:
        """*Check and save* (FR-005): waits out *Keel is writing this from your answer.*, reads the drafted
        list as drawn -- every row, the locked ones (*yours*, *context*, *who decides*), the phrase or the
        step, the *Keel will test* box. Then, where the walk owes it, the founder edits the list: Importance's own further
        difficulties typed in (`add`, keel-web 070 F9), Current solution's own rungs typed over Keel's redraft or into
        new rows (`add_rungs`, spec 067 FR-2) -- and the list is read again (`after`, `test_after`) and, since spec 134
        FR-3, shot again for the reader as the founder left it (`_reshot`). Then saved with the primary (*Save*, or the
        stage's exit where the list does not pick). Returns what it read."""
        name = question.get("dimension")
        step = (f"founder checks Keel's list for {name}"
                + (", types their own rows into it" if add is not None or add_rungs is not None else "")
                + " and saves it")
        with self._b.step(step) as h:
            _wait_url(self.page, r"/check")
            self.page.locator(".listcheck").first.wait_for(state="visible",
                                                           timeout=timeout_s * 1000 * self.patience)
            drafting = self.page.locator(".calib__drafting")
            if drafting.count():
                drafting.first.wait_for(state="detached", timeout=timeout_s * 1000 * self.patience)
            self._shot(f"check-{name}")
            seen = {"screen": "check", "frame": self.frame(), **self._list_rows(), "test": self._keel_test()}
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot(f"check-{name}"))
        if add is not None:
            seen["importance"] = self.importance_rows(add, one_more=one_more)
            seen["after"] = self._list_rows()
            seen["test_after"] = self._keel_test()
        if add_rungs is not None:
            # spec 067 FR-2: `add_rungs(seen)` -> the plan (rows to edit over, rungs to add), or raises naming the
            # rungs the screen cannot hold
            plan = add_rungs(seen) or {}
            if plan.get("edit"):
                seen["rungs_edited"] = self.edit_rows(plan["edit"], name=name)
            if plan.get("add"):
                seen["rungs"] = self.add_rows(plan["add"], name=name)
            if plan.get("edit") or plan.get("add"):
                seen["after"] = self._list_rows()
                seen["test_after"] = self._keel_test()
        if seen.get("after") is not None:
            # spec 134 FR-3: the Check screen the reader judges is the one the founder saved, after their edit
            self._reshot(f"check-{name}")
        seen["smaller_step_removed"] = self._remove_over_cap_smaller_step(name)
        seen["rows_cut_to_fit"] = self._cut_over_cap_rows(name, served_word_cap(question))
        # spec 119 (keel-web 158 T006, keel-cloud 187 FR-1): the Check intro says the served cap (Compatibility's 16)
        seen["intro"] = " ".join(_first_text(self.page, ".corridor__intro").split()) or None
        if name in REVIEWED_LISTS:
            # spec 144 FR-1 (keel-cloud 233, keel-web 180): the Save may hold for the review -- waited out, and the Check
            # shot again after the band where it stays
            seen.update(self._save_holding(question))
            return seen
        with self._b.step(f"founder saves {name}") as h:
            seen["primary"] = self._press_primary()
            h.add_screenshot(self._b.screenshot(f"check-{name}-saved"))
            return seen

    def _save_holding(self, question: dict) -> dict:
        """Spec 144 FR-1 (keel-cloud 233 FR-1, keel-web 180 FR-1 / FR-2): Save pressed on Importance's, Current
        solution's or Compatibility's Check, then waited out:

        - the page moves on (no `review` in the Save's answer, the review changed nothing, or it failed) -- nothing more
          is read;
        - the page holds (*Keel is reading your answers*, `LIST_REVIEWING`, the primary disabled) -- waited for, at most
          `REVIEW_HOLD_CAP_S` from when it was first seen, then `ReviewHoldStop` (a `DEFECT (keel-cloud 233)`; the walk
          stops by name);
        - the Check stays with the band (`list-changed`) and the primary reads *Continue* / *Continue to choose* -- the
          Check is read again (`reviewed`: the rows as changed, the band, the put-aside rows, the *Keel will test* box),
          shot a second time for the reader (`check-{dim}-reviewed`, the camera's founder shot) and Continue pressed. Never
          Put back, never an edit after the hold (spec 143 FR-2).

        Returns `primary` (the Save's words), `review_hold` (`{review, held, held_s, outcome, picked_sent}`: the read-back
        the Save's answer named, whether the hold's words were seen, its seconds, `moved` / `stayed`, and whether the
        Save's PUT carried a `pickedIndex` -- keel-cloud 233 FR-2: Compatibility's Check sends none) and, where it
        stayed, `reviewed` and `continue` (the words Continue carried)."""
        name = question.get("dimension")
        with self._b.step(f"founder saves {name} and waits for Keel's review (keel-cloud 233)") as h:
            primary = self._primary()
            primary.wait_for(state="visible", timeout=20_000)
            label = _safe_text(lambda: primary.inner_text()).strip()
            before = self.page.url
            budget_s = SAVE_BUDGET_S * self.patience
            answers: list = []
            sent: list = []
            refused: list = []

            def on_response(response) -> None:
                request = response.request
                if request.method == "PUT" and CALIBRATION_PUT.search(response.url.split("?")[0]):
                    if response.status == 409:
                        refused.append({"url": response.url, "method": "PUT"})
                    elif response.ok:
                        answers.append(_json_body(response))
                    try:
                        body = request.post_data_json
                    except Exception:  # noqa: BLE001 - a body that is not JSON
                        body = request.post_data
                    sent.append({"method": "PUT", "path": response.url.split("?")[0], "body": body,
                                 "status": response.status})

            pending: set = set()

            def on_request(request) -> None:
                if request.method in ("PUT", "POST", "PATCH", "DELETE") and "/v2/" in request.url:
                    pending.add(request)

            def on_done(request) -> None:
                pending.discard(request)

            listeners = (("response", on_response), ("request", on_request), ("requestfinished", on_done),
                         ("requestfailed", on_done))
            for event, handler in listeners:
                self.page.on(event, handler)
            hold = {"review": None, "held": False, "held_s": None, "outcome": None}
            try:
                self._wait_for_the_gate(label, primary)               # spec 155 FR-1
                started = time.monotonic()
                primary.click()
                held_at = left_at = None
                pressed_again = False
                while True:
                    state = self.page.evaluate(_HOLD_JS, [LIST_REVIEWING, REVIEW_BAND, LIST_REVIEWING_TESTID])
                    now = time.monotonic()
                    if answers and hold["review"] is None:
                        hold["review"] = review_of_answer(answers[-1])
                    if state["url"] != before:
                        hold["outcome"] = "moved"
                        break
                    if state["reviewing"]:
                        left_at = None
                        if held_at is None:
                            held_at, hold["held"] = now, True
                        elif now - held_at > REVIEW_HOLD_CEILING_S:
                            hold["held_s"] = round(now - held_at, 1)
                            hold["outcome"] = "timeout"
                            self._evidence(f"check-{name}-held", f"held past {REVIEW_HOLD_CEILING_S} s")
                            raise ReviewHoldStop(
                                f"DEFECT (keel-cloud 233): {name}'s Check held on *{LIST_REVIEWING}* past "
                                f"{REVIEW_HOLD_CEILING_S} s (the Save's review: {hold['review'] or 'none named'}) -- "
                                "the walk stops here", dict(hold, dimension=name))
                        self.page.wait_for_timeout(250)
                        continue
                    if held_at is not None and left_at is None:
                        left_at = now
                    if state["band"] and not state["disabled"] and (answers or held_at is not None) \
                            and state["label"] in (LIST_CONTINUE, LIST_CONTINUE_CHOOSE):
                        hold["outcome"] = "stayed"
                        break
                    if refused and not pressed_again:
                        # runs/DRIFT.md #80, as `_press_primary`: a 409 on the Save is pressed again once
                        pressed_again = True
                        self.page.wait_for_timeout(4_000)
                        self._wait_for_the_gate(label)                # spec 155 FR-1: before the second press too
                        self._primary().click()
                        self.conflicts.append({"screen": before, "refused": list(refused), "label": label})
                    # the walk's step budget from the press -- or, once a hold was seen, from when it left
                    if now - (left_at if left_at is not None else started) > budget_s:
                        raise AssertionError(
                            f"{name}'s Save neither moved the page nor stayed with the band and Continue in "
                            f"{budget_s:.0f} s" + (" after the review's hold left" if left_at is not None else "")
                            + f" (the primary reads {state['label']!r}, disabled {state['disabled']}, the band "
                            + ("drawn" if state["band"] else "not drawn") + ")")
                    self.page.wait_for_timeout(250)
                if held_at is not None:
                    hold["held_s"] = round((left_at or time.monotonic()) - held_at, 1)
                if answers and hold["review"] is None:
                    hold["review"] = review_of_answer(answers[-1])
                settle = time.monotonic() + SAVE_SETTLE_S
                while pending and time.monotonic() < settle:
                    self.page.wait_for_timeout(200)
            finally:
                for event, handler in listeners:
                    self.page.remove_listener(event, handler)
            hold["picked_sent"] = any(_sent_picks(row, name) for row in sent)
            if hold["outcome"] == "moved" and hold["held"] \
                    and (hold["held_s"] or 0) >= REVIEW_HOLD_CAP_S - REVIEW_HOLD_GRACE_S:
                # keel-web 180's own cap: it held to its 90 s and moved on as if no review ran -- the review never landed
                hold["outcome"] = "timeout"
                raise ReviewHoldStop(
                    f"DEFECT (keel-cloud 233): {name}'s Check held on *{LIST_REVIEWING}* {hold['held_s']} s and the page "
                    f"moved on at its own {REVIEW_HOLD_CAP_S} s cap (the Save's review: "
                    f"{hold['review'] or 'none named'}) -- the walk stops here", dict(hold, dimension=name))
            out: dict = {"primary": label, "review_hold": hold}
            if hold["outcome"] == "moved":
                h.add_screenshot(self._b.screenshot(f"check-{name}-saved"))
                return out
            # the Check stays with the band: read it as the review left it, shoot it for the reader, press Continue
            out["reviewed"] = {**self._list_rows(), "test": self._keel_test()}
            self._shot(reviewed_slug(name))
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot(reviewed_slug(name)))
            with self._keeping("PUT", CALIBRATION_PUT) as again:
                out["continue"] = self._press_primary(state["label"])
            # keel-web 180 FR-2: Continue on an untouched Check moves on with no Save
            hold["continue_put"] = len(again)
            return out

    def _cut_over_cap_rows(self, name: str, cap: int = 9) -> list[dict]:
        """A Check screen whose drafted row is over its word cap keeps *Save* disabled (09-karsa, 2026-10-24: Keel drafted
        the Compatibility condition *"They would have a bank account or wallet in their name"*, 11 / 9 words). A founder
        would cut it; this cuts each over-cap row to its first `cap` words -- the served `saves.maxWords` (spec 119:
        Compatibility's 16 since keel-cloud 187 FR-1, every other list's 9; `served_word_cap`) -- named as a step so the
        judge sees Keel's draft (a product fault, keel-cloud 130 FR-5). Nothing is touched when the primary is enabled."""
        rows = self.page.locator(".listcheck ul.listrows li.listrow")
        # spec 143 FR-2 (keel-cloud 232): a row the review changed is never cut -- over the cap it is a keel-cloud defect
        # (`corpus_scenario.review_defects` files it off the wire), never a retype
        # spec 149 FR-3 (keel-web 184): nor Keel's row the review wrote -- reworded, or in place of a row put aside
        over = [i for i in range(rows.count()) if rows.nth(i).locator(".listrow__wc--over").count()
                and not rows.nth(i).locator(f"[data-testid={ROW_CHANGED_TESTID}]").count()
                and rows.nth(i).get_attribute(KEEL_KIND_ATTR) not in ("reworded", "in-place")]
        if not over or not self._primary().is_disabled():
            return []
        out = []
        with self._b.step(f"founder cuts {len(over)} of Keel's drafted rows over the word cap on {name}") as h:
            for i in over:
                box = rows.nth(i).locator("textarea.listrow__ed").first
                was = _value(box)
                now = " ".join(str(was or "").split()[:cap])
                box.fill(now)
                out.append({"row": i, "was": was, "now": now})
            self.page.wait_for_function("() => !document.querySelector('.listcheck ul.listrows .listrow__wc--over')",
                                        timeout=10_000)
            h.add_screenshot(self._b.screenshot(f"check-{name}-rows-cut"))
        return out

    def _remove_over_cap_smaller_step(self, name: str) -> str | None:
        """Commitment's Check screen (keel-web 098 FR-4): Keel's drafted smaller step over the 9-word cap keeps *Save*
        disabled (10-palus, 2026-10-23: *"Yes, after a look at how it works with no money moved first"*, 10 / 9 words).
        A founder would strike a step they never gave: this presses its × and names the step, so the walk goes on and
        the judge sees it. Nothing is pressed when the primary is enabled or no smaller step is over the cap."""
        smaller = self.page.locator(".listcheck__smaller")
        if not smaller.count():
            return None
        over = smaller.locator(".listrow__wc--over")
        if not over.count() or not self._primary().is_disabled():
            return None
        label = _value(smaller.locator("textarea").first)
        with self._b.step(f"founder removes Keel's smaller step over the word cap on {name}: {label!r}") as h:
            smaller.get_by_test_id("commitment-smaller-step-remove").click()
            self.page.wait_for_function("() => !document.querySelector('.listcheck__smaller .listrow__wc--over')",
                                        timeout=10_000)
            h.add_screenshot(self._b.screenshot(f"check-{name}-smaller-step-removed"))
        return label

    def _press_duration_unsure(self, chip) -> str:
        """Spec 129 (keel-web 164 W6): the time box's *I'm not sure* pressed -- a button with `aria-pressed` (164), a
        checkbox ticked (a stand-in) -- and held: *ticked* once it reads pressed, *pressed, not held* where it never
        does within five seconds (the walk then types the time, as on a page that draws none)."""
        if chip.get_attribute("type") == "checkbox":
            chip.check()
            return "ticked"
        if chip.get_attribute("aria-pressed") != "true":
            chip.click()
        try:
            self.page.locator(f"[data-testid={DURATION_UNSURE_TESTID}][aria-pressed=true]").first.wait_for(
                state="attached", timeout=5_000)
        except Exception:  # noqa: BLE001 - recorded: the walk types the time instead
            return "pressed, not held"
        return "ticked"

    def list_choose(self, question: dict, label: str | None, duration: dict | None = None, *,
                    index: int | None = None, wire_question: Callable[[], str | None] | None = None) -> dict:
        """*Choose* (FR-006): none pre-picked; the radio named `label` picked; the *Keel will test* box
        read with the pick; the primary (*Continue*, or the stage's exit). Returns what it read.

        Spec 116 FR-1 (keel-web 149): the pick is by label (spec 104), and since Buyer and payer draws *Nobody else*
        LAST (the roles first) a position in `options` is not the served `pickedIndex` -- the drawn position is kept as
        `drawn_index` and the served one is read off the `PUT calibration/{vector}` the press sent (`served_index`,
        `writes`); the recall line (`choose-recall`) and the belief under each radio (`choose-belief`, drawn order) are
        read.

        Spec 117 FR-3 (keel-web 153): the intro over the list (`.corridor__intro`, `intro`) and the *Keel will test*
        box's last line (`keeltest-note`, Compatibility's alone) before and after the pick (`note_before`, `note`) are
        read; `_keel_test` itself is unchanged (the note is outside `.keeltest__t` and `.keeltest__b`).

        Spec 118 FR-2 (keel-web 155 T021, keel-cloud 182 FR-1): where the screen draws the founder's time beside the
        picked step (`duration-input`, Purchase friction's Choose), `duration` (`{count, unit}`, the entry's own) is typed
        into `duration-count` and picked in `duration-unit` before the press -- the save sends it as
        `SavedList.duration`; what the box read back is `seen["duration"]`, what the PUT carried `seen["duration_sent"]`.
        A screen that draws no box (a keel-web before 155) records `duration_drawn: False`.

        Spec 132 FR-10 (keel-web 168 FR-3): Buyer and payer's Choose is picked by `index` -- 1, the one option holding
        every role joined with *and*; 0, *Nobody else* -- never by a role's label; a list holding only *Nobody else*
        draws no radiogroup but a statement to confirm (`choose-confirm`, `choose-statement`, `confirm: True`), and
        Continue sends 0. FR-9 (keel-web 166 FR-2): on Purchase friction's Choose, between the pick and the time, the
        box holds its belief and bar -- the muted line (`keeltest-waiting`) read as `waiting`, with no `.keeltest__b`
        (`waiting_bar`) -- until the time is typed or *I'm not sure* is pressed."""
        name = question.get("dimension")
        said = f"option {index}" if index is not None else repr(label)
        with self._b.step(f"founder picks the one item strangers are asked about: {said} ({name})") as h:
            _wait_url(self.page, r"/choose")
            self.page.locator(f".listcheck [role=radiogroup], [data-testid={CHOOSE_CONFIRM_TESTID}]").first.wait_for(
                state="visible", timeout=20_000)
            self._shot(f"choose-{name}")
            confirm = self.page.get_by_test_id(CHOOSE_CONFIRM_TESTID)
            if confirm.count():
                # spec 132 FR-10 (keel-web 168 T006): a list holding only *Nobody else* is a statement to confirm
                return self._choose_confirm(question, h)
            group = self.page.locator(".listcheck [role=radiogroup]").first
            radios = group.get_by_role("radio")
            before = [radios.nth(i).get_attribute("aria-checked") for i in range(radios.count())]
            options = [_safe_text(lambda r=radios.nth(i): r.inner_text()).strip() for i in range(radios.count())]
            empty = self._keel_test()
            note_before = _first_text(self.page, f"[data-testid={KEEL_TEST_NOTE_TESTID}]")
            if index is not None:
                radios.nth(index).click()
                label = options[index] if index < len(options) else None
            else:
                group.get_by_role("radio", name=label, exact=True).click()
            drawn_duration = self.page.get_by_test_id(DURATION_INPUT_TESTID)
            # spec 132 FR-9 (keel-web 166 FR-2): the held Choose -- the muted line, and no bar, before the time
            if drawn_duration.count():
                try:
                    self.page.locator(f"[data-testid={KEEL_TEST_WAITING_TESTID}]").first.wait_for(
                        state="attached", timeout=3_000)
                except Exception:  # noqa: BLE001 - recorded: a page before keel-web 166 draws the bar at once
                    pass
            waiting = _first_text(self.page, f"[data-testid={KEEL_TEST_WAITING_TESTID}]") if drawn_duration.count() \
                else ""
            waiting_bar = _first_text(self.page, ".keeltest__b") if drawn_duration.count() else ""
            typed_duration = None
            if drawn_duration.count() and not duration:
                # spec 119 FR-3: the screen asks the founder's time and Continue waits for it -- an entry that names
                # none stops here by name, never on Continue's 30-second wait (21-codyco COMMERCIAL at revision 21)
                raise AssertionError(f"{name}'s Choose draws the founder's time box (Continue waits for it) and the "
                                     "entry names no time -- corpus revision 22 times every B2B back-test entry "
                                     "(keel-cloud 187 FR-4 (a)); a golden entry names none")
            unsure = None
            if duration and duration.get("unsure") and drawn_duration.count():
                # spec 130 (keel-cloud 199 FR-4): the founder's time *not sure* -- the page's own control, else (a
                # keel-web that draws none) the recorded time typed and the gap recorded. Spec 129 (keel-web 164 W6):
                # the control is drawn -- *I'm not sure* beside the time box, a button with `aria-pressed` -- so the
                # walker presses it; *not drawn, default typed* is the fallback for a keel-web before 164 alone
                box = self.page.get_by_test_id(DURATION_UNSURE_TESTID)
                unsure = "ticked" if box.count() else ("not drawn, default typed" if duration.get("default") else "not drawn")
                if box.count():
                    unsure = self._press_duration_unsure(box.first)
            if duration and drawn_duration.count() and unsure != "ticked":
                self.page.get_by_test_id(DURATION_COUNT_TESTID).first.fill(str(duration["count"]))
                self.page.get_by_test_id(DURATION_UNIT_TESTID).first.select_option(value=str(duration["unit"]))
                typed_duration = {"count": _value(self.page.get_by_test_id(DURATION_COUNT_TESTID).first),
                                  "unit": self.page.get_by_test_id(DURATION_UNIT_TESTID).first.input_value()}
            # spec 154 FR-0 (keel-web 186 FR-2): the asked line under the picked radio, once the writing line has left
            asked_line = self._choose_asked_line(owed=name in ASKED_LINE_KEYS)
            if asked_line.get("kind") is None and wire_question is not None and name in ASKED_LINE_KEYS:
                # past the ceiling with no line drawn: ONE GET of the calibration (the leg's) -- where the wire serves
                # the picked row's question, the page is reloaded (its own fresh read) and the line read once more; the
                # page's not drawing it before the reload is the leg's finding, never a stop
                served = wire_question()
                asked_line["wire"] = served
                if served:
                    self.page.reload(wait_until="load")
                    group = self.page.locator(".listcheck [role=radiogroup]").first
                    group.wait_for(state="visible", timeout=20_000)
                    radios = group.get_by_role("radio")
                    if index is not None:
                        radios.nth(index).click()
                    else:
                        group.get_by_role("radio", name=label, exact=True).click()
                    asked_line = {**self._choose_asked_line(owed=True), "wire": served, "after_reload": True}
            seen = {"screen": "choose", "frame": self.frame(), "options": options, "label": label,
                    "asked_line": asked_line,
                    **({"index": index} if index is not None else {}),
                    **({"waiting": " ".join(waiting.split()), "waiting_bar": waiting_bar}
                       if drawn_duration.count() else {}),
                    "duration_drawn": drawn_duration.count() > 0, "duration": typed_duration,
                    **({"duration_unsure": unsure} if unsure else {}),
                    "drawn_index": options.index(label) if label in options else None,
                    "picked_before": [i for i, c in enumerate(before) if c == "true"],
                    "test_before": empty, "test": self._keel_test(),
                    "prompt": _first_text(self.page, ".listcheck__title"),
                    "recall": " ".join(_first_text(self.page, f"[data-testid={CHOOSE_RECALL_TESTID}]").split()),
                    "beliefs": [" ".join(t.split()) for t in
                                self.page.locator(f"[data-testid={CHOOSE_BELIEF_TESTID}]").all_inner_texts()],
                    "intro": " ".join(_first_text(self.page, ".corridor__intro").split()),
                    "note_before": note_before,
                    "note": _first_text(self.page, f"[data-testid={KEEL_TEST_NOTE_TESTID}]")}
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot(f"choose-{name}"))
            with self._keeping("PUT", CALIBRATION_PUT) as writes:
                seen["primary"] = self._press_primary()
            seen["writes"] = [_request_row(r) for r in writes]
            seen["served_index"] = served_picked_index(seen["writes"], name)
            seen["duration_sent"] = sent_duration(seen["writes"], name)
            # spec 154 FR-0: what the Choose read of the asked line, in the step's own record
            h.record_wire({"pick": label if index is None else f"option {index}"},
                          {"asked_line": asked_line, "served_index": seen["served_index"]})
            return seen

    def _choose_asked_line(self, *, owed: bool = True) -> dict:
        """Spec 154 FR-0 (keel-web 186 FR-2, keel-cloud 245 FR-3): the line under the picked radio -- `kind` *asked*
        (`question` the served words), *as_written*, *writing* (the cap passed with the job still writing, recorded for
        the leg's one GET) or None (a list that is not asked: a keel-web before 186, or another dimension); `waited_s`
        how long the writing line was waited out (polled every `CHOOSE_ASKED_POLL_S`, capped `CHOOSE_ASKED_CAP_S`).
        `owed` False (a dimension outside `ASKED_LINE_KEYS`): no line is owed, so the page is read at once unless it
        draws the writing line -- the ceiling is never spent on a Choose that has no asked list."""
        writing = self.page.get_by_test_id(CHOOSE_ASKED_WRITING_TESTID)
        asked = self.page.get_by_test_id(CHOOSE_ASKED_TESTID)
        as_written = self.page.get_by_test_id(CHOOSE_ASKED_AS_WRITTEN_TESTID)
        started = time.monotonic()
        # the writing line waited out; a Choose that draws no line yet (the page re-reads the list once the Save's asked
        # job lands) is given the same ceiling to draw one, polled every 2 s
        while time.monotonic() - started < CHOOSE_ASKED_CAP_S * self.patience:
            if asked.count() or as_written.count():
                break
            if not owed and not writing.count():
                break
            self.page.wait_for_timeout(int(CHOOSE_ASKED_POLL_S * 1000))
        waited = round(time.monotonic() - started, 1)
        asked = self.page.get_by_test_id(CHOOSE_ASKED_TESTID)
        as_written = self.page.get_by_test_id(CHOOSE_ASKED_AS_WRITTEN_TESTID)
        if asked.count():
            return {"kind": "asked", "text": " ".join((asked.first.text_content() or "").split()),
                    "lead": " ".join(_first_text(asked.first, ".calib__asked-k").split()),
                    "question": " ".join(_first_text(asked.first, ".calib__asked-q").split()),
                    "id": asked.first.get_attribute("id"), "waited_s": waited}
        if as_written.count():
            return {"kind": "as_written", "text": " ".join((as_written.first.text_content() or "").split()),
                    "id": as_written.first.get_attribute("id"), "waited_s": waited}
        if writing.count():
            return {"kind": "writing", "text": " ".join((writing.first.text_content() or "").split()),
                    "role": writing.first.get_attribute("role"), "waited_s": waited}
        return {"kind": None, "waited_s": waited}

    def _choose_confirm(self, question: dict, h) -> dict:
        """Spec 132 FR-10 (keel-web 168 T006): Buyer and payer's Choose where the list holds only *Nobody else* -- no
        radiogroup; the recall line, the statement (`choose-statement`, `BUYER_PAYER_CONFIRM_ONLY`) and the belief
        (`choose-belief`) read; Continue pressed, which sends `pickedIndex` 0."""
        name = question.get("dimension")
        seen = {"screen": "choose", "frame": self.frame(), "confirm": True, "options": [], "index": 0,
                "label": NOBODY_ELSE_LABEL, "duration_drawn": False, "duration": None, "drawn_index": None,
                "picked_before": [], "test_before": self._keel_test(), "test": self._keel_test(),
                "prompt": None,
                "statement": " ".join(_first_text(self.page, f"[data-testid={CHOOSE_STATEMENT_TESTID}]").split()),
                "recall": " ".join(_first_text(self.page, f"[data-testid={CHOOSE_RECALL_TESTID}]").split()),
                "beliefs": [" ".join(t.split()) for t in
                            self.page.locator(f"[data-testid={CHOOSE_BELIEF_TESTID}]").all_inner_texts()],
                "intro": " ".join(_first_text(self.page, ".corridor__intro").split()),
                "note_before": "", "note": ""}
        h.capture_text("stage_screen", _text(self.page))
        h.add_screenshot(self._b.screenshot(f"choose-{name}"))
        with self._keeping("PUT", CALIBRATION_PUT) as writes:
            seen["primary"] = self._press_primary()
        seen["writes"] = [_request_row(r) for r in writes]
        seen["served_index"] = served_picked_index(seen["writes"], name)
        seen["duration_sent"] = None
        return seen

    # --------------------------------------------------------------------------------- persona

    def persona(self, decider: dict) -> dict:
        with self._b.step(f"founder says who decides to pay: {decider.get('kind')}") as h:
            _wait_url(self.page, r"/define/persona")
            # spec 090 FR-4 (keel-web 130 FR-1): the question names the WHO and the idea, so it is found by its shape
            group = self.page.get_by_role("radiogroup", name=PERSONA_QUESTION)
            group.wait_for(state="visible", timeout=20_000)
            pass_teaching_sheet(self.page, self._b.recorder, self.base, "opener", "COMMERCIAL")
            self._shot("persona")
            radio = PERSONA_SAME if decider["kind"] == "SAME_PERSON" else PERSONA_SOMEONE_ELSE
            seen_persona: dict = {"title_alone": False}

            def answer() -> None:
                group = self.page.get_by_role("radiogroup", name=PERSONA_QUESTION)
                if decider["kind"] == "SAME_PERSON":
                    group.get_by_role("radio", name=PERSONA_SAME).click()
                else:
                    group.get_by_role("radio", name=PERSONA_SOMEONE_ELSE, exact=True).click()
                    role_box = self.page.get_by_label(PERSONA_ROLE, exact=True)
                    if role_box.count():
                        role_box.fill(decider["role"])
                        title = self.page.get_by_label(PERSONA_TITLE)  # the label carries a hint span (One to five words.), so no exact match
                        if title.count():
                            # spec 064 FR-6 (keel-web 099): one to five words; the entry's own, else the role word
                            title.fill(decider.get("title") or decider["role"])
                    else:
                        # spec 175 FR-5 (keel-web 284 FR-9): the title alone -- the cloud derives *the {title}*
                        seen_persona["title_alone"] = True
                        self.page.get_by_label(PERSONA_TITLE_284).fill(decider.get("title") or decider["role"])

            # spec 155 FR-1: keel-web keys this screen on the persona's revision, so the gate's re-read draws it afresh
            # and drops a pick made under the line -- the gate is waited out before the pick, and once more before
            # Continue; a pick the re-read dropped is made again, as the founder would
            self._wait_for_the_gate(CONTINUE, _button(self.page, CONTINUE), enabled=False)
            answer()
            self._wait_for_the_gate(CONTINUE, _button(self.page, CONTINUE), enabled=False)
            radios = self.page.get_by_role("radiogroup", name=PERSONA_QUESTION)
            picked = radios.get_by_role("radio", name=radio, exact=True) if isinstance(radio, str) else \
                radios.get_by_role("radio", name=radio)
            if picked.count() and picked.first.get_attribute("aria-checked") != "true":
                self._b.recorder.note("founder picks who decides again: the screen was drawn afresh under keel-web's "
                                      "gate and the pick was gone", party="founder")
                answer()
            self._wait_for_the_gate(CONTINUE, _button(self.page, CONTINUE))
            _button(self.page, CONTINUE).click()
            self.page.get_by_text(KICKER_CONTEXT).first.wait_for(state="visible", timeout=20_000)
            text = _text(self.page)
            h.add_screenshot(self._b.screenshot("persona-set"))
            self._shot("persona-who-answers")
            self._wait_for_the_gate(CONTINUE, _button(self.page, CONTINUE))   # spec 155 FR-1
            _button(self.page, CONTINUE).click()
            _wait_url(self.page, r"/define/commercial/q/1")
            return {"text": text, "title_alone": seen_persona["title_alone"]}

    # ------------------------------------------------------------------- step 5: before people

    def word_pilot_and_lock(self, face: str | None = None, *, pilot: bool = True, pilot_yes: bool = True,
                            step: bool = False) -> dict:
        """Step 5 since keel-web 113 FR-2 (spec 073 FR-2): *A word from you* is hidden (`READY_WORD_SCREEN` off), so the
        step starts on its first visible screen -- *Offer a pilot?* (1 of 2; *The pilot* before keel-web 130), then L1
        *Who should ask {people} your questions?* (2 of 2): the carousel of faces on Keel's door (`face` tapped when
        given), one line on an account on its own AI -- and in the problem study (`pilot=False`, keel-web 109 FR-3) who
        asks alone, no counter. The word's own address is opened once and answers with that first screen
        (`ReadyRoute`'s redirect). Then *Lock and record {face}* / *Lock and write the questions*. Returns the counters,
        the landing and the redirect, the pilot's title, what L1 drew and the lock's receipt as keel-web received it
        (`LockReceipt`). The method keeps its name (its callers and stubs).

        Spec 114 FR-1 (keel-web 146 FR-2): the pilot screen is a pick -- `ready["pilot"]` holds what it drew on open
        (`_pilot_opened`; `step`: wait for the quoted first step, where the money is in scope and Commitment's step is
        stored) and the founder's pick (`pilot_yes`: *Yes, ask them*, else *No pilot*), the PUT /word it sent and the
        label Continue carried when pressed (`_pilot_pick`). Plain *Continue* is disabled there since 146."""
        with self._b.step("founder walks the last step from its first screen (no word), picks who asks, then locks") as h:
            first_screen = r"/define/ready/pilot" if pilot else r"/define/ready/interviewer"
            _wait_url(self.page, first_screen)
            landed = self.page.url
            # keel-web 113 FR-2: the word's address answers with the step's first visible screen
            self.page.goto(re.sub(r"/define/ready/[^/?#]+", "/define/ready/word", landed), wait_until="load")
            _wait_url(self.page, first_screen)
            ready: dict = {"landed": landed, "word_redirect": self.page.url}
            counter = self.page.get_by_test_id("before-counter")
            l1: dict = {}
            if not pilot:
                # spec 071 / keel-web 113 FR-2: the problem study asks no pilot question and draws no counter (no *1 of 1*)
                l1 = self.l1(face)
                # spec 155 FR-5: shot after l1's waits for the problem box and the plan's rows (keel-web 191 FR-1)
                self._shot("ready-interviewer")
                counters = [(c.text_content() or "").strip() for c in counter.all()]
            else:
                counter.wait_for(state="visible", timeout=20_000)
                self.page.locator("[data-testid=before-counter]", has_text="1 of 2").wait_for(timeout=10_000)
                first = (counter.text_content() or "").strip()
                # spec 090 FR-4 (keel-web 130 FR-3): the pilot screen's title, recorded (*Offer a pilot?*)
                ready["pilot_title"] = _first_text(self.page, "h1")
                # spec 114 FR-1 (keel-web 146 FR-2): read as it opens -- the quoted step where drawn, two cards
                # unticked, Continue held -- then the founder's pick, and *Continue · Yes* / *· No*
                ready["pilot"] = self._pilot_opened(step)
                h.add_screenshot(self._b.screenshot("pilot"))
                self._shot("ready-pilot")
                ready["pilot"].update(self._pilot_pick(pilot_yes))
                self.page.locator("[data-testid=before-counter]", has_text="2 of 2").wait_for(timeout=10_000)
                counters = [first, (counter.text_content() or "").strip()]
                l1 = self.l1(face)
                # spec 155 FR-5: shot after l1's waits for the problem box and the plan's rows (keel-web 191 FR-1)
                self._shot("ready-interviewer")
            ready["word_drawn"] = self.page.get_by_text("A word from you", exact=False).count()
            button = self.page.get_by_test_id("lock-and-record")
            try:
                # spec 155 FR-1: keel-web's gate waited out first; a lock disabled with no gate line keeps its 15 s
                self._wait_for_the_gate(None, button, timeout_ms=15_000)
            except GateStillDrawn:
                raise
            except Exception:  # noqa: BLE001 - spec 072 FR-1: a lock the page never offers (runs/DRIFT.md #95, closed)
                # the leg fails on it, the plan as served named; nothing is clicked and nothing locks on the wire
                h.add_screenshot(self._b.screenshot("lock-disabled"))
                return {"counters": counters, "receipt": {}, "l1": l1, "status": None, "disabled": True,
                        "button": _safe_text(lambda: button.inner_text()), "ready": ready}
            with self.page.expect_response(lambda r: r.request.method == "POST" and r.url.endswith("/lock"),
                                           timeout=30_000) as locked:
                button.click()
            try:
                receipt = locked.value.json()
            except Exception:  # noqa: BLE001 - a refused lock's body is the leg's to report
                receipt = {"status": locked.value.status, "text": _safe_text(lambda: locked.value.text())}
            l1["sent"] = locked.value.request.post_data_json
            status = locked.value.status
            if status >= 400:
                # spec 070 FR-1 (keel-cloud 131 FR-5): a refused lock (422 TEXT_REFUSED on an M5 word the repair turn did
                # not move) leaves the screen where it is; the leg reads the body and edits the idea card
                h.add_screenshot(self._b.screenshot("lock-refused"))
                return {"counters": counters, "receipt": receipt, "l1": l1, "status": status, "ready": ready}
            _wait_url(self.page, r"/interviews/sent|/people", timeout_s=60)       # keel-web 068: Sent
            h.add_screenshot(self._b.screenshot("locked-people"))
            return {"counters": counters, "receipt": receipt, "l1": l1, "status": status, "ready": ready}

    def _pilot_state(self) -> dict:
        """The pilot screen's cards and Continue as drawn now: each card's testid, words and `aria-checked`, and
        Continue's words and whether it is disabled."""
        pick = self.page.get_by_test_id(PILOT_PICK_TESTID)
        cards = [{"testid": b.get_attribute("data-testid"), "role": b.get_attribute("role"),
                  "text": " ".join((b.text_content() or "").split()),
                  "checked": b.get_attribute("aria-checked")}
                 for b in pick.locator("[role=radio]").all()]
        button = self.page.get_by_test_id(BEFORE_CONTINUE_TESTID)
        return {"cards": cards, "continue": {"text": _tc(button) or None,
                                             "disabled": button.first.is_disabled() if button.count() else None}}

    def _pilot_opened(self, step: bool) -> dict:
        """Spec 114 FR-1: the pilot screen as it opens (keel-web 146 FR-2) -- the radiogroup, the quoted first step
        (`step`: waited for, as the page draws it once the COMMERCIAL calibration is read; None where it never came),
        the two cards and Continue, and how many text boxes and checkboxes the screen draws (none since 146)."""
        self.page.get_by_test_id(PILOT_PICK_TESTID).wait_for(state="visible", timeout=20_000)
        first = self.page.get_by_test_id("pilot-first-step")
        if step:
            try:
                first.first.wait_for(state="visible", timeout=10_000)
            except Exception:  # noqa: BLE001 - a step the page never quoted is the leg's fault to name
                pass
        quoted = _tc(first) or None
        # the screen's card: the one that holds the cards (`section.ccard.before__card`)
        card = self.page.locator(".ccard", has=self.page.get_by_test_id(PILOT_PICK_TESTID)).last
        return {"group": {"role": self.page.get_by_test_id(PILOT_PICK_TESTID).first.get_attribute("role"),
                          "label": self.page.get_by_test_id(PILOT_PICK_TESTID).first.get_attribute("aria-label")},
                "step_line": quoted,
                "step": quoted[len(PILOT_FIRST_STEP):] if quoted and quoted.startswith(PILOT_FIRST_STEP) else None,
                "opened": self._pilot_state(),
                "textboxes": card.locator("textarea, input[type=text], input:not([type])").count(),
                "checkboxes": card.locator("input[type=checkbox], [role=checkbox]").count()}

    def _pilot_pick(self, yes: bool) -> dict:
        """Spec 114 FR-1: taps *Yes, ask them* (`yes`) or *No pilot*, waits for the card to read checked, keeps every
        `PUT /word` the pick sent (*No* waits for its answer; *Yes* is given `PILOT_SETTLE_MS` to send one it should
        not), then presses Continue -- *Continue · Yes* / *Continue · No* -- and waits for who asks. Returns the pick,
        the screen after it, the writes and the label pressed."""
        testid = pilot_testid(yes)
        writes: list = []

        def keep(request) -> None:
            if request.method == "PUT" and WORD_PATH.search(request.url.split("?")[0]):
                writes.append(request)

        self.page.on("request", keep)
        try:
            card = self.page.get_by_test_id(testid)
            if yes:
                card.click()
            else:
                try:
                    with self.page.expect_response(lambda r: r.request.method == "PUT"
                                                   and bool(WORD_PATH.search(r.url.split("?")[0])), timeout=15_000):
                        card.click()
                except Exception:  # noqa: BLE001 - a No that wrote nothing is the leg's fault to name
                    pass
            self.page.locator(f'[data-testid={testid}][aria-checked="true"]').wait_for(timeout=5_000)
            self.page.wait_for_timeout(PILOT_SETTLE_MS)
            after = self._pilot_state()
            button = self.page.get_by_test_id(BEFORE_CONTINUE_TESTID).first
            self._wait_for_the_gate(None, button, timeout_ms=10_000)          # spec 155 FR-1
            pressed = _tc(button)
            button.click()
            _wait_url(self.page, r"/define/ready/interviewer")
        finally:
            self.page.remove_listener("request", keep)
        return {"picked": "Yes" if yes else "No", "after": after, "pressed": pressed,
                "writes": [_request_row(r) for r in writes]}

    #: Spec 070 FR-1: the idea card's boxes on the Check screen (keel-web `IdeaCheck`: `idea-{line}`).
    IDEA_BOXES = {"how": "#idea-how", "howDecider": "#idea-howDecider", "belief": "#idea-belief"}

    def edit_idea_lines(self, project_id: str, edits: dict) -> dict:
        """Spec 070 FR-1 (keel-cloud 131 FR-5): after a refused lock, the founder opens the idea's Check screen
        (`define/solution/idea`), types each line's new words into its box (`edits`: {how | howDecider | belief: words};
        a box the screen does not draw is skipped and named) and presses Save -- the edit and the approval keel-web's
        `IdeaCheck` sends -- and the page moves on to the scope's next screen: the solution's first question, or who
        decides in the money-only study (spec 096 FR-1, keel-web 109 FR-3). Returns the lines as drawn before the edit,
        what was typed, the boxes not drawn, the primary's label and where Save landed (`landed`: `solution` /
        `persona`)."""
        with self._b.step(f"founder edits the idea card's {', '.join(edits)} line after the lock was refused; Save goes "
                          "on to the solution's first question, or to who decides in the money study") as h:
            self.page.goto(f"{self.base}/p/{project_id}/define/solution/idea", wait_until="load")
            self.page.locator("#idea-how").wait_for(state="visible", timeout=20_000)
            self.page.wait_for_function("() => (document.querySelector('#idea-how')?.value || '') !== ''",
                                        timeout=20_000)
            before = {line: _value(self.page.locator(box)) if self.page.locator(box).count() else None
                      for line, box in self.IDEA_BOXES.items()}
            typed, absent = {}, []
            for line, words in edits.items():
                box = self.page.locator(self.IDEA_BOXES[line])
                if not box.count():
                    absent.append(line)
                    continue
                box.fill(words)
                typed[line] = words
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot("idea-edited"))
            label = self._press_primary(SAVE)
            _wait_url(self.page, IDEA_SAVE_LANDS)
            return {"before": before, "typed": typed, "absent": absent, "primary": label,
                    "landed": idea_save_landing(self.page.url)}

    def relock(self, project_id: str) -> dict:
        """Spec 070 FR-1: the lock pressed again, on L1 (`define/ready/interviewer`, the screen it was refused on), after
        the idea card's edit. Returns the status and the receipt (or the refusal's body), waiting for *Sent* on a 2xx."""
        with self._b.step("founder locks again after editing the idea card") as h:
            self.page.goto(f"{self.base}/p/{project_id}/define/ready/interviewer", wait_until="load")
            button = self.page.get_by_test_id("lock-and-record")
            button.wait_for(state="visible", timeout=20_000)
            self._wait_for_the_gate(None, button)                          # spec 155 FR-1
            with self.page.expect_response(lambda r: r.request.method == "POST" and r.url.endswith("/lock"),
                                           timeout=30_000) as locked:
                button.click()
            try:
                receipt = locked.value.json()
            except Exception:  # noqa: BLE001 - a refused lock's body is the leg's to report
                receipt = {"status": locked.value.status, "text": _safe_text(lambda: locked.value.text())}
            status = locked.value.status
            if status < 400:
                _wait_url(self.page, r"/interviews/sent|/people", timeout_s=60)
                h.add_screenshot(self._b.screenshot("locked-people"))
            else:
                h.add_screenshot(self._b.screenshot("lock-refused-again"))
            return {"status": status, "receipt": receipt, "sent": locked.value.request.post_data_json}

    def l1(self, face: str | None = None) -> dict:
        """L1 as drawn (keel-web 069 FR-002): the title, the lead or the own-AI line, the carousel's faces and which is
        checked, the button's words and the main column's whole text (for the no-price rule). `face` is tapped."""
        main = self.page.locator(".corridor.before").first
        main.wait_for(state="visible", timeout=20_000)
        carousel = self.page.get_by_test_id("face-carousel")
        faces = []
        if carousel.count():
            if face:
                carousel.locator(f'[data-face="{face}"]').click()
                carousel.locator(f'[data-face="{face}"][aria-checked="true"]').wait_for(timeout=5_000)
            faces = [{"face": b.get_attribute("data-face"), "checked": b.get_attribute("aria-checked") == "true",
                      "text": " ".join((b.text_content() or "").split())}
                     for b in carousel.locator('button[role="radio"]').all()]
        button = self.page.get_by_test_id("lock-and-record")
        price = self.page.get_by_test_id("lock-price")
        if main.get_by_test_id("lock-sentence").count():
            # keel-web 191: the problem box and the plan's rows load after the frame (their own reads) -- waited for
            for testid in ("lock-problem", "lock-plan-row"):
                try:
                    main.get_by_test_id(testid).first.wait_for(state="visible", timeout=LOCK_PARTS_WAIT_MS)
                except Exception:  # noqa: BLE001 - not drawn: the step's assertion names it
                    pass
        foot = main.locator(".before__foot").first
        return {"title": _safe_text(lambda: main.locator("h1").first.inner_text()),
                "sub": _safe_text(lambda: main.locator(".ccard__sub").first.inner_text()) if main.locator(".ccard__sub").count() else "",
                # keel-web 191 FR-1: the lock screen's own parts
                "problem": main.get_by_test_id("lock-problem").count(),
                "problem_kicker": _first_text(main, "[data-testid=lock-problem]").split("\n")[0].strip()
                if main.get_by_test_id("lock-problem").count() else None,
                "plan_rows": main.get_by_test_id("lock-plan-row").count(),
                # the founder's own words the lock screen shows back (the problem as typed, the plan's beliefs) -- read
                # apart, so a rule about Keel's words on the screen (IM2: no price) reads the frame alone
                "problem_text": " ".join((main.get_by_test_id("lock-problem").first.text_content() or "").split())
                if main.get_by_test_id("lock-problem").count() else "",
                "plan_text": " ".join((main.get_by_test_id("lock-plan").first.text_content() or "").split())
                if main.get_by_test_id("lock-plan").count() else "",
                "sentence": " ".join(_first_text(main, "[data-testid=lock-sentence]").split()) or None,
                "price": button.get_attribute("data-price") if button.count() else None,
                "price_words": " ".join((price.first.text_content() or "").split()) if price.count() else None,
                "back": foot.get_by_role("link", name=BEFORE_BACK_WORD).count() if foot.count() else 0,
                "refusal": " ".join(_first_text(main, "[data-testid=lock-refusal]").split()) or None,
                "faces": faces, "carousel": carousel.count() > 0,
                "button": _safe_text(lambda: button.inner_text()) if button.count() else None,
                "switch": self.lock_switch(main),
                # spec 118 FR-4c(f) (keel-web 156 FR-1): *▶ Hear {Name} · 5 s* on both faces and the read-and-tap line
                # under them (`face-hear-line`, `send-later`), recorded for the readers and held where a step asks
                "hear_lines": [" ".join((t or "").split()) for t in
                               self.page.get_by_test_id("face-hear-line").all_inner_texts()],
                "send_later": _first_text(self.page, "[data-testid=send-later]") or None,
                "text": " ".join((main.text_content() or "").split())}

    def lock_switch(self, main=None) -> dict:
        """Spec 094 FR-2 (keel-web 132 FR-2): the lock card's switch as drawn -- how many (`drawn`: 0 where the server
        serves `recordOnSend: false`, the local stack's and production's screen), and the first one's label, its role,
        whether it is on (`checked`) and disabled. Read only: the harness never turns it off."""
        main = main if main is not None else self.page.locator(".corridor.before").first
        switches = main.get_by_test_id(RECORD_AT_LOCK)
        drawn = switches.count()
        if not drawn:
            return {"drawn": 0}
        first = switches.first
        box = first.locator("input[type=checkbox]").first
        return {"drawn": drawn, "label": " ".join((first.text_content() or "").split()),
                "role": box.get_attribute("role") if box.count() else None,
                "on": box.is_checked() if box.count() else None,
                "disabled": box.is_disabled() if box.count() else None}


# ------------------------------------------------------------------------------------ PeopleLinks

class PeopleLinks:
    """The People page after lock: one link per person, through keel-web's own two popups."""

    def __init__(self, page: Page, recorder: Recorder, base_url: str, *, patience: float = 1.0):
        self.page = page
        self.base = base_url.rstrip("/")
        self.patience = patience
        self._b = _BrowserStep(recorder, page, "founder")

    def open(self, project_id: str) -> None:
        """The People page's *Kinds of people* side, where the role cards are. Once anyone has been
        asked the page opens on *Who's been asked*, so the toggle is pressed when the cards are not
        there."""
        if not self.page.url.endswith(f"/p/{project_id}/people"):
            self.page.goto(f"{self.base}/p/{project_id}/people", wait_until="load")
        self.page.locator(".role, table.ppl").first.wait_for(state="visible",
                                                            timeout=60_000 * self.patience)
        if self.page.locator(".role").count() == 0:
            self.page.locator(".toggle button", has_text=re.compile("kinds", re.I)).click()
        self.page.locator(".role").first.wait_for(state="visible", timeout=20_000)

    def role_labels(self) -> list[str]:
        return _safe_all_texts(self.page, ".role .role__label")

    def specialist_link(self, project_id: str, role_label: str, person: str, about: str) -> str:
        with self._b.step(f"founder sends the questions to {person}") as h:
            self.open(project_id)
            card = self.page.locator(".role", has=self.page.locator(".role__label", has_text=role_label)).first
            card.get_by_role("button", name=SEND_THE_QUESTIONS, exact=True).click()
            dialog = self.page.get_by_role("dialog")
            dialog.get_by_label(SEND_NAME, exact=True).fill(person)
            about_box = dialog.locator("#send-about")
            if about_box.count():
                about_box.fill(about)
            dialog.get_by_role("button", name=SEND_NEXT).click()
            first = person.split()[0]
            dialog.get_by_role("button", name=f"Generate {first}'s link").click()
            box = dialog.locator(".linkbox").first
            box.wait_for(state="visible", timeout=20_000)
            url = _link_of(box)
            h.add_screenshot(self._b.screenshot(f"link-{first}"))
            dialog.get_by_role("button", name="Done", exact=True).click()
            dialog.wait_for(state="hidden", timeout=10_000)
            return url

    def commercial_link(self, project_id: str, role_label: str, person: str) -> str:
        with self._b.step(f"founder makes the decision-maker's link for {person}") as h:
            # runs/DRIFT.md #75: the commercial popup posts the revision of the page's last
            # `GET /overview` poll (every 4 s while an invitation is out), so a link made within a
            # poll of the previous one is refused CONCURRENCY. The page is reloaded first, the way a
            # founder who comes back to it has it.
            self.open(project_id)
            self.page.reload(wait_until="load")
            self.open(project_id)
            card = self.page.locator(".role", has=self.page.locator(".role__label", has_text=role_label)).first
            card.get_by_role("button", name=SEND_THE_QUESTIONS, exact=True).click()
            dialog = self.page.get_by_role("dialog")
            dialog.get_by_label(SEND_NAME, exact=True).fill(person)
            dialog.get_by_role("button", name=MAKE_THEIR_LINK, exact=True).click()
            box = dialog.locator(".linkbox").first
            box.wait_for(state="visible", timeout=20_000)
            url = _link_of(box)
            h.add_screenshot(self._b.screenshot(f"commercial-link-{person.split()[0]}"))
            dialog.get_by_role("button", name="Close", exact=True).click()
            dialog.wait_for(state="hidden", timeout=10_000)
            return url


def _link_of(box) -> str:
    text = _safe_text(lambda: box.inner_text())
    match = re.search(r"https?://\S+", text)
    if match:
        return match.group(0)
    for attr in ("value", "href"):
        found = box.locator(f"[{attr}]").first
        if found.count():
            return found.get_attribute(attr) or ""
    return text.strip()


# --------------------------------------------------------------------------------------- Interview

#: Spec 075 (keel-web 124 FR-1's latency rule): how long the walk holds a `late` item's follow-up call -- past the
#: beat the page waits for it (`BEAT_MS`, 2 s), so the page goes on and the rung stays owed for the end.
LATE_FOLLOW_UP_S = 3.5


def first_screens(interview: dict) -> list[str]:
    """Spec 101 FR-1: the screens a link opens with before its first item, in walking order -- keel-web
    `interviewAnswers.ts` `screensOf`'s head, read off the served interview alone:

    * ``condition`` -- the link's own screener, `Interview.condition`, wherever it is served, whatever the kind (keel-web
      127 FR-2 on the decision-maker's link; keel-web 145 FR-1 / keel-cloud 166 on the money study's person link, a FULL
      link with no gate); a FULL link with a gate asks its screener inside the gate (`gate.condition`), not here;
    * ``idea`` -- the decision-maker's idea card, `Interview.idea`, on a COMMERCIAL_LINK (D9);
    * ``gate`` -- a FULL link's gate;
    * ``reveal`` -- a FULL link's reveal where it comes before the first served part (`reveal_opens`): money alone on
      the person's own link (keel-cloud 133 FR-4: `reveal.afterPart` 0 -- *First, an idea, in three lines. Then a few
      questions on the money side.*). Elsewhere the reveal comes after its part, inside the items.

    The walk asks the first two before the gate and the reveal before the first item; an outside answer to the
    screener ends the link there."""
    kind = interview.get("kind")
    out = []
    if interview.get("condition"):
        out.append("condition")
    if kind == "COMMERCIAL_LINK" and interview.get("idea"):
        out.append("idea")
    if kind == "FULL" and interview.get("gate"):
        out.append("gate")
    parts = interview.get("parts") or []
    if kind == "FULL" and parts and reveal_opens(interview.get("reveal"), parts[0].get("part"), revealed=False):
        out.append("reveal")
    return out


def brand_plate_faults(plate: dict | None, typed: str | None, what_it_is: str | None) -> list[dict]:
    """Spec 125 FR-3 (keel-web 161 FR-1, `plateOf`): the idea check draws no plate before the name is typed; once named,
    the plate's mark is the name as typed (whitespace folded) and its line the stranger's -- keel-cloud's `IdeaLines.card`
    over `nameOf(name)` and `whatIs(whatItIs)` (`vs.idea_card`, `vs.idea_name_of`) -- with nothing focusable in it. No
    name typed (a served name, or no plate read) owes nothing."""
    from harness import vectors_script as vs                           # noqa: PLC0415
    if not plate or not typed:
        return []
    faults = []
    before, named = plate.get("before") or {}, plate.get("named") or {}
    if before.get("drawn"):
        faults.append({"plate before the name": before})
    if not named.get("drawn"):
        return faults + [{"no plate once named": named}]
    mark = " ".join(typed.split())
    line = vs.idea_card(vs.idea_name_of(typed), what_it_is)
    if named.get("mark") != mark:
        faults.append({"mark": named.get("mark"), "want": mark})
    if named.get("line") != line:
        faults.append({"line": named.get("line"), "want": line})
    if named.get("focusable"):
        faults.append({"focusable in the plate": named["focusable"]})
    return faults


def screener_of(interview: dict) -> dict | None:
    """Spec 100 (keel-web 145 FR-1 `conditionOf`, keel-cloud 166 FR-1): the screener a link asks, `{question, inCodes}`
    -- the gate's segment chip (`gate.condition`) where a gate is served, else the link's own `Interview.condition` (the
    decision-maker's, keel-cloud 145 FR-4b; the money study's person link, a FULL link with no gate); one per link,
    never two. None where the link asks none."""
    gate = interview.get("gate")
    if interview.get("kind") == "FULL" and gate:
        return gate.get("condition") or None
    return interview.get("condition") or None


def reveal_opens(reveal: dict | None, part: int | None, *, revealed: bool) -> bool:
    """Spec 101 FR-1 (keel-web `screensOf`, spec 109 FR-5): the reveal is walked before `part` when it was not walked yet
    and `part` comes after the part it follows -- before part 3 on money alone (`afterPart` 0), before the first part
    after an unserved one. After its own part it is walked there, as before (`Interview._items`)."""
    if not reveal or revealed or part is None:
        return False
    after = reveal.get("afterPart")
    return isinstance(after, int) and int(part) > after


class Interview:
    """The stranger's `/i/{token}` (keel-web 064): one screen at a time, every word as served. `walk`
    takes the interview as the wire served it (to read the labels of the option ids a pick names) and
    the person's answers; it records what each screen drew (`screens`) for the scenario to judge."""

    def __init__(self, page: Page, recorder: Recorder):
        self.page = page
        self._b = _BrowserStep(recorder, page, "participant")
        self.seen: list[str] = []
        self.screens: list[dict] = []
        self.unanswered: list[dict] = []
        self.closed_price: list[dict] = []   # keel-web 106 FR-9: up-front-then prices closed on the first screen
        self.retried: list[dict] = []
        #: Spec 062 FR-3: the back-test's camera for this person's screens (one person a link), or None.
        self.camera = None

    def _shot(self, slug: str) -> None:
        if self.camera is not None:
            self.camera(slug)

    def _keep(self) -> None:
        text = _screen_text(self.page, "div.iv-page") or _screen_text(self.page, "body")
        if text and (not self.seen or self.seen[-1] != text):
            self.seen.append(text)

    def _main(self):
        return self.page.locator("main").first

    def open(self, url: str) -> None:
        with self._b.step("the stranger opens their link") as h:
            self.page.goto(url, wait_until="load")
            _button(self.page, IV_BEGIN).wait_for(state="visible", timeout=20_000)
            self._keep()
            h.add_screenshot(self._b.screenshot("interview-intro"))
            self._shot("intro")

    def walk(self, person, interview: dict, wire_answers: dict, *, follow_up: str | None = None,
             speak: str | None = None, follow_up_rung: str | None = None,
             lines: Callable[[str], str | None] | None = None, late=(), begin: str | None = None) -> dict:
        """Begin, the decision-maker's idea screen, the gate, every item and the reveal, *Send my
        answers*; returns the body the page POSTed, the done screen's heading and what every screen drew.
        `wire_answers` is `{itemId: ItemAnswer}` -- what this person answers, already re-expressed as the
        wire takes it.

        Spec 051 (keel-web 076, keel-cloud 103), as spec 075 has it (keel-web 124, keel-cloud 142): *Next* on an item
        whose dimension is a rung the link walks posts the answers so far, with `asked`, to `POST .../interview/
        follow-up` (never after a gate No; no call once two were asked); a rung on that item opens its follow-up right
        then, any other goes on. *Send my answers* posts once more (not raced): a rung on the last item is
        asked on the spot, any other at the end -- every one under *One more thing* (keel-web 126) -- and after a follow-up on the last item the end is
        asked once more while fewer than two were. On each follow-up `lines(rung)` is typed and *Continue* pressed --
        None presses *Skip this one* (not sent, still asked). `follow_up` / `follow_up_rung` are the one-line form: the
        line typed on its rung (any rung, when none is named). Every route call is kept (`follow_up_routes`, in order)
        and every follow-up screen (`follow_ups`). `late` (spec 075): the items whose *Next* call is held past the beat
        (`LATE_FOLLOW_UP_S`) -- the page goes on, and the rung is the end's to ask. `speak` drives the story's box (`SpeakOrTypeBox`, through `text_seam`): "quiet" or "done" -- the story
        typed, then *Speak*, a sound, and the take ended by the 4 s quiet or by *Done* (T1 -> T4); "refused" -- *Speak*
        on a refused microphone (T6), then typed. What the route answered, the screen drew and the box did is kept.
        `begin` (spec 092): the test id of the control that starts the written interview instead of *Begin* -- on a
        Let-them-choose link the intro's *Answer in writing* (`choice-write`), which is keel-web 131's Begin and hands
        over to the written interview at its first screen. Spec 101 FR-1: the screens before the first item are
        `first_screens`' -- the screener wherever `condition` is served, the idea card on the decision-maker's link, the
        gate, and on money alone's person link (no gate) the reveal, which is the idea card there."""
        page = self.page
        self.route: dict = {}
        self.follow_up_seen: dict | None = None
        self.follow_ups_seen: list[dict] = []
        if lines is None:
            def lines(rung: str, _line=follow_up, _for=follow_up_rung) -> str | None:   # noqa: E306
                return _line if _line and (_for is None or rung == _for) else None
        self._lines = lines
        self._line_for = follow_up_rung
        self.speak_seen: dict | None = None
        self._transcribe_responses: list = []
        self._route_responses: list = []
        self._responded = False
        self._late_items = set(late or ())
        #: Spec 118 FR-2: the pointed-back questions drawn (Ability to pay, keel-cloud 181's `askedAfter`).
        self.pointed_back: list[dict] = []
        self._hold_next = False
        if self._late_items:
            page.route("**/interview/follow-up", self._held_route)
        page.on("response", self._keep_transcribe)
        with self._b.step(f"{person.person} answers the interview, screen by screen") as h:
            self.consent = {"heading": _first_text(page, "section.iv-consent h2"),
                            "text": _first_text(page, "section.iv-consent p")}
            # Spec 044 call 150: wait for the answer's own response, not the request leaving the browser -- the last
            # decision-maker's done screen is not a heading of its own, so the walk returned while the POST was in
            # flight and the standings read the project before it landed (S-006, n 7 of 8, once).
            with page.expect_response(lambda r: r.request.method == "POST"
                                      and r.url.endswith("/interview/response"),
                                      timeout=120_000) as answered:
                if begin:
                    page.get_by_test_id(begin).click()
                else:
                    _button(page, IV_BEGIN).click()
                inside = True
                opening = first_screens(interview)
                if "condition" in opening:
                    # spec 076 FR-4 (keel-cloud 145 FR-4b, keel-web 127 FR-2): the decision-maker's screener, its own
                    # screen before the idea; outside, Continue sends `outsideSegment` alone and lands on the exit.
                    # Spec 101 FR-1 / spec 100 (keel-cloud 166, keel-web 145): the money study's person link (FULL, no
                    # gate) asks it the same, before the reveal; outside, the exit and nothing else
                    inside = self._condition(person, interview["condition"])
                if inside and "idea" in opening:
                    self._idea()
                gate = interview.get("gate")
                if gate:
                    self._gate(person, gate, interview.get("occasion"), speak=speak)
                # spec 076 FR-5 (keel-web 127 FR-3): a story chip ends the interview at the gate, as a No does
                if inside and (gate is None or (person.recency and getattr(person, "in_segment", True)
                                                and not getattr(person, "anchor_chip", None))):
                    self._items(interview, wire_answers)
                    self._end_follow_ups(interview)
            body = answered.value.request.post_data_json
            status = answered.value.status
            page.get_by_role("heading", level=1).first.wait_for(state="visible", timeout=20_000)
            self._keep()
            heading = _safe_text(lambda: page.get_by_role("heading", level=1).first.inner_text())
            # spec 071 (keel-cloud 133 FR-4, keel-web 109 call 11): the thank-you's pilot box, drawn or not
            pilot_box = page.locator("input[type=checkbox], [role=checkbox]").count()
            # spec 073 FR-2 (keel-web 113 FR-2): no founder's word -- the done screen's word section, drawn or not
            word_drawn = page.locator(".iv-done__word").count()
            # the thank-you, or the gate's exit (`ExitScreen`: *That's it.*, the same `.iv-done` box) -- a No, or outside
            done_screen = page.locator("main.iv-body .iv-done").count() > 0 and heading.strip() != INTERVIEW_DONE_TITLE
            h.add_screenshot(self._b.screenshot(f"interview-done-{person.person.split()[0]}"))
            self._shot("done")
            if self.speak_seen and self.speak_seen.get("how") in ("quiet", "done"):
                # spec 075 FR-5 (keel-web 126 FR-4): the boxes kept the microphone; the page lets it go on done
                self.speak_seen["released_at_done"] = self._released_on_done()
            page.remove_listener("response", self._keep_transcribe)
            return {"body": body, "status": status, "done": heading, "pilot_box": pilot_box, "word_drawn": word_drawn,
                    "done_screen": done_screen,
                    "seen": list(self.seen),
                    "screens": list(self.screens), "unanswered": list(self.unanswered), "closed_price": list(self.closed_price), "retried": list(self.retried), "follow_up_route": self.route, "follow_up": self.follow_up_seen,
                    "follow_up_routes": self._routes(), "follow_ups": list(self.follow_ups_seen),
                    # spec 119 FR-2: the pointed-back questions the walk met, the written one per person
                    "pointed_back": list(self.pointed_back),
                    "late": sorted(self._late_items),
                    "speak": self.speak_seen, "transcribed": self._transcribed(), "consent": self.consent}

    def _released_on_done(self, *, timeout_s: float = 5) -> int:
        """The seam's count of the microphone's releases once the done screen shows (the page's effect runs after the
        render): waited for to move past the take's, or read as it stands at the timeout."""
        box = ivs.SpeakBox(self.page, "main")
        before = ((self.speak_seen or {}).get("counts") or {}).get("released") or 0
        end = time.monotonic() + timeout_s
        released = box.counts().get("released") or 0
        while released <= before and time.monotonic() < end:
            self.page.wait_for_timeout(100)
            released = box.counts().get("released") or 0
        return released

    def _keep_transcribe(self, response) -> None:
        """Every `transcribe` the page sent (the box's recorded take), every follow-up route call (spec 075) and the
        response's own POST: kept as the response, read after (a body read inside an event handler would wait on the
        handler itself)."""
        if response.request.method != "POST":
            return
        url = response.url.split("?")[0]
        if url.endswith("/interview/transcribe"):
            self._transcribe_responses.append(response)
        elif url.endswith("/interview/follow-up"):
            self._route_responses.append(response)
        elif url.endswith("/interview/response"):
            self._responded = True

    def _held_route(self, route) -> None:
        """Spec 075: the one call after a `late` item, held past keel-web's beat before it goes; every other as it is."""
        if self._hold_next:
            self._hold_next = False
            time.sleep(LATE_FOLLOW_UP_S)
        route.continue_()

    def _routes(self) -> list[dict]:
        """Spec 075: every follow-up route call, in order -- what was sent (`answers`, `asked`), the status, the body."""
        return [self._route(r) for r in self._route_responses]

    @staticmethod
    def _route(response) -> dict:
        return {"status": response.status, "body": _json_body(response) if response.status == 200 else {},
                "sent": response.request.post_data_json}

    def _transcribed(self) -> list[dict]:
        out = []
        for response in self._transcribe_responses:
            body = response.request.post_data_json or {}
            got = _json_body(response)
            out.append({"itemId": body.get("itemId"), "maxSeconds": body.get("maxSeconds"),
                        "mimeType": body.get("mimeType"), "language": body.get("language"),
                        "window": body.get("window"),                      # spec 176 FR-1 (keel-cloud 292)
                        "status": response.status, "text": got.get("text")})
        return out

    def _follow_up_screen(self, on: str | None) -> dict:
        """Spec 075 (keel-web 124 FR-1..FR-3; 076 FR-3): one follow-up screen, as drawn -- the kicker (*One more thing*
        on the spot and at the end, keel-web 126 FR-5), the cloud's question as `h1.iv-q`, the note, the box and its hint (*The
        only extra question.* only on the end's with none asked before it), *Continue* off while empty, *Skip this one*
        -- then `lines(rung)` typed and *Continue*, or (no line) *Skip this one*. `on` is the item it was asked right
        after (None at the end); the rung is the last route call's that answered 200."""
        page = self.page
        screen = page.get_by_test_id("iv-follow-up")
        screen.wait_for(state="visible", timeout=20_000)
        self._keep()
        self._shot(f"follow-up-{len(self.follow_ups_seen) + 1}")
        box = ivs.SpeakBox(page, "[data-testid=iv-follow-up]")
        cont = _button(page, IV_CONTINUE)
        asked = next((self._route(r) for r in reversed(self._route_responses) if r.status == 200), {})
        route = asked.get("body") or {}
        self.route = asked
        drawn = {"on": on, "kicker": _first_text(screen, ".iv-kicker"), "question": _first_text(screen, "h1.iv-q"),
                 "note": _first_text(screen, ".iv-note"), "box": box.read(),
                 "continue_enabled_empty": cont.is_enabled(),
                 "skip": _tc(screen.get_by_test_id("iv-follow-up-skip")),
                 "textarea_label": screen.locator("textarea").first.get_attribute("aria-label"),
                 # keel-web 124: *The only extra question.* only on the end's follow-up with none asked before it
                 "only": ivs.FOLLOW_UP_HINT in _tc(screen),
                 "rung": route.get("dimension"), "route": asked}
        self.screens.append({"screen": "follow_up", **{k: drawn[k] for k in ("on", "kicker", "question", "note")}})
        served_rung = route.get("dimension")
        line = self._lines(served_rung) if served_rung else None
        # a person's line was written for one rung (the entry's own words on the harness's owed question); when the
        # route asked another rung, the line would answer a question it was not written for -- skipped instead, and
        # the record says so (the judges of 18-careforce found Commitment answers filed under Purchase friction)
        if self._line_for and served_rung and served_rung != self._line_for:
            drawn["line_for"] = self._line_for
            line = None
        line = distinct_follow_up(line, [f.get("typed") for f in self.follow_ups_seen])
        if line is None and served_rung and self._lines(served_rung):
            # spec 118 FR-4d (keel-cloud 180 not foreseen 3): the entry carries one why a person; a second follow-up
            # (spec 142) never gets the first one's words again -- it is skipped, so no quote is filed twice
            drawn["said_already"] = True
        if line:
            screen.locator("textarea").first.fill(line)
            drawn["continue_enabled_typed"] = cont.is_enabled()
            drawn["did"] = "typed"
            drawn["typed"] = line
            cont.click()
        else:
            drawn["did"] = "skipped"
            screen.get_by_test_id("iv-follow-up-skip").click()
        self.follow_ups_seen.append(drawn)
        self.follow_up_seen = drawn
        return drawn

    def _after_follow_up(self, drawn: dict, *, timeout_s: float = 20) -> None:
        """Spec 075: the page off the follow-up screen it just answered -- another screen, another question, or the
        response sent."""
        page = self.page
        end = time.monotonic() + timeout_s
        while time.monotonic() < end:
            if self._responded or page.get_by_test_id("iv-follow-up").count() == 0:
                return
            if _first_text(page, "[data-testid=iv-follow-up] h1.iv-q") != drawn.get("question") \
                    or _first_text(page, "[data-testid=iv-follow-up] .iv-kicker") != drawn.get("kicker"):
                return
            page.wait_for_timeout(100)
        raise AssertionError(json.dumps({"stayed on the follow-up": drawn.get("question"), "url": page.url}))

    def _end_follow_ups(self, interview: dict, *, timeout_s: float = 30) -> None:
        """Spec 075 (keel-web 124 FR-1 / FR-2): after *Send my answers* -- every follow-up the page opens (a rung on the
        last item on the spot, then the end's), each answered, until the response goes."""
        page = self.page
        for _ in range(ivs.MAX_FOLLOW_UPS + 1):
            end = time.monotonic() + timeout_s
            while time.monotonic() < end and not self._responded and not page.get_by_test_id("iv-follow-up").count():
                page.wait_for_timeout(100)
            if self._responded or not page.get_by_test_id("iv-follow-up").count():
                return
            last = self._last_item_dimension(interview)
            # spec 075 FR-5 (keel-web 126 FR-5): one kicker now, so the screen asked on the spot is told from the end's
            # by its rung -- the last item's own (a rung is asked once, so the end's is another)
            asked = next((self._route(r) for r in reversed(self._route_responses) if r.status == 200), {})
            rung = (asked.get("body") or {}).get("dimension")
            drawn = self._follow_up_screen(last if rung is not None and rung == last else None)
            self._after_follow_up(drawn)

    @staticmethod
    def _last_item_dimension(interview: dict) -> str | None:
        items = [i for part in interview.get("parts") or [] for i in part.get("items") or []]
        return items[-1].get("dimension") if items else None

    def opt_in_to_pilot(self, interview: dict) -> None:
        label = ((interview.get("done") or {}).get("pilot") or {}).get("label")
        if not label:
            return
        # Wait for the pilot's 204, not just the request leaving the browser (spec 043 call 147): the tick is a
        # project write, and on staging the founder's next move (the #84 reading) raced it -- the reading captured
        # the revision before the tick and failed STATE_CONFLICT. Locally the tick always landed first.
        with self.page.expect_response(lambda r: r.request.method == "POST" and r.url.endswith("/interview/pilot"),
                                       timeout=20_000) as ticked:
            self.page.get_by_role("checkbox", name=label, exact=True).click()
        assert ticked.value.status == 204, f"the pilot tick answered {ticked.value.status}"

    def _idea(self, screen: str = "idea") -> None:
        """D9 (keel-web 064 FR-007): the decision-maker's link opens with the idea's three lines -- and, since keel-web 109
        FR-5 (keel-cloud 133 FR-6, `Idea.problem`), the problem in one sentence above the card (`reveal-problem`).
        Spec 101 FR-1: the same screen opens the money study's person link (`screen="reveal"`, keel-web's name for it
        there: the served `reveal` with `afterPart` 0, keel-cloud 133 FR-4), recorded under that name."""
        page = self.page
        _button(page, IV_CONTINUE).wait_for(state="visible", timeout=20_000)
        self._keep()
        self._shot(screen)
        problem = page.locator("main.iv-body [data-testid=reveal-problem]")
        self.screens.append({"screen": screen, "kicker": _first_text(page, ".iv-kicker"),
                             "card": _first_text(page, ".iv-card"),
                             "question": _first_text(page, "h1.iv-q"),
                             "problem": _tc(problem) if problem.count() else None})
        _button(page, IV_CONTINUE).click()

    def _condition(self, person, condition: dict) -> bool:
        """Spec 076 FR-4 (keel-web 127 FR-2, keel-cloud 145 FR-4b): the decision-maker's screener, the link's first
        screen after Begin (`[data-testid=condition-screen]`): the served question as the screen's `h1.iv-q`, Yes / No as
        a radiogroup named by it, *Continue* off until one is picked, no kicker (none is served) -- answered inside for a
        person in the people the founder described, else the other answer; then *Continue*. True when inside (the walk
        goes on to the idea); what the screen drew is kept."""
        page = self.page
        screen = page.get_by_test_id("condition-screen").first
        screen.wait_for(state="visible", timeout=20_000)
        self._keep()
        self._shot("condition")
        inside_codes = list(condition.get("inCodes") or [])
        in_segment = getattr(person, "in_segment", True)
        code = inside_codes[0] if in_segment else next(c for c in ("YES", "NO") if c not in inside_codes)
        cont = _button(page, IV_CONTINUE)
        drawn = {"screen": "condition", "question": _first_text(screen, "h1.iv-q"),
                 "kicker": _first_text(screen, ".iv-kicker") or None,
                 "options": _safe_all_texts(screen, "[role=radio]"), "continue_before": cont.is_enabled(),
                 "back": page.get_by_role("button", name="Back", exact=True).count(), "answered": code,
                 "outside": not in_segment}
        page.get_by_role("radiogroup", name=condition.get("question"), exact=True).get_by_role(
            "radio", name=IV_CHIP_WORD[code], exact=True).click()
        drawn["continue_after"] = cont.is_enabled()
        self.screens.append(drawn)
        cont.click()
        return in_segment

    def _gate(self, person, gate: dict, occasion: str | None, *, speak: str | None = None) -> None:
        """The gate (keel-web 064; spec 064 FR-4 / 4c, keel-web 096 / 099): the segment chip first where the gate serves
        `condition` (`[data-testid=segment-chip]`, a radiogroup named by its question, Yes / No) -- answered inside
        for a person in the segment, else the other answer, which hides the gate and sends `outsideSegment` on
        Continue; then the gate's Yes / No (the No reads the served `noLabel`), and on a Yes the story, its chip (*I
        can't recall one particular {occasion}*, or *I'd rather not say*) or the box. What the screen drew is kept."""
        page = self.page
        condition = gate.get("condition") or None
        chip_seen = None
        if condition:
            chip = page.get_by_test_id("segment-chip").first
            chip.wait_for(state="visible", timeout=20_000)
            inside = list(condition.get("inCodes") or [])
            code = inside[0] if getattr(person, "in_segment", True) else next(
                c for c in ("YES", "NO") if c not in inside)
            group = page.get_by_role("radiogroup", name=condition.get("question"), exact=True)
            chip_seen = {"question": _first_text(chip, "h2.iv-q"), "answered": code,
                         "options": _safe_all_texts(chip, "[role=radio]")}
            self._keep()
            self._shot("segment-chip")
            group.get_by_role("radio", name=IV_CHIP_WORD[code], exact=True).click()
            if not getattr(person, "in_segment", True):
                self.screens.append({"screen": "gate", "kicker": _first_text(page, ".iv-kicker"), "chip": chip_seen,
                                     "question": None, "chips": [], "outside": True})
                _button(page, IV_CONTINUE).click()
                return
        group = page.get_by_role("radiogroup", name=gate["question"], exact=True)
        group.wait_for(state="visible", timeout=20_000)
        self._keep()
        self._shot("gate")
        no = gate.get("noLabel") or IV_NO
        group.get_by_role("radio", name=IV_YES if person.recency else no, exact=True).click()
        chips = []
        if person.recency:
            chips = _safe_all_texts(page, ".iv-story .iv-chips button")
            if person.anchor_chip == "RATHER_NOT_SAY" and GATE_RATHER_NOT_SAY in [c.strip() for c in chips]:
                _button(page, GATE_RATHER_NOT_SAY).click()
            elif person.anchor_chip:
                _button(page, gate_chip_word(occasion)).click()
            elif person.story and speak:
                self._speak_story(person.story, speak)
            elif person.story:
                page.locator("textarea").first.fill(person.story)
        self.screens.append({"screen": "gate", "kicker": _first_text(page, ".iv-kicker"),
                             "question": _first_text(page, "h1.iv-q"), "chips": chips, "chip": chip_seen,
                             "options": _safe_all_texts(group, "[role=radio]")})
        _button(page, IV_CONTINUE).click()

    def _speak_story(self, story: str, how: str) -> None:
        """Spec 051 FR-5 (keel-web 076 FR-6..FR-8, design §6): the story's box, T1 -> T4 through the seam's recorder --
        idle (nothing asked of the microphone yet), the story typed, *Speak* tapped (the microphone asked for now), the
        listening card (the waveform, the clock, Cancel, Done; Continue off), a sound, then the take ended by the 4 s
        quiet (`how` "quiet") or by *Done* ("done"); *Writing it down…* (the recorder's stop held so it can be read), and
        the transcript appended with the caret at the end, *Heard you.*, the pill *Add more*. "refused": *Speak* on a
        refused microphone -- typing only (T6) -- then the story typed. Spec 075 FR-5 (keel-web 126 FR-4): between the
        tap and T2 the box is *asking* (the seam holds the permission sheet until `grant`); the page's releases are
        read again on the done screen (`released_at_done`, the walk's end)."""
        page = self.page
        box = ivs.SpeakBox(page, "main")
        out: dict = {"how": how}
        cont = _button(page, IV_CONTINUE)
        box.wait_state("idle")
        out["t1"] = box.read()
        out["before_pill"] = box.counts()
        if how == "refused":
            box.tap()
            out["t6"] = box.wait_state("typing-only")
            out["t6_pill"] = page.locator("main .sot [data-testid=iv-mic]").count()
            out["after_pill"] = box.counts()
            page.locator("main .sot textarea").first.fill(story)
            out["value"] = box.read()["value"]
            self.speak_seen = out
            return
        page.locator("main .sot textarea").first.fill(story)
        out["typed"] = story
        box.tap()
        # spec 075 FR-5 (keel-web 126 FR-4): the tap is *asking* while the permission sheet is up -- the seam holds it
        # (`text_seam(held=True)`) -- its line and Cancel, no waveform, no clock, nothing recorded, Continue off; then
        # granted, and *listening* once the recorder runs
        out["asking"] = box.wait_state("asking")
        # read three times across 600 ms, as while listening: Continue goes off through the box's state a render after
        # the card is drawn (`onBoxState`, D-02 of spec 051)
        out["continue_while_asking"] = []
        for _ in range(3):
            out["continue_while_asking"].append({"enabled": cont.is_enabled(), "at": box.now()})
            page.wait_for_timeout(200)
        out["continue_enabled_asking"] = out["continue_while_asking"][-1]["enabled"]
        out["asking"] = box.read()
        out["asking_counts"] = box.counts()
        box.grant()
        out["t2"] = box.wait_state("listening")
        page.locator("main [data-testid=iv-listening] [data-testid=ai-mic-on]").first.wait_for(
            state="attached", timeout=10_000)
        out["t2"] = box.read()
        # read three times across 600 ms: the screen's Continue goes off through the box's state (`onBoxState`)
        out["continue_while_listening"] = []
        for _ in range(3):
            out["continue_while_listening"].append({"enabled": cont.is_enabled(),
                                                    "disabled": cont.get_attribute("disabled"), "at": box.now()})
            page.wait_for_timeout(200)
        out["continue_enabled_listening"] = out["continue_while_listening"][-1]["enabled"]
        out["after_pill"] = box.counts()
        box.hold_stop()
        out["sound_at"] = box.speak()
        out["clock_speaking"] = box.read()["clock"]
        if how == "done":
            out["done_at"] = box.now()
            box.done()
        else:
            out["quiet_at"] = box.quiet()
        out["t3"] = box.wait_state("writing", timeout_s=15)
        out["writing_at"] = box.now()
        box.release_stop()
        out["t4"] = box.wait_state("heard", timeout_s=20)
        page.wait_for_timeout(150)                      # the caret is put after the words on the next render
        out["t4"] = box.read()
        out["counts"] = box.counts()
        self.speak_seen = out
    def _items(self, interview: dict, wire_answers: dict) -> None:
        page = self.page
        parts = interview.get("parts") or []
        reveal = interview.get("reveal") or {}
        revealed = False
        for p_index, part in enumerate(parts):
            if interview.get("kind") == "FULL" and reveal_opens(reveal, part.get("part"), revealed=revealed):
                # spec 101 FR-1 (keel-cloud 133 FR-4, keel-web `screensOf`): money alone on the person's own link opens
                # with the idea card (`reveal.afterPart` 0) -- the problem's sentence, the card, the bridge, Continue
                self._idea(screen="reveal")
                revealed = True
            # spec 118 FR-2 (keel-cloud 181, keel-web 155 T020): an item served `askedAfter` (Ability to pay on a chain
            # price) is drawn only after a Price answer at or above the founder's price, with that answer's own question
            # -- any other answer skips it, so the walk does too (`vs.asked_after`)
            items = _asked_items(part.get("items") or [], wire_answers)
            for i_index, item in enumerate(items):
                page.locator("h1.iv-q").first.wait_for(state="visible", timeout=20_000)
                self._keep()
                self._shot(f"part{part.get('part')}-{item.get('dimension')}")
                answer = wire_answers.get(item.get("itemId"))
                stem = _first_text(page, "h1.iv-q") or ""
                pointed = _pointed_back(item, wire_answers)
                if pointed:
                    self.pointed_back.append({"dimension": item.get("dimension"), "question": pointed, "drawn": stem})
                if item.get("text") and stem.strip() and stem.strip() not in (str(item.get("text")).strip(),
                                                                              str(pointed or "").strip()):
                    # the page is not on the item the walk is about to answer: name both, instead of a click that
                    # times out on a chip or radio the screen never drew
                    raise AssertionError(json.dumps({"walk_item": item.get("dimension"), "walk_stem": item.get("text"),
                                                     "page_stem": stem, "url": page.url}))
                first_ask = self._item_screen(item) if item.get("control") == PICK_ONE_THEN_ONE else None
                if answer is not None:
                    self._answer(item, answer)
                elif item.get("escape"):
                    # a back-test person whose file says nothing on an item the link asks (13-aircaps, Naomi Adler on
                    # Ability to pay): the page cannot move on unanswered, so they take the item's escape, and the walk
                    # names it -- the entry's author sees it in the findings rather than the run stopping here
                    self._answer(item, {"chip": str((item.get("escape") or {}).get("code") or "").upper()})
                    self.unanswered.append({"dimension": item.get("dimension"), "took": (item.get("escape") or {}).get("label"),
                                            "code": str((item.get("escape") or {}).get("code") or "").upper(),
                                            "itemId": item.get("itemId")})
                if first_ask is not None:
                    # spec 089 FR-3: the screen as the first ask drew it (the question, the list, *None of these*),
                    # and what the second ask drew after the first tap
                    first_ask["second_ask"], self._second_ask_seen = self._second_ask_seen, None
                    self.screens.append(first_ask)
                else:
                    self.screens.append(self._item_screen(item))
                last = p_index == len(parts) - 1 and i_index == len(items) - 1
                if last:
                    # keel-web 076 FR-1, 124 FR-2: the last *Send my answers* posts the answers to the follow-up route
                    # first -- while fewer than two were asked and the link walks rungs; the follow-ups it opens are
                    # `_end_follow_ups`' to answer
                    if (interview.get("followUps") or []) and len(self.follow_ups_seen) < ivs.MAX_FOLLOW_UPS:
                        with page.expect_response(lambda r: r.request.method == "POST"
                                                  and r.url.split("?")[0].endswith("/interview/follow-up"),
                                                  timeout=30_000) as asked:
                            _button(page, IV_SEND).click()
                        self.route = {"status": asked.value.status, "body": _json_body(asked.value)
                                      if asked.value.status == 200 else {},
                                      "sent": asked.value.request.post_data_json}
                    else:
                        _button(page, IV_SEND).click()
                else:
                    before = _first_text(page, "h1.iv-q") or ""
                    self._hold_next = item.get("dimension") in self._late_items
                    _button(page, IV_NEXT).click()
                    moved = self._screen_moved(before)
                    self._hold_next = False
                    if not moved:
                        # the page stayed on the item after Next (13-aircaps, Naomi Adler on Ability to pay: the walk
                        # went one item ahead of the page) -- the answer is put again once, Next pressed again, and the
                        # retry is recorded as a finding; a second stay stops the walk with the page's words
                        taken = answer if answer is not None else {"chip": str((item.get("escape") or {}).get("code") or "").upper()}
                        self.retried.append({"dimension": item.get("dimension"), "stem": before, "answer": taken})
                        self._answer(item, taken)
                        _button(page, IV_NEXT).click()
                        if not self._screen_moved(before):
                            raise AssertionError(json.dumps({
                                "stayed_on": item.get("dimension"), "stem": before, "answer": taken,
                                "chips_drawn": [c.strip() for c in self._main().locator(".iv-chips button").all_inner_texts()],
                                "rows": _safe_all_texts(page, ".iv-control [role=radio], .iv-control [role=checkbox]"),
                                "url": page.url}))
                    if page.get_by_test_id("iv-follow-up").count():
                        # spec 075 (keel-web 124 FR-1): the rung on this item, asked right after it
                        drawn = self._follow_up_screen(item.get("dimension"))
                        self._after_follow_up(drawn)
            if interview.get("kind") == "FULL" and reveal and reveal.get("afterPart") == part.get("part") \
                    and p_index < len(parts) - 1 and not revealed:
                revealed = True
                _button(page, IV_CONTINUE).wait_for(state="visible", timeout=20_000)
                self._keep()
                self._shot("reveal")
                self.screens.append({"screen": "reveal", "kicker": _first_text(page, ".iv-kicker"),
                                     "card": _first_text(page, ".iv-card")})
                _button(page, IV_CONTINUE).click()

    def _screen_moved(self, before: str, *, timeout_s: float = 10) -> bool:
        """True once the page draws another question (or the reveal, the follow-up, the done screen) than `before`."""
        page = self.page
        end = time.monotonic() + timeout_s
        while time.monotonic() < end:
            now = _first_text(page, "h1.iv-q") or ""
            if now.strip() != before.strip():
                return True
            if page.locator("h1.iv-q").count() == 0:
                return True
            page.wait_for_timeout(200)
        return False

    def _item_screen(self, item: dict) -> dict:
        """What one item's screen drew, in the order drawn: the kicker, the idea card, the stem, the hint,
        the control's rows, the escape chips (and whether the escape is the last control before the
        buttons). Spec 064 FR-4c (keel-web 096): a question opening with the occasion's anchor sentence is drawn as
        `p.iv-stem[data-testid=item-stem]` before `h1.iv-q`, which then holds the rest -- `question` is the two joined
        (what the wire served) and `stem` / `asked` are kept apart. FR-3 (keel-web 094): the value box's label after the
        box, *What you'd get*, and an up-front-then price's plan screen (`plan`, recorded by `_answer`)."""
        page = self.page
        main = self._main()
        rows = _safe_all_texts(page, ".iv-control [role=radio], .iv-control [role=checkbox]")
        chips = _safe_all_texts(page, ".iv-chips button")
        order = main.evaluate(
            "(m) => Array.from(m.children).map((c) => c.className || c.tagName)") if main.count() else []
        stem = _first_text(page, "[data-testid=item-stem]")
        asked = _first_text(page, "h1.iv-q")
        out = {"screen": "item", "dimension": item.get("dimension"), "control": item.get("control"),
               "kicker": _first_text(page, ".iv-kicker"), "question": f"{stem} {asked}" if stem else asked,
               "stem": stem or None, "asked": asked,
               # spec 125 FR-3 (keel-web 161 FR-2): the line read whole, the mark inside it read apart
               "idea_card": _line_text(page, ".iv-ideacard__what"), "idea_mark": idea_mark(page),
               "hint": _first_text(page, ".iv-tick"), "picked_line": _first_text(page, ".iv-picked"),
               "rows": [r.strip() for r in rows], "chips": [c.strip() for c in chips], "order": order}
        if item.get("control") == "value_box":
            out["value_box_label"] = _first_text(page, "[data-testid=value-box-label]")
        if item.get("whatYouGet"):
            out["what_you_get"] = _first_text(page, "[data-testid=what-you-get]")
        if self._plan_seen is not None:
            out["plan"], self._plan_seen = self._plan_seen, None
        return out

    #: The plan screen an up-front-then price drew (spec 064 FR-3), read by `_item_screen` once.
    _plan_seen: dict | None = None
    #: Items the person's file left unanswered and the walk escaped (a back-test finding), `[{dimension, took}]`.
    unanswered: list

    def _one_then_one(self, item: dict, answer: dict, options: dict) -> None:
        """Spec 089 FR-3 (keel-cloud 158 T010-T011, keel-web 135 FR-2): Importance, one pick then one more. The first
        option is tapped and marked, the list stays, and the item's second ask is written (`secondAsk.question`, *And
        one more?*) with *Nothing else* in *None of these*' place; then the second option is tapped -- or, for a person
        with one pick, *Nothing else* (the answer's `chip: NOTHING_ELSE` beside the one id). What the second ask drew is
        kept (`_second_ask_seen`) for the screen's record."""
        main = self._main()
        ids = list(answer.get("optionIds") or [])
        second = item.get("secondAsk") or {}
        prompt = second.get("question") or IV_ONE_MORE
        nothing = (second.get("escape") or {}).get("label") or IV_NOTHING_ELSE

        def option(label: str):
            control = main.locator(".iv-control")
            return control.get_by_role("checkbox", name=label, exact=True).or_(
                control.get_by_role("radio", name=label, exact=True)).first

        option(options[ids[0]]).click()
        # spec 090 FR-2 (keel-web 135 H-11): the second ask is `p.iv-second[data-testid=second-ask]` under the list, read
        # by its test id; `prompt` is what it says (the served `secondAsk.question`), None where it never came
        line = main.get_by_test_id("second-ask")
        try:
            line.first.wait_for(state="visible", timeout=10_000)
        except Exception:                                                  # noqa: BLE001 - recorded, held by the scenario
            pass
        said = (_first_text(main, "[data-testid=second-ask]") or "").strip()
        self._second_ask_seen = {"prompt": said or None, "asked": _first_text(self.page, "h1.iv-q"),
                                 "chips": [c.strip() for c in _safe_all_texts(self.page, ".iv-chips button")],
                                 "first": options[ids[0]], "served": prompt}
        if len(ids) > 1:
            option(options[ids[1]]).click()
            self._second_ask_seen["second"] = options[ids[1]]
        else:
            main.locator(".iv-chips").get_by_role("button", name=nothing, exact=True).first.click()
            self._second_ask_seen["second"] = nothing
        # keel-web 135 H-6 / H-7: *2 of 2 picked. ...* (`.iv-picked`) is drawn only once two are marked, so it is read
        # after the second tap (never after *Nothing else*); *Nothing else* pressed carries `aria-pressed="true"`
        self._second_ask_seen["picked_line"] = _first_text(self.page, ".iv-picked")
        self._second_ask_seen["pressed"] = [c.strip() for c in
                                            _safe_all_texts(self.page, ".iv-chips button[aria-pressed=true]")]

    #: Spec 089 FR-3: what Importance's second ask drew (`_one_then_one`), taken by `_item_screen` once.
    _second_ask_seen: dict | None = None

    def _answer(self, item: dict, answer: dict) -> None:
        main = self._main()
        options = {o.get("optionId"): o.get("label") for o in item.get("options") or []}
        if item.get("control") == PICK_ONE_THEN_ONE and answer.get("optionIds"):
            self._one_then_one(item, answer, options)
            return
        plan = item.get("plan") or {}
        options.update({o.get("optionId"): o.get("label") for o in plan.get("options") or []})
        if answer.get("chip"):
            # an item's one escape, or (keel-web 094) the value box's chips -- *None*, *I can't recall*, *I'd rather
            # not say* -- each by its served label
            box = item.get("valueBox") or {}
            served = [item.get("escape") or {}, box.get("nothing") or {}] + list(box.get("chips") or [])
            label = next((e.get("label") for e in served if str(e.get("code") or e.get("chip") or "").upper()
                          == answer["chip"]), (item.get("escape") or {}).get("label"))
            chip = main.locator(".iv-chips").get_by_role("button", name=label, exact=True).first
            if chip.count() == 0:
                # the screen does not draw the chip the served item names (13-aircaps, Naomi Adler): say what it does
                # draw, so the stop can be read without a rerun
                drawn = [c.strip() for c in main.locator(".iv-chips button").all_inner_texts()]
                raise AssertionError(json.dumps({"item": item.get("dimension"), "chip": answer["chip"], "wanted": label,
                                                 "stem": _first_text(self.page, "h1.iv-q"), "chips_drawn": drawn,
                                                 "url": self.page.url}))
            chip.click()
            if plan:
                # keel-web 106 FR-9 (keel-cloud 128 FR-21): a closed price (its escape) shows no plan screen -- the loop's
                # Next goes to the next item; recorded so the judge sees the plan was never drawn (before 106, keel-web
                # 094 FR-4 still opened the plan's own screen: 13-aircaps, Naomi Adler)
                self._plan_seen = {"question": plan.get("question"), "skipped": True, "escaped": True}
                self.closed_price.append({"itemId": item.get("itemId"), "dimension": item.get("dimension"), "chip": answer["chip"]})
            return
        if "scale" in answer:
            # spec 089 FR-2 (keel-cloud 158, keel-web 135 FR-1): Frequency's cells are 1..N -- no 0 is drawn, and the
            # scripted 0s are sent as 1 (`vectors_script.ZERO_SENT_AS_ONE`, spec 090 FR-3), so the radio is a count from 1
            main.get_by_role("radio", name=str(answer["scale"]), exact=True).click()
            return
        if "interval" in answer:
            # keel-web 094 FR-3: *Between* [box] *and* [box] in the founder's own unit and period
            interval = answer["interval"]
            main.get_by_test_id("value-box-low").fill(_number(interval["low"]))
            main.get_by_test_id("value-box-high").fill(_number(interval.get("high", interval["low"])))
            return
        if "costTotal" in answer:
            cost = answer["costTotal"]
            modes = main.get_by_role("radiogroup", name=IV_COST_MODE_GROUP, exact=True)
            if modes.count():
                radio = modes.get_by_role("radio", name=IV_COST_MODE_WORD[cost["mode"]], exact=True)
                if radio.get_attribute("aria-checked") != "true":
                    radio.click()
            main.locator(".iv-num input").first.fill(_number(cost["value"]))
            return
        # spec 090 FR-2 (keel-web 135 H-8): every one-of here is a radio row; Importance's ticks are `_one_then_one`'s,
        # and `pick_two` (the old checkbox path) is never served on contract 47
        role = "radio"
        ids = list(answer.get("optionIds") or [])
        if plan and len(ids) == 2 and _is_would_not_pay(options.get(ids[0])):
            # keel-web 106 FR-9 (keel-cloud 128 FR-21): "I wouldn't pay for this" closes the price item -- one option is
            # sent, the plan screen is not drawn, and the file's second pick is dropped and named (21-codyco, Hannes Moser)
            main.locator(".iv-control").get_by_role(role, name=options[ids[0]], exact=True).first.click()
            self._plan_seen = {"question": plan.get("question"), "skipped": True, "would_not_pay": True}
            self.closed_price.append({"itemId": item.get("itemId"), "dimension": item.get("dimension"),
                                      "optionId": ids[0], "dropped": ids[1]})
            return
        if plan and len(ids) == 2:
            # keel-web 094 FR-4: up front, then a plan -- the thing's band, Next, then the plan's own screen
            main.locator(".iv-control").get_by_role(role, name=options[ids[0]], exact=True).first.click()
            _button(self.page, IV_NEXT).click()
            self.page.locator("h1.iv-q", has_text=plan.get("question") or "").first.wait_for(
                state="visible", timeout=20_000)
            self._keep()
            self._shot(f"plan-{item.get('dimension')}")
            self._plan_seen = {"question": _first_text(self.page, "h1.iv-q"),
                               "rows": [r.strip() for r in _safe_all_texts(self.page, ".iv-control [role=radio]")]}
            ids = ids[1:]
        for option_id in ids:
            main.locator(".iv-control").get_by_role(role, name=options[option_id], exact=True).first.click()
        # spec 089 FR-4 (keel-cloud 159, keel-web 135 FR-3): Relative advantage is one tap on the scale's four (a radio
        # by its served label, above); no benefit is drawn or ticked


def _is_would_not_pay(label: str | None) -> bool:
    """keel-web 106 FR-9 reads the up-front ladder's refusal by its words, as the wire gives it no code."""
    return " ".join(str(label or "").lower().split()).rstrip(".") in ("i wouldn't pay for this", "i would not pay for this")


# ----------------------------------------------------------------------------------------- Answers

class Answers:
    """The read-only answer pages of a locked study. Reads only."""

    def __init__(self, page: Page, recorder: Recorder, base_url: str):
        self.page = page
        self.base = base_url.rstrip("/")
        self._b = _BrowserStep(recorder, page, "founder")

    # ------------------------------------------------------------------ the report (keel-web 077, spec 052)
    #
    # One page, `/p/{id}`, three views -- Overview, Insights, Pilot -- switched by the segmented control
    # (`report-views`, `button[data-view]`, the view in the hash), and *Download the brief* (`report-download`) opening
    # `/p/{id}/print`, the binding. Selectors are keel-web 077's spec's (its *Selectors (for keel-e2e-eval 052)*
    # section); everything is read as the DOM carries it (`text_content`), never as the CSS capitalises it, and the
    # marks compare words in order (`instructions/overview.in_order`), so the markup between them may move.

    def _report(self, project_id: str, view: str) -> None:
        """The report on `view`: `/p/{id}` loaded afresh, then the tab pressed as a founder would (`report-views`,
        `button[role=tab][data-view]`; keel-web 077 pushes a history entry), and the tab panel `#report-view` drawn
        with that tab selected."""
        # a fresh load every read: the report's standings are read once a mount, so a page left open would draw an
        # earlier wire (the after-four read on S-005 drew 0 answered from the page the zero read left)
        self.page.goto(f"{self.base}/p/{project_id}", wait_until="load")
        pass_teaching_sheet(self.page, self._b.recorder, self.base, "report")
        views = self.page.get_by_test_id("report-views").first
        views.wait_for(state="visible", timeout=30_000)
        tab = views.locator(f"button[role='tab'][data-view='{view}']").first
        if tab.get_attribute("aria-selected") != "true":
            tab.click()
        self.page.locator(f"button[role='tab'][data-view='{view}'][aria-selected='true']").first.wait_for(
            state="visible", timeout=10_000)
        self.page.locator("#report-view[role='tabpanel']").first.wait_for(state="visible", timeout=10_000)

    def scoped_overview(self, project_id: str) -> dict:
        """Spec 071 (keel-web 109 FR-4, keel-cloud 133 FR-7 / FR-8 / FR-5): the Overview of a study of one scope, as
        drawn -- the served question (`.rp-q`), the verdict (`h1.rp-verdict[data-label]`), the stages' row and its
        class (`.rp-stages--one|--two`), each panel's stage (`report-stage-{STAGE}`), the tiles (`report-tiles`, its
        `--one`, each `[data-tile]`), the uncounted gate's fact line (`report-gatefact`), the linked ship's pieces
        (`svg.rp-ship--linked path.band[data-stage]`) and the report's tabs (`report-views [role=tab][data-view]`)."""
        with self._b.step("founder opens the report's overview (a study of one scope)") as h:
            self._report(project_id, "overview")
            hero = self.page.get_by_test_id("report-hero").first
            hero.wait_for(state="visible", timeout=30_000)
            verdict = hero.locator("h1.rp-verdict").first
            stages = self.page.locator(".rp-stages").first
            tiles = self.page.get_by_test_id("report-tiles")
            fact = self.page.get_by_test_id("report-gatefact")
            out = {
                "question": _tc(hero.locator(".rp-q")),
                "verdict": {"label": verdict.get_attribute("data-label"), "text": _tc(verdict)},
                "stages_class": (stages.get_attribute("class") or "") if stages.count() else None,
                "panels": [t.get_attribute("data-testid").removeprefix("report-stage-")
                           for t in self.page.locator("[data-testid^='report-stage-']").all()],
                "tiles": {"present": tiles.count() > 0,
                          "class": (tiles.first.get_attribute("class") or "") if tiles.count() else None,
                          "names": [t.get_attribute("data-tile") for t in tiles.locator("[data-tile]").all()]},
                "gatefact": _tc(fact) if fact.count() else None,
                "ship": [b.get_attribute("data-stage")
                         for b in self.page.locator("svg.rp-ship--linked path.band[data-stage]").all()],
                "tabs": [t.get_attribute("data-view") for t in
                         self.page.get_by_test_id("report-views").locator("[role=tab][data-view]").all()],
            }
            h.capture_text("stage_screen", _text(self.page))
            h.add_screenshot(self._b.screenshot("report-overview-scoped"))
            return out

    def board(self, project_id: str) -> dict:
        """The Overview view (keel-web 077 FR-2, as built): the eyebrow (`.rp-eyebrow`), the hero (`report-hero`:
        `h1.rp-verdict[data-label]` and its class, `.rp-why` with `a.rp-why__more` on KEEP_INTERVIEWING, the ship's
        bands, `.rp-shipcap`), the two tiles (`report-tiles [data-tile]`), the three panels (`report-stage-{STAGE}`:
        `.rp-pname`, `.rp-pill`, `.rp-plead`, one `a.rp-row[data-dim]` a card), the foot (`.rp-foot`), the download,
        and what the old deck drew (each a count that must be 0)."""
        with self._b.step("founder opens the report's overview") as h:
            self._report(project_id, "overview")
            hero = self.page.get_by_test_id("report-hero").first
            hero.wait_for(state="visible", timeout=30_000)
            verdict = hero.locator("h1.rp-verdict")
            send = hero.locator("a.rp-why__more")
            tiles = {}
            for name in ("pilot", "price"):
                tile = self.page.get_by_test_id("report-tiles").locator(f"[data-tile='{name}']")
                tiles[name] = {"present": tile.count() > 0, "text": _tc(tile),
                               "big": _tc(tile.locator(".rp-tile__big")),
                               "none": tile.locator(".rp-tile__big--none").count() > 0}
            panels = {}
            for stage in ("PROBLEM", "SOLUTION", "COMMERCIAL"):
                panel = self.page.get_by_test_id(f"report-stage-{stage}")
                rows = [{"key": r.get_attribute("data-dim"), "status": r.get_attribute("data-status"),
                         "href": r.get_attribute("href"), "text": _tc(r)}
                        for r in panel.locator("a.rp-row").all()]
                head = " ".join(x for x in (_tc(panel.locator(".rp-pname")), _tc(panel.locator(".rp-pill"))) if x)
                # keel-web 113 FR-4 (spec 073 FR-3): the full Overview draws no panel lead -- read so its absence is held
                panels[stage] = {"present": panel.count() > 0, "head": head, "lead": _tc(panel.locator(".rp-plead")),
                                 "leads": panel.locator(".rp-plead").count(), "rows": rows, "text": _tc(panel)}
            bands, seen = [], set()
            for band in hero.locator("[data-stage]").all():
                stage = band.get_attribute("data-stage")
                if stage and stage not in seen and "band" in (band.get_attribute("class") or ""):
                    seen.add(stage)
                    bands.append({"stage": stage, "class": band.get_attribute("class") or ""})
            download = self.page.get_by_test_id("report-download")
            text = _text(self.page)
            h.capture_text("stage_screen", text)
            h.add_screenshot(self._b.screenshot("report-overview"))
            return {
                "views": [_tc(b) for b in self.page.get_by_test_id("report-views").locator("button[role='tab']").all()],
                "eyebrow": _tc(self.page.locator(".rp-eyebrow")),
                "hero": {"label": verdict.first.get_attribute("data-label") if verdict.count() else None,
                         "class": verdict.first.get_attribute("class") if verdict.count() else "",
                         "verdict": _tc(verdict), "text": _tc(hero.locator(".rp-hero__text")) or _tc(hero),
                         "send_more": {"text": _tc(send), "href": send.first.get_attribute("href")}
                         if send.count() else None,
                         "caption": _tc(hero.locator(".rp-shipcap"))},
                "bands": bands, "tiles": tiles, "panels": panels,
                # spec 057 G6 / G7 (keel-web 086 FR-6): the pills the Overview draws and any report sheet over it
                "guide_pills": _safe_eval(self.page, _PILLS_JS, GUIDE_PILL),
                "report_sheet": self.page.locator(GUIDE_REPORT).count(),
                "foot": _tc(self.page.locator(".rp-foot")),
                "download": {"present": download.count() > 0,
                             "enabled": download.count() > 0 and download.first.get_attribute("aria-disabled")
                             != "true" and download.first.get_attribute("disabled") is None,
                             "href": download.first.get_attribute("href") if download.count() else None,
                             "target": download.first.get_attribute("target") if download.count() else None},
                # design §4.1 *Gone from today's deck* -- each must be 0
                "old_deck": {"p.overall": self.page.locator("p.overall").count(),
                             ".tile--people": self.page.locator(".tile--people").count(),
                             ".snaprow": self.page.locator(".snaprow").count(),
                             ".panel__count": self.page.locator(".panel__count").count()},
                "text": text,
            }

    def friction_row_at_phone(self, project_id: str) -> dict:
        """keel-web 106 FR-5 (spec 068 FR-4): the Overview's Purchase-friction row at 390 x 844 -- its value column
        (`.rp-rv`) and status column (`.rp-rs`) never overlap, the status words wrapping inside their own column. The
        viewport is put back after the read."""
        before = self.page.viewport_size
        try:
            self.page.set_viewport_size({"width": 390, "height": 844})
            with self._b.step("founder reads the Overview's Purchase friction row on a phone (390 wide)") as h:
                self._report(project_id, "overview")
                self.page.get_by_test_id("report-hero").first.wait_for(state="visible", timeout=30_000)
                row = self.page.locator("a.rp-row[data-dim='commercial.purchase_friction']")
                if not row.count():
                    return {"present": False}
                row.first.scroll_into_view_if_needed()
                value = row.first.locator(".rp-rv").first
                status = row.first.locator(".rp-rs").first
                a = value.bounding_box() if row.first.locator(".rp-rv").count() else None
                b = status.bounding_box() if row.first.locator(".rp-rs").count() else None
                overlap = boxes_overlap(a, b)
                h.add_screenshot(self._b.screenshot("report-friction-row-phone"))
                return {"present": True, "value": a, "status": b, "overlap": overlap,
                        "status_words": _tc(status) if b else None}
        finally:
            if before:
                self.page.set_viewport_size(before)

    def insights(self, project_id: str) -> dict:
        """The Insights view (keel-web 077 FR-3; keel-web 095, spec 064 FR-8b): per box (`section.rp-ibox[data-dim]
        [data-status][data-state]`, `[data-dissent=true]` on a held line) its head (`.rp-ihead`), its whole text, the
        rung heading alone (`.rp-concern`), the dissent frame (`.rp-frame`), the served count line
        (`insights-count-line`) and, since keel-web 258 FR-9 (spec 164 mirror 2), the people past the two-question cap
        (`insights-capped`, `.rp-capped`, in `.rp-tookby`'s place -- `took_by` stays None), the split line, the themes
        (`ol.rp-themes > li`: `span.rp-themes__label`, `.rp-themes__n`, `li[data-own]` for *On their own*, each quote
        `p.rp-quote` with its `div.rp-iq > p.rp-pick` -- `.rp-opt` and `.rp-side[data-side]`), the GROUPING list
        (`[data-testid=insights-grouping]`), the RAW list (`.rp-raw`, its `.rp-raw__note`); a folded group is opened
        (`[data-testid=insights-more]`) before it is read; the `notAsked` lines (`[data-testid=insights-not-asked]
        li[data-dim]`); the empty state (`.rp-inone`); every quote and the view's own lines (the heading, the frame,
        *Only k of the n*: what `report_no_repeat` takes out; a quote's own pick line, `p.rp-pick` -- *Under $500 per
        site a month*, its `span.rp-opt`; the side word is a span beside it with no text between, so the option span
        is read on its own) -- is the person's answer, read into `quotes` with the quote, so D6 never counts it twice)."""
        from harness import interviewer_fake as fake                    # noqa: PLC0415
        with self._b.step("founder opens the report's insights") as h:
            self._report(project_id, "insights")
            view = self.page.get_by_test_id("report-insights").first
            view.wait_for(state="visible", timeout=30_000)
            for more in view.get_by_test_id("insights-more").all():
                try:
                    more.click()
                except Exception:  # noqa: BLE001 - a fold already open is read as it stands
                    pass
            boxes, own_lines = [], []
            # keel-web 336 (keel-cloud 334, contract 125): a card is `insights-card[data-dim,data-status,data-state,
            # data-body]`; the topics `insights-topic[data-source]` (`insights-topic-name`, `-count`, `-what`, the quotes
            # `insights-quote` under `insights-words`); `insights-count`, `insights-more-needed`, `insights-raw`,
            # `insights-no-reason`, `insights-nothing`. The classes and ids it removed (`.rp-themes*`, `.rp-concern`,
            # `.rp-frame`, `insights-count-line`, `insights-capped`, ...) read empty there; spec 182 reads both
            for box in view.locator("section.rp-ibox, [data-testid=insights-card]").all():
                text = _words(box)
                topics = [{"source": t.get_attribute("data-source"),
                           "name": _tc(t.get_by_test_id("insights-topic-name")) or None,
                           "count": _tc(t.get_by_test_id("insights-topic-count")) or None,
                           "what": _tc(t.get_by_test_id("insights-topic-what")) or None,
                           "quotes": [_tc(q) for q in t.get_by_test_id("insights-quote").all()]}
                          for t in box.get_by_test_id("insights-topic").all()]

                def picks_of(scope):
                    out = []
                    for iq in scope.locator(".rp-iq").all():
                        side = iq.locator(".rp-side")
                        out.append({"quote": _tc(iq.locator(".rp-quote")), "option": _tc(iq.locator(".rp-opt")) or None,
                                    "side": side.first.get_attribute("data-side") if side.count() else None})
                    return out
                themes = []
                for li in box.locator("ol.rp-themes > li").all():
                    quotes = [_tc(q) for q in li.locator(".rp-quote").all()]
                    n = _tc(li.locator(".rp-themes__n"))
                    count = n.strip("()")
                    themes.append({"label": _tc(li.locator(".rp-themes__label")),
                                   "own": li.get_attribute("data-own") == "true",
                                   "count": int(count) if count.isdigit() else None, "quotes": quotes,
                                   "picks": picks_of(li)})
                concern = _tc(box.locator(".rp-concern"))
                frame = _tc(box.locator(".rp-frame"))
                took = _tc(box.locator(".rp-tookby"))        # keel-web before 258: never drawn since
                capped = _tc(box.get_by_test_id("insights-capped"))
                count_line = _tc(box.get_by_test_id("insights-count-line"))
                # spec 076 FR-6 (keel-web 127 FR-4): the muted line under the groups, *{n} answer(s) were not about this*
                not_about = _tc(box.get_by_test_id("insights-not-about-this")) or None
                own_lines += [x for x in (concern, frame, took, capped, count_line, not_about) if x]
                grouping = box.get_by_test_id("insights-grouping")
                # keel-web 155 FR-9 (keel-cloud 184 FR-8): a line with a second stem draws the quotes that answered it
                # under their own heading (`[data-testid=insights-also]`, `.rp-concern--also`), not in `ol.rp-themes`
                also_box = box.get_by_test_id("insights-also")
                also = {"heading": _tc(also_box.locator(".rp-concern--also")) or None,
                        "quotes": [_tc(q) for q in also_box.locator(".rp-quote").all()]} if also_box.count() else None
                if also and also["heading"]:
                    own_lines.append(also["heading"])
                boxes.append({
                    "key": box.get_attribute("data-dim"), "status": box.get_attribute("data-status"),
                    "state": box.get_attribute("data-state"), "dissent": box.get_attribute("data-dissent") == "true",
                    "head": _tc(box.locator(".rp-ihead")), "concern": concern, "frame": frame or None,
                    "not_about": not_about,
                    "themes": themes, "text": text, "also": also,
                    "split": fake.SPLIT_NOTE if fake.SPLIT_NOTE in text else None,
                    "took_by": took or None, "capped": capped or None, "count_line": count_line or None,
                    "grouping": [_tc(q) for q in grouping.locator(".rp-quote").all()] if grouping.count() else None,
                    "raw": [_tc(q) for q in box.locator(".rp-raw .rp-quote").all()],
                    "raw_note": _tc(box.locator(".rp-raw__note")) or None,
                    # keel-web 106 FR-4: a GUESSED person's words, drawn apart at the box's foot under their own line
                    "guessed": [_tc(q) for q in box.get_by_test_id("insights-guessed").locator(".rp-quote").all()],
                    "guessed_head": _tc(box.locator(".rp-guessed__head")) or None,
                    "picks": picks_of(box),
                    # keel-web 336: the card's body, its one count, the topics and the lines around them
                    "body": box.get_attribute("data-body"), "topics": topics,
                    "count": _tc(box.get_by_test_id("insights-count")) or None,
                    "more_needed": _tc(box.get_by_test_id("insights-more-needed")) or None,
                    "raw_336": [_tc(q) for q in box.get_by_test_id("insights-raw").locator(
                        "[data-testid=insights-quote]").all()],
                    "no_reason": _tc(box.get_by_test_id("insights-no-reason")) or None,
                    "nothing": _tc(box.get_by_test_id("insights-nothing")) or None})
            not_asked = [{"key": li.get_attribute("data-dim"), "text": _tc(li)}
                         for li in view.locator("[data-testid=insights-not-asked] li[data-dim]").all()]
            text = _words(view)
            h.capture_text("stage_screen", text)
            h.add_screenshot(self._b.screenshot("report-insights"))
            return {"boxes": boxes, "empty": _tc(view.locator(".rp-inone")) or None, "not_asked": not_asked,
                    "quotes": [_tc(q) for q in view.locator(".rp-quote, .rp-opt, [data-testid=insights-quote]").all()],
                    "own_lines": own_lines,
                    "nothing": _tc(view.get_by_test_id("insights-nothing")) or None,
                    "text": text}

    def pilot(self, project_id: str) -> dict:
        """The Pilot view (keel-web 077 FR-4, as built, `report-pilot`): the pilot tile and *What they agreed to*
        (`[data-tile=pilot|agreed]`), one `details.rp-person[data-invitation][data-link]` a person -- its summary
        (`.rp-nm`, `.rp-src`, `.rp-mail__addr`) and, each row opened as the founder would, its body (`.rp-pbody`: the
        gate or the decision-makers' line, the story, `dl.rp-ans`, `.rp-pfollow`) -- and the foot (`.rp-pnote`)."""
        with self._b.step("founder opens the report's pilot list") as h:
            self._report(project_id, "pilot")
            view = self.page.get_by_test_id("report-pilot").first
            view.wait_for(state="visible", timeout=30_000)
            people = []
            for row in view.locator("details.rp-person").all():
                try:
                    if row.get_attribute("open") is None:
                        row.locator("summary .rp-nm").first.click()
                except Exception:  # noqa: BLE001 - a read; the words are in the DOM either way
                    pass
                summary = row.locator("summary")
                people.append({"invitation": row.get_attribute("data-invitation"), "link": row.get_attribute("data-link"),
                               "summary": " ".join(x for x in (_tc(summary.locator(".rp-nm")),
                                                               _tc(summary.locator(".rp-src"))) if x),
                               "email": _tc(row.locator(".rp-mail__addr")) or None,
                               "inside": _words(row.locator(".rp-pbody"))})
            note = _tc(view.locator(".rp-pnote"))
            text = _words(view)
            tiles = {"pilot": {"text": _words(view.locator("[data-tile='pilot']"))},
                     "agreed": {"text": _words(view.locator("[data-tile='agreed']"))}}
            h.capture_text("stage_screen", text)
            h.add_screenshot(self._b.screenshot("report-pilot"))
            return {"tiles": tiles, "people": people,
                    "none": note if note == "Nobody has signed up yet." else None, "foot": note, "text": text}

    def vector_page(self, project_id: str, vector: str, *, open_row: str | None = None,
                    follow_up_rows=(), said_rows=()) -> dict:
        """One stage page: every row's name, belief, status and amber; and, `open_row` named, that row
        opened and its per-person list read (keel-web `DimensionStagePage`'s `ul.dimpeople`: each person's
        name and how the answer was read). Spec 052 FR-8: each of `follow_up_rows` (the rungs whose people answered
        the follow-up) opened too, and every person's *One more thing · {rung}: "…"* line read off its list
        (`follow_ups`: `{dimension: [{name, line}]}`). Spec 075 (keel-cloud 141): each of `said_rows` opened and its said
        line under the belief read (`said`: `{dimension: text}`, `.dimrow__said`, the served `founderSaid`)."""
        with self._b.step(f"founder opens the {vector.lower()} page") as h:
            self.page.goto(f"{self.base}/p/{project_id}/s/{vector}", wait_until="load")
            self.page.locator(".dimrow").first.wait_for(state="visible", timeout=30_000)
            rows = {}
            for row in self.page.locator(".dimrow").all():
                rows[row.get_attribute("id")] = {
                    "name": _first_text(row, ".dimrow__name"),
                    "belief": _first_text(row, ".dimrow__belief"),
                    "status": _first_text(row, "span.status"),
                    "amber": row.locator(".dimword--amber").count() > 0,
                }
            people = []
            if open_row:
                row = self.page.locator(f".dimrow[id='{open_row}']").first
                head = row.locator("button.dimrow__head")
                if head.count():
                    head.first.click()
                    row.locator(".dimrow__body").first.wait_for(state="visible", timeout=10_000)
                for li in row.locator("ul.dimpeople li").all():
                    spans = li.locator("span")
                    people.append({"name": _safe_text(lambda s=spans.nth(0): s.inner_text()).strip(),
                                   "readAs": _first_text(li, ".dimpeople__read").strip()})
            follow_ups = {}
            for key in follow_up_rows or ():
                row = self.page.locator(f".dimrow[id='{key}']").first
                head = row.locator("button.dimrow__head")
                body = row.locator(".dimrow__body")
                # one row open at a time: opening another closed this one, so open it again if it is shut
                if head.count() and not (body.count() and body.first.is_visible()):
                    head.first.click()
                    body.first.wait_for(state="visible", timeout=10_000)
                follow_ups[key] = [{"name": _safe_text(lambda li=li: li.locator("span").nth(0).inner_text()).strip(),
                                    "line": _tc(li.locator(".dimpeople__follow")) or None}
                                   for li in row.locator("ul.dimpeople li").all()]
            said, bars, row_text = {}, {}, {}
            for key in said_rows or ():
                row = self.page.locator(f".dimrow[id='{key}']").first
                head = row.locator("button.dimrow__head")
                body = row.locator(".dimrow__body")
                if head.count() and not (body.count() and body.first.is_visible()):
                    head.first.click()
                    body.first.wait_for(state="visible", timeout=10_000)
                # spec 118 FR-4 (keel-web 155 T006): the founder's line is not drawn where it is the rule line itself
                # (Ability to pay off the budget question: `founderSaid` is the counts sentence, `ruleLine` the same) --
                # the rule line (`dimension-rule`) says it then
                said[key] = _first_text(row, ".dimrow__said") or _first_text(row, "[data-testid=dimension-rule]") or None
                # spec 076 FR-1 (keel-cloud 145 FR-1, keel-web 127 FR-5): the row's bars as drawn -- each label and
                # whether it is muted (`li.dimbar--muted`: not the founder's), and the row's whole words. Spec 118 FR-4
                # (keel-web 155 T008): a sided bar (`li.dimbar[data-side]`) is the founder's on FOR and not on AGAINST
                bars[key] = [{"label": _first_text(li, "span"), "side": li.get_attribute("data-side"),
                              "muted": "dimbar--muted" in (li.get_attribute("class") or "")
                              or li.get_attribute("data-side") == "AGAINST"}
                             for li in row.locator("ul.dimbars li.dimbar").all()]
                row_text[key] = _words(row)
            text = _text(self.page)
            h.capture_text("stage_screen", text)
            h.add_screenshot(self._b.screenshot(f"vector-{vector.lower()}"))
            return {"rows": rows, "text": text, "people": people, "open_row": open_row, "follow_ups": follow_ups,
                    "said": said, "bars": bars, "row_text": row_text,
                    "keel_bars": self.page.locator(".dimrow__said--keel").count(),
                    "headline": _first_text(self.page, "p.answers__headline"),
                    "decider_banner": _first_text(self.page, "p.decider-banner")}

    def brief(self, project_id: str, *, printed: bool = True) -> dict:
        """*Download the brief* -- the binding (keel-web 077 FR-5, `/p/{id}/print`, `report-binding`): the tab's title
        (the file name), whether *Preparing your brief…* was drawn first (a mutation observer installed before the
        page loads), and each `article.page[data-page]` -- its kicker, title, meta line and foot (the page frame), its
        whole text, how many Overview rows it drew (page 1 draws the lead lines only) and each panel's lead lines
        (`leads`, keel-web 113 FR-4: page one keeps them, the full Overview does not). `window.print` is stubbed
        (050's), so nothing opens a dialog. `printed=False` is refused: the brief has no on-screen page any more
        (keel-web 077 FR-6 sends `/p/{id}/brief` to the Insights view)."""
        if not printed:
            raise ValueError("keel-web 077 deleted the brief's on-screen pages; read the report's views instead")
        with self._b.step("founder downloads the brief") as h:
            self.page.add_init_script("""window.print = () => {};
                window.__preparingSeen = false;
                new MutationObserver(() => {
                  if ((document.body && document.body.textContent || '').includes('Preparing your brief'))
                    window.__preparingSeen = true;
                }).observe(document, {subtree: true, childList: true, characterData: true});""")
            self.page.goto(f"{self.base}/p/{project_id}/print", wait_until="commit")
            binding = self.page.get_by_test_id("report-binding").first
            binding.locator("article.page.rp-page").first.wait_for(state="visible", timeout=60_000)
            pages = []
            for page in binding.locator("article.page.rp-page").all():
                number = page.get_attribute("data-page")
                pages.append({"page": int(number) if (number or "").isdigit() else number,
                              "kicker": _words(page.locator(".rp-kick")),
                              "title": _words(page.locator(".rp-pt")),
                              "meta": _words(page.locator(".rp-pmeta")),
                              "foot": _words(page.locator(".rp-pfoot")),
                              "block169": page.locator(".rp-block169").count(),
                              "rows": page.locator("a.rp-row").count(),
                              # keel-web 113 FR-4 (spec 073 FR-3): the panels' lead lines, kept on page one alone
                              "leads": {stage: _tc(page.locator(f"[data-testid='report-stage-{stage}'] .rp-plead"))
                                        for stage in ("PROBLEM", "SOLUTION", "COMMERCIAL")
                                        if page.locator(f"[data-testid='report-stage-{stage}']").count()},
                              "text": _words(page)})
            text = _screen_text(self.page, "[data-testid='report-binding']")
            # spec 164 mirror 5 (keel-web 258 FR-6, FR-7): the breakdown's rows -- each card's key and its answers cell
            breakdown = [{"key": tr.get_attribute("data-dim"), "facts": _tc(tr.locator(".rp-bd__facts")) or None}
                         for tr in binding.locator("section.rp-bd tr[data-dim]").all()]
            h.capture_text("download", text)
            h.add_screenshot(self._b.screenshot("brief-print"))
            return {"title": self.page.title(), "preparing_seen": bool(self.page.evaluate("window.__preparingSeen")),
                    "pages": pages, "old_headline": self.page.locator(".bhead__headline").count(), "text": text,
                    "breakdown": breakdown}
