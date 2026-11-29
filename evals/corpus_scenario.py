"""S-005, S-006 and S-007's whole body: the corpus journeys, as **vectors** journeys (spec 039; spec 041:
corpus revision 10, contract 13, keel-web 063's founder screens and 064's stranger's screens; spec 042: corpus
revision 11, contract 14 -- one RESPONDENT_QUESTIONS job a lock, the founder's name for the idea).

**The entry id is the only thing that differs between the three scenario modules** (spec 010
FR-015, kept): if `01-countly` needed one special case here, `05-paidly` would need two.

What the scenario does, in the founder's own order, one function per leg so a later spec can change
one leg and leave the others alone:

1. `leg_project`   -- the project on the entry's own market.
1b. `leg_welcome`  -- (spec 054, keel-cloud 106 / keel-web 080, design D24) the guide's welcome at the first open:
                      up over an overview saying `welcomeSeen: false`, playing muted with captions, Skip the one
                      control and in view at 1280 x 720 and 390 x 844; Skip (Escape on S-005) closes it and posts
                      `guide-seen {what: WELCOME}` once, 204, the revision unmoved; the next open has none and the
                      wire says `welcomeSeen: true`; on S-005 local the twelve cues walked through the seam and *Play
                      the welcome again* twice, posting nothing. Scored by the guide marks (`evals/guide_marks.py`).
2. `leg_context`   -- the four context fields and the entry's own recall window (D13: at least two) -- since
                      spec 097 (keel-web 141) two screens, the fields then the window's own page, nothing pre-filled;
                      CONTEXT_INTERPRET; *Yes, that's it*.
3. `leg_interpret_problem` -- the problem seed and PROBLEM_INTERPRET's card.
4. `leg_calibrate` -- one stage at a time, one dimension a screen (keel-web 063): Prevalence, Frequency,
                      the cost and the price on one screen each; every list dimension's *Answer* (the
                      founder's words, which Keel drafts the list from), *Check and save* and, where it
                      picks, *Choose*; each screen's counter, dots and locked nav; the stored lists and the
                      review on the wire.
5. `leg_interpret_solution` -- the solution seed, SOLUTION_MECHANISM's card, and **the idea as the
                      solution's first question**: S2, the three lines checked (one entry's founder
                      names the idea there, keel-cloud 090), Save approving them.
6. `leg_persona`   -- who decides; on a B2B entry the decision-maker's respondent type.
7. `leg_lock`      -- step 5's two screens, *Lock and write the questions*; ONE RESPONDENT_QUESTIONS job
                      (keel-cloud 091: part 1; parts 2 and 3 code's); READY; the lock stores every saved
                      list and its picked index (D7).
8. `leg_invite`    -- one link per corpus person: the primary link, or on a B2B entry the
                      decision-maker's commercial link.
9. `leg_interview` -- each person in their own browser context, no founder session, through keel-web
                      064's screens: the decision-maker's idea screen first, the gate (its one chip), every
                      item as served (one escape, last), one pick then one more on Importance (spec 089), the fixed answers,
                      "nothing" typed as 0; the idea card and the Relative advantage question on the
                      idea's current name (keel-cloud 090); the founder reads after each person.
10. `leg_standings` -- `GET standings` against the entry's `expected.standings` and `expected.vector_verdicts`
                      (codes mapped onto the wire's), then the report's Overview (keel-web 077) and the three
                      stage pages, one row's per-person list and every rung's *One more thing* line among them.
11. `leg_report`   -- the report on the wire (keel-cloud 104, spec 052): a card per dimension equal to the
                      eval's own reading of the entry (`instructions/brief_facts.py`, which the DRY compare
                      holds equal to keel-cloud's), what broke, the pilot and the price median; then keel-web
                      077's three views -- Overview, Insights, Pilot -- and *Download the brief*, their binding,
                      scored by the five report marks (`evals/report_marks.py`).
12. `leg_one_currency` -- (spec 053, design D19) no pound or euro on any page the journey drew, the
                      three views and the binding included (`OTHER_CURRENCIES`, S-007's sweep made every
                      journey's), and the project's market the entry's own: since revision 12 the US, en-US,
                      its region.

After them each scenario's `extra` runs: S-006's makes one more link on Sent by name and a new one for it
(`leg_sent_more`), and S-005's opens the old sub-pages' addresses and lands on Sent (`leg_old_addresses`). **The
contacts leg is gone since spec 150** (keel-web 185: Interviews is Sent alone): S-006 ended with it (spec 043,
keel-cloud 093, `evals/contacts_leg.py`, on the wire and on Contacts' screens) and S-005 with its B2C `NOT_B2B` refusal.

Every inference job is answered by keel-runtime's **scripted** executor from the entry's own stored
texts (`harness/vectors_script.py`); no model runs anywhere in this file (`evals/policy.py`).

It lives in `evals/` and not in `harness/` because it asserts. `harness/` is machinery.
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any, Callable

from evals import corpus_facts
from evals import feedback_marks
from evals import guide_marks
from evals import report_marks
from evals.preludes import create_project, own_ai_door
from harness import interviewer_fake as fake
from harness import typist
from harness import vectors_script as vs
from harness import interviewer_screens as ivs
from harness import interviews_screens as iv_screens
from harness import vectors_screens as vs_screens
from harness.browser import SCOPE_DEFAULT, Auth, Connect, Landing
from harness.connect import start_runtime_via_skill, stop_runtime
from harness.evidence import finalize_run, write_generated
from harness.steps import Recorder
from instructions import chain as chain_mod
from instructions import brief_facts as brief_facts_mod
from instructions import contract as contract_mod
from instructions import corpus as corpus_mod
from instructions import spoken as spoken_mod
from instructions.registry import ADOPTION_KEY
from stack import cloud_log
from stack import remote
from stack import runtime as stack_runtime

VECTORS = vs.VECTORS

#: keel-web's own words for a status (`translate.ts` `standingStatus`), named once here so the
#: three scenarios cannot drift apart on what *not holding up* is spelled like.
STATUS_WORD = {
    "HOLDING_UP": "Holding up",
    "NOT_HOLDING_UP": "Not holding up",
    "PEOPLE_DISAGREE": "People disagree",
    "TOO_FEW_TO_CALL": "Too few to call",
    "NOT_ASKED_YET": "Not asked yet",
    "LEFT_OUT": "Left out",
    "NOT_TESTED": "Not tested",
    # keel-cloud 181 / keel-web 155 (`MEASURED_STATUS_NOT_REACHED`): Ability to pay when nobody named the founder's price
    # or more -- cycle 6's 13-aircaps COMMERCIAL stopped here (2026-11-01) because the word was missing from this table
    "NOT_REACHED": "Not reached",
}

#: keel-web `VECTOR_WORD`, the counter's first word (*Problem · 3 of 4*).
STAGE_WORD = {"PROBLEM": "Problem", "SOLUTION": "Solution", "COMMERCIAL": "Commercial"}
#: keel-web 063 FR-003: the idea counts as Solution's first question and who decides as Commercial's.
STAGE_OFFSET = {"PROBLEM": 0, "SOLUTION": 1, "COMMERCIAL": 1}
#: keel-web `KEEL_TEST_PENDING`: the *Keel will test* box on a Choose screen before the pick.
KEEL_TEST_PENDING = "Pick one and the test appears here."
#: Where Keel sets the bar (design D4), the Check screen shows the belief (keel-web 063 FR-005).
KEEL_SET = {"problem.importance", "problem.current_solution_satisfaction", "solution.relative_advantage",
            "commercial.commitment"}

#: The settled and the refused ends of an interaction (keel-cloud `InteractionStatus`).
TERMINAL_BAD = {"RESULT_INVALID", "DOMAIN_REFUSED", "STATE_CONFLICT", "JOB_FAILED", "APPLY_ERROR",
                "ABANDONED"}

#: The count keys `expected.standings` may carry and the wire's own place for each
#: (`DimensionStanding.interval` / `.choice`, `n` on the row).
INTERVAL_KEYS = ("inside", "below", "above")

#: The controls whose served options the item screen draws as rows (keel-web 064 FR-003). Spec 090 FR-2 (keel-web 135
#: H-8): `pick_two` is never served on contract 47 and is gone from the list.
ROW_CONTROLS = {"single_choice", "single_choice_5", "price_ladder", "fixed_four", "fixed_three", "pick_one_then_one",
                "scale_four", "yes_no"}            # spec 162 (keel-web 260 FR-2): the solution's yes or no, two rows
#: Spec 090 FR-2 (keel-web 135 H-5): the controls headed *Pick one.* (`.iv-tick`) as every one-pick screen is.
PICK_ONE_HINTED = {"pick_one_then_one", "scale_four"}


# ------------------------------------------------------------------------------------ the journey

@dataclass
class Journey:
    """What every leg reads and writes: the recorder, the founder's page and its wire, the entry and
    its typed inputs, and what earlier legs learned (the project id, each person's token)."""
    recorder: Recorder
    page: Any
    context: Any
    web_base: str
    cloud_base: str
    entry: Any
    founder: vs.FounderInputs
    people: list
    script: vs.GeneratedScript | None = None
    browser: Any = None
    #: keel-cloud's exported registry (the run's own `export/`), which the brief's cards are read over.
    registry: Any = None
    project_id: str = ""
    tokens: dict = field(default_factory=dict)       # person -> token
    links: dict = field(default_factory=dict)        # person -> the link the founder sends
    corridor: Any = None
    answers: Any = None
    interviews: dict = field(default_factory=dict)   # person -> the interview the wire served
    walked: dict = field(default_factory=dict)       # person -> what their screens drew
    screens: dict = field(default_factory=dict)      # what the answer pages drew, by page
    framing: dict = field(default_factory=dict)      # dimension -> what its founder screens drew
    #: True on the three scripted corpus journeys: every model answer is the corpus's, so every
    #: screen and every standing is held to the entry. False on S-012, where a host's model writes
    #: the corridor: the same legs run, the same screens are held to the same wire, and nothing is
    #: held to the corpus's own words or counts (spec 016 FR-007's rule, kept).
    strict: bool = True
    #: Spec 071 (keel-cloud 133, contract 38): the study's scope, answered on *What do you want to validate?* and sent in
    #: the create request. ALL -- the harness's own, never offered by the web -- on the golden seven, S-014 and every
    #: back-test; PROBLEM on S-015, COMMERCIAL on S-016 (`evals/scope_journey.py`).
    scope: str = "ALL"
    #: How many times longer a wait on a model may take: 1 on the scripted journeys, more on S-012.
    patience: float = 1.0
    standings: dict = field(default_factory=dict)    # the last GET standings
    #: The idea's name every later question uses, as the wire stored it after S2 (`IdeaView.shortName`, keel-cloud 090).
    idea_name: str = ""
    #: Spec 118 FR-4c(d): `IdeaView.whatItIs` after S2 -- the card's *Imagine {name}, {what it is}.*
    idea_what_it_is: str | None = None
    #: Spec 119 FR-1 (keel-cloud 185 `IdeaView.line`, 188): the line the founder's idea read served after S2 -- *Imagine
    #: {name}, {what}.*, or *Imagine {name}.* where Keel has no plain words that are not the name -- the one the strangers'
    #: card and reveal must open with; None where the read carried none (a stack before 185).
    idea_line: str | None = None
    #: The lock's receipt (`LockReceipt`), as keel-web received it from `POST lock`.
    receipt: dict = field(default_factory=dict)
    #: The stack and the identity the founder signed in as (spec 044: the interviewer leg reads the ledger and stands the
    #: founder on Keel's door, `stack/ledger.py`; spec 043's contacts leg did too until spec 150). None on S-012, which
    #: never runs that leg.
    stack: Any = None
    founder_identity: Any = None
    #: Spec 046: the record `evals/feedback_marks.py` scores at the end of the journey (FM1-FM6; FM3 retired, spec 150).
    feedback: dict = field(default_factory=dict)
    #: Spec 068 FR-4 / FR-5: keel-web 106's changed screens and contract 36's wire, as the walk read them (the occasion
    #: field and the PUT, the idea-name suggestion, the needs-input screen, the Another-country line, the friction row
    #: at 390, the consumer words) -- held on a golden walk, findings on a back-test (`evals/backtest.changed_screens`).
    changed: dict = field(default_factory=dict)
    #: Spec 052: the report marks' scorecard `_score_report` wrote (`report-marks.json`).
    report_card: dict = field(default_factory=dict)
    #: Spec 051: each text walk's follow-up (the harness's own rung, the route's answer, the screen, what was sent) and
    #: the story's box where it was spoken -- the interviewer marks read them (IM23, IM24, IM26).
    follow_ups: dict = field(default_factory=dict)
    speak: dict = field(default_factory=dict)
    #: Spec 054 FR-6: True on the corpus journeys (`run()` sets it): *Start* leaves keel-web 080's welcome up for
    #: `leg_welcome` to judge. False (S-012, every prelude): `MarketStep.start` passes it by.
    hold_welcome: bool = False
    #: Spec 054: the record `evals/guide_marks.py` scores (`welcome`, and on S-005 local `walk` and `replay`).
    guide: dict = field(default_factory=dict)
    #: Spec 054: what the founder's page sent and received about the guide, from *Start* to the context Save
    #: (`vs_screens.GuideWire`); detached after, so later legs pay nothing.
    guide_wire: Any = None
    #: Spec 057: keel-web 086's teaching videos (`vs_screens.GuideTeaching`), set by `run()` after the welcome; None
    #: elsewhere (S-012, the preludes), where every teaching read below is skipped.
    teach: Any = None
    #: Spec 062 FR-3: the back-test's camera (`evals/backtest.Camera`) -- a full-page screenshot of every founder screen
    #: as it is about to be answered and of every respondent screen on one person a link. None everywhere else.
    camera: Any = None
    #: Spec 062 FR-2: True when the founder signed up through keel-web's /signup and every job runs on Keel's AI (the
    #: back-test). The few own-door facts the corridor legs assert -- L1's one line, the greyed formats -- are read as
    #: Keel's door draws them instead. False on every other journey that calls these legs.
    keels_door: bool = False
    #: Spec 062: how many times a failed model job may be retried the way the founder's screen retries it (`POST
    #: calibration/{vector}/retry`, `POST questionnaire/retry`) -- 0 everywhere but the back-test, where a live model's
    #: refused result is a finding to record and step past, not the end of the walk. Every one is kept in `findings`.
    retries: int = 0
    #: Spec 146 FR-1: True on the back-test, set where `retries` is (`Backtest.camera`); the Importance wire probe
    #: (`_importance_needs_three`) is skipped on it whether or not retries are left -- cycle 17's 17-expanse PROBLEM
    #: spent its three and the probe ran, and its two wire saves held the lock page past the drift-95 guard.
    backtest: bool = False
    findings: list = field(default_factory=list)
    #: Spec 144 FR-1 (keel-cloud 233, keel-web 180): each reviewed list's Check Save as the walk waited it out --
    #: `{review, held, held_s, outcome, picked_sent}` by dimension (`Corridor._save_holding`); into `backtest.json`.
    review_holds: dict = field(default_factory=dict)
    #: Spec 144 FR-2: a Choose pick the review moved -- the planned row put aside, the pick fallen to the first founder row
    #: still on the list -- `{planned, why, picked, row}` by dimension; into `backtest.json`.
    review_picks: dict = field(default_factory=dict)
    #: Spec 148 FR-2 / FR-7 (keel-cloud 238): every E7 / E9 refusal of the gate the walk met (`gate_refusal`: `{rule,
    #: refusal, spec, vector, path, said, stopped}`) -- each retried while retries last, the last one past them the
    #: walk's named stop (`stopped: True`); into `backtest.json` (`gate_refusals`, `stop_rule`).
    gate_refusals: list = field(default_factory=list)
    #: Spec 064 (judgement call): a golden number the new build moved -- a standing, a count, a verdict, a card -- is
    #: a finding named with the served words beside the corpus's; it is recorded where it is read and the journey goes
    #: on, so one run names every one; `run` fails at the end on any (`deferred`).
    deferred: list = field(default_factory=list)

    # --------------------------------------------------------------------------- the wire

    def call(self, method: str, path: str, body: dict | None = None, *,
             ok: tuple = (200, 201, 202, 204)) -> tuple[int, Any]:
        url = f"{self.cloud_base}{path}"
        kwargs: dict = {"timeout": 20_000}
        if body is not None:
            kwargs["data"] = json.dumps(body)
            kwargs["headers"] = {"Content-Type": "application/json"}
        response = self.context.request.fetch(url, method=method, **kwargs)
        try:
            payload = response.json()
        except Exception:  # noqa: BLE001 - an empty 204 or a non-JSON error page
            payload = response.text()
        if response.status not in ok:
            raise AssertionError(f"{method} {path} answered {response.status}: {payload}")
        return response.status, payload

    def get(self, path: str) -> Any:
        return self.call("GET", path)[1]

    def project(self, suffix: str) -> str:
        return f"/v2/projects/{self.project_id}{suffix}"

    def revision(self) -> int:
        """The project's current revision, off the overview read every corridor write is held to."""
        return int((self.get(self.project("/overview")) or {}).get("revision") or 0)

    def wait_interaction(self, interaction_id: str, want: set, *, timeout_s: float = 90) -> dict:
        deadline = time.monotonic() + timeout_s
        last: dict = {}
        while time.monotonic() < deadline:
            last = self.get(f"/v2/inference-interactions/{interaction_id}") or {}
            status = last.get("status")
            if status in want:
                return last
            if status in TERMINAL_BAD:
                raise AssertionError(
                    f"interaction {interaction_id} ({last.get('screen')}) ended {status}: "
                    f"{last.get('diagnostic') or last.get('refusal')}")
            time.sleep(0.5)
        raise AssertionError(f"interaction {interaction_id} never reached {sorted(want)}: {last}")


def open_journey(recorder: Recorder, page, context, browser, stack, entry, founder, people, *,
                 script: vs.GeneratedScript | None = None, strict: bool = True,
                 patience: float = 1.0, registry=None) -> Journey:
    """One journey on one founder page: the legs below read and write it. S-005/6/7 open it strict
    on their scripted runtime; S-012 opens it with `strict=False` on a host's live model."""
    return Journey(recorder=recorder, page=page, context=context, web_base=stack.web_base_url,
                   cloud_base=stack.cloud_base_url, entry=entry, founder=founder, people=people,
                   script=script, browser=browser, strict=strict, patience=patience, registry=registry,
                   corridor=vs_screens.Corridor(page, recorder, stack.web_base_url, patience=patience),
                   answers=vs_screens.Answers(page, recorder, stack.web_base_url))


def _step(j: Journey, name: str, *, party: str = "stack", kind: str = "assert"):
    return j.recorder.step(name, party=party, kind=kind)


# ------------------------------------------------------------------------------- leg 1: context

def leg_project(j: Journey) -> None:
    """The project, on the landing's own name and market steps, on the entry's market."""
    founder = j.founder
    if j.hold_welcome:
        j.guide_wire = vs_screens.GuideWire(j.page).attach()
    j.project_id = create_project(j.page, j.recorder, j.web_base, _market_inputs(founder),
                                  welcome="hold" if j.hold_welcome else "pass",
                                  camera=j.camera.founder if getattr(j, "camera", None) is not None else None,
                                  seen=j.changed, scope=j.scope)
    _hold_the_scope(j)
    _hold_the_other_market(j)
    with _step(j, "the market step's list is keel-cloud's (122 FR-4, `GET /v2/markets`): the entry's country is one "
                  "of `markets` -- or, for a country the table has not met, `other` offers it with its currency") as h:
        listed = j.get("/v2/markets") or {}
        countries = [m.get("country") for m in listed.get("markets") or []]
        other = [c.get("code") for c in (listed.get("other") or {}).get("countries") or []]
        h.record_wire({"GET": "/v2/markets", "country": founder.country},
                      {"markets": countries, "other": len(other), "kind": (listed.get("other") or {}).get("kind")})
        assert founder.country in countries or founder.country in other, (founder.country, countries)
    with _step(j, f"{j.entry.id}: the market is the one the entry names") as h:
        market = (j.get(j.project("/overview")) or {}).get("market") or {}
        # keel-cloud 122 FR-4: a market the table has not met (*Another country*) is served in English whatever the
        # country's tongue -- the entry's `language` names the country's (21-codyco: de-DE), the product's rule wins
        other_market = market.get("kind") == "OTHER"
        language = "en" if other_market else founder.language
        h.record_assert({"country": founder.country, "region": founder.region, "language": language,
                         "entry_language": founder.language, "table_lists_country": founder.country in countries},
                        market)
        assert market.get("country") == founder.country, market
        assert (market.get("region") or None) == founder.region, market
        assert market.get("language") == language, market
        # keel-cloud 122: `kind` is OTHER on a market the step's list did not offer (the served kind is the rule; the
        # markets table and the step's select can differ, 21-codyco's DE)
        assert market.get("kind") in (None, "OTHER"), market


#: keel-cloud `RecallWindow.DEFAULT` -- what a windowless `PUT context` is stored with (contract 39 `ContextFields`: the
#: window is always present on a GET); keel-cloud 135 leaves its clause out of the read-back where no gate is served.
STORED_WINDOW_DEFAULT = {"count": 7, "unit": "NIGHTS"}


def _drift_96_guard(j: Journey, drawn: str, window_line: str) -> None:
    """Spec 072 FR-2: runs/DRIFT.md #96 closed (keel-web 112, keel-cloud 135) -- on a study that serves no gate (money
    alone) the context step sends no `recallWindow` in any `PUT context` (keel-web 112 FR-1), the card draws no window
    line (FR-2), and the served sentence is the windowless read-back (keel-cloud 135 FR-1, whatever window is stored)."""
    sent = [s.get("sent") or {} for s in j.corridor.saves if s.get("sent") is not None]
    want = vs.read_back(j.entry, window=False)
    with _step(j, f"{j.entry.id} ({j.scope}): no recall window sent, drawn or read back where no gate is served "
                  "(DRIFT #96 closed by keel-web 112 and keel-cloud 135)", party="founder") as h:
        h.record_assert({"PUT context recallWindow": [None] * len(sent), "understands": want, "window line": ""},
                        {"PUT context recallWindow": [b.get("recallWindow") for b in sent], "understands": drawn,
                         "window line": window_line})
        assert sent, j.corridor.saves
        assert not any("recallWindow" in b for b in sent), ("the page sent a recall window -- DRIFT #96 came back",
                                                           sent)
        assert not window_line.strip(), ("the card drew a window line -- DRIFT #96 came back", window_line)
        if j.strict:
            assert drawn == want, {"served": drawn, "windowless read-back": want}
        else:
            # spec 103 (keel-cloud 168): the window is its own sentence, *We'll ask about the last {window}.*
            assert "we'll ask about" not in drawn.lower(), drawn
    j.changed["drift_96"] = {"sent": [b.get("recallWindow") for b in sent], "understands": drawn,
                             "window_line": window_line}


def _hold_the_scope(j: Journey) -> None:
    """Spec 071 FR-1 (keel-cloud 133 FR-1 / FR-2, contract 38): the project is the scope the journey asked for -- on the
    overview and on the list's row. Under ALL (the harness's, never offered) the choose screen opened on the problem
    card and was left as it was, the page's create request said PROBLEM and went out as ALL; under any other scope the
    card was picked and the request went as the page wrote it."""
    chose = j.changed.get("choose") or {}
    with _step(j, f"the project's scope is {j.scope}, on the overview and the project list (contract 38) -- "
                  + ("the choose screen walked by picking nothing, the create request carried ALL"
                     if j.scope == "ALL" else "picked on the choose screen"), party="founder") as h:
        overview = j.get(j.project("/overview")) or {}
        listed = j.get("/v2/projects") or {}
        rows = listed if isinstance(listed, list) else listed.get("projects") or []
        row = next((r for r in rows if r.get("projectId") == j.project_id), {})
        create = chose.get("create") or {}
        opened = [c.get("pick") for c in (chose.get("opened") or {}).get("cards") or [] if c.get("checked")]
        h.record_assert({"overview.scope": j.scope, "row.scope": j.scope,
                         **({"web sent": SCOPE_DEFAULT, "sent": "ALL", "opened on": ["problem"]}
                            if j.scope == "ALL" else {})},
                        {"overview.scope": overview.get("scope"), "row.scope": row.get("scope"), "choose": chose})
        assert overview.get("scope") == j.scope, overview.get("scope")
        assert row.get("scope") == j.scope, row
        if chose and j.scope == "ALL":
            assert create == {"web": SCOPE_DEFAULT, "sent": "ALL"}, create
            assert opened == ["problem"], chose.get("opened")


#: Spec 114 FR-2: keel-web 147 (*the card says the window once*) leaves the context card's muted *Counting the last
#: {window}.* line out where the served sentence ends *We'll ask about the last {window}.* (keel-cloud 168), and keeps it
#: on an older sentence with no window. keel-web 147 merged 2026-10-31 (web master `d6dc5a9`) while 114 was being built,
#: so the line is owed only under a sentence that does not say its window. `KEEL_WEB_147=0` in the environment turns the
#: old pin back on for one run against a build before 147.
WEB_147_BUILT = True


def web_147_built() -> bool:
    flag = os.environ.get("KEEL_WEB_147")
    return flag == "1" if flag in ("0", "1") else WEB_147_BUILT


def window_line_owed(understands: str | None, window, *, once: bool | None = None) -> str | None:
    """Spec 114 FR-2: the muted window line the windowed context card owes -- *Counting the last {window}.* -- or None
    where keel-web 147 is built (`once`, default `web_147_built()`: True since web master `d6dc5a9`) and the served
    sentence already says the window (`vs.read_back_says_window`): on every fresh project since keel-cloud 168. Before
    147 the line was owed on every windowed card, whatever the sentence."""
    once = web_147_built() if once is None else once
    if once and vs.read_back_says_window(understands):
        return None
    return f"Counting the last {vs.window_words(window)}."


def window_line_faults(understands: str | None, window_line: str | None, window, *,
                       once: bool | None = None) -> list[dict]:
    """Spec 114 FR-2: the drawn window line against `window_line_owed` -- none drawn where none is owed; where one is
    owed, the line carries the founder's window words (the pin since spec 071)."""
    owed = window_line_owed(understands, window, once=once)
    line = " ".join((window_line or "").split())
    if owed is None:
        return [] if not line else [{"what": "a window line under a sentence that says the window (keel-web 147)",
                                     "drawn": line, "want": None}]
    return [] if vs.window_words(window) in line else [{"what": "the card's window line", "drawn": line,
                                                        "want": owed}]


def leg_context(j: Journey) -> None:
    """The context step: the four fields and the entry's own recall window, one CONTEXT_INTERPRET
    job, and *Yes, that's it*. Asserted on the card and on the wire: the sentence Keel understood
    (the entry's own `context.understood` on a scripted journey), and the four fields and the window
    the founder typed -- a window of at least two units (D13). Spec 097 (keel-web 141): where a gate is served the
    fields are 1 of 2 and *Continue*, the window 2 of 2 at `define/context/window` (`_hold_the_window_page`); money
    alone is one screen."""
    founder = j.founder
    asked: dict = {}
    # spec 071 (keel-web 109 FR-3, keel-cloud 133): the recall window only where the gate is served -- money alone has none
    windowed = vs.serves_gate(j.entry)
    drawn = j.corridor.context(j.project_id, founder.context_fields, founder.window.as_wire() if windowed else None,
                               on_wait=lambda interaction_id: _needs_input(j, interaction_id, asked))
    if j.guide_wire is not None:
        _next_write_after_the_welcome(j)
    with _step(j, "the card says what Keel understood -- code's sentence since keel-cloud 122, assembled from the slots "
                  "(the segment and its condition, the circumstance, the job, the window), since keel-cloud 149 in two "
                  "sentences and since 168 the window a third (*{Segment}. When {when}, they want to {job}. We'll ask "
                  "about the last {window}.*) -- and, where "
                  "the segment carries a condition, *Only people who: ...* (keel-web 096)", party="founder") as h:
        # spec 085 (keel-cloud 149 FR-2): the strict compare is the mirror's two sentences, word for word
        want = vs.read_back(j.entry, window=windowed) if j.strict else "a sentence"
        window_line = j.corridor.context_window_line()
        lines = j.corridor.context_lines()
        # spec 084 (keel-cloud 148 FR-1): the card draws the settled condition -- on 07-mulchrun the one code draws from
        # the founder's WHICH PEOPLE (keel-cloud 146 FR-1), though the result writes none
        condition = vs.card_condition(j.entry)
        want_lines = {"only_people_who": f"Only people who: {condition}." if condition else None}
        owed_words = windowed and window_line_owed(drawn, founder.window) is not None     # spec 114 FR-2
        h.record_assert({"understands": want, "window": vs.window_words(founder.window) if owed_words else None,
                         "window drawn": windowed, **want_lines},
                        {"understands": drawn, "window": window_line, "window drawn": j.corridor.window_drawn,
                         **lines})
        assert drawn.strip(), "the context card drew no sentence"
        if j.strict:
            assert drawn == want, {"served": drawn, "assembled": want}
        if j.strict:
            assert lines.get("only_people_who") == want_lines["only_people_who"], lines
        assert j.corridor.window_drawn is windowed, j.corridor.window_drawn
        if windowed:
            # spec 114 FR-2 (keel-web 147): the muted line only under a sentence that does not say the window
            assert not window_line_faults(drawn, window_line, founder.window), \
                window_line_faults(drawn, window_line, founder.window)
        j.screens["context_card"] = {"understands": drawn, "text": drawn, **lines}
    if not windowed:
        _drift_96_guard(j, drawn, window_line)          # spec 072 FR-2: DRIFT #96 closed
    else:
        _hold_the_window_page(j)
    _hold_the_context_states(j, drawn)
    _hold_the_occasion_field(j)
    j.corridor.confirm_context()
    with _step(j, "the context is confirmed on the wire: the four fields, the sentence -- the card's, word for word, "
                  "a qualifier said once (keel-cloud 146 FR-2) --, the condition stored (drawn by code where the result "
                  "wrote none, 146 FR-1), the window of at least two (D13)") as h:
        view = j.get(j.project("/context")) or {}
        fields = view.get("fields") or {}
        stored = vs.segment_of(j.entry)
        # spec 128 FR-2 (keel-cloud 196): the typed fields stay the want and the view the seen; `respelled` names each
        # word the cloud served spelt otherwise -- the typos it corrected
        respelled = typist.respelled(founder.context_fields, fields)
        h.record_assert({**founder.context_fields, "recallWindow": founder.window.as_wire() if windowed else None,
                         "understands": drawn, **({"segment.condition": stored["condition"]} if j.strict else {})},
                        {**view, "respelled": respelled})
        assert view.get("state") == "CONFIRMED", view
        assert view.get("understands") == drawn, (view.get("understands"), drawn)
        if j.strict:
            assert drawn == vs.read_back(j.entry, window=windowed, confirmed=True), drawn
            assert confirmed_segment_faults(view, stored) == [], confirmed_segment_faults(view, stored)
        if windowed:
            assert fields.get("recallWindow") == founder.window.as_wire(), fields
            assert int((fields.get("recallWindow") or {}).get("count") or 0) >= 2, fields
        else:
            # spec 072 FR-2 (keel-cloud 135 FR-2): none was sent, keel-cloud stores its default and the read-back
            # leaves it out
            assert fields.get("recallWindow") == STORED_WINDOW_DEFAULT, fields
        # spec 128 FR-1 (keel-cloud 196): the four fields are read as spelt -- word by word through 125's mirror of
        # `Spelling.sameWord`; a corrected typo is the fix working, a different, dropped or added word still a fault
        unspelt = typist.spelt_faults(founder.context_fields, fields)
        assert not unspelt, {"not as spelt": unspelt, "fields": fields}
        # spec 068 FR-5 (contract 36, keel-cloud 129 FR-11): `ContextFields.occasion` -- the founder's where they typed
        # one, else the noun the context job derived, absent for none or *time*; every PUT the page sent recorded
        j.changed["context_wire"] = {"occasion": fields.get("occasion"),
                                     "puts": [{"status": s.get("status"), "occasion": s.get("occasion")}
                                              for s in j.corridor.saves],
                                     **({"respelled": respelled} if respelled else {})}
        drawn_occasion = (j.changed.get("occasion_field") or {}).get("value")
        # spec 074 (keel-web 117 J-4): a card with no stem draws the occasion nowhere -- the noun Keel found is held on
        # the confirmed view instead (`occasion.noun`, keel-cloud 120)
        if j.strict and (j.changed.get("occasion_field") or {}).get("ask_about") is None:
            noun = (view.get("occasion") or {}).get("noun")
            j.changed["context_wire"]["noun"] = noun
            assert noun == vs.occasion(j.entry), {"GET context occasion.noun": noun, "want": vs.occasion(j.entry)}
        # spec 128 FR-1: the occasion read as spelt too (196 respells every copy of the typed text)
        if drawn_occasion and not typist.as_spelt(drawn_occasion, fields.get("occasion")):
            if j.strict:
                raise AssertionError({"GET context fields.occasion": fields.get("occasion"),
                                      "the card's occasion field": drawn_occasion})
            j.findings.append({"what": "the confirmed context's occasion is not the one the card's field drew "
                                       "(contract 36, spec 068 FR-5)",
                               "served": {"fields.occasion": fields.get("occasion"), "field": drawn_occasion}})


def confirmed_segment_faults(view: dict, want: dict) -> list:
    """Spec 077 FR-1 (keel-cloud 145 FR-4a, 146 FR-1): the confirmed context's `segment.condition` (contract 30's
    `ContextSegment`) is the one the harness predicts -- the model's kept on 01-05, the one code drew from the founder's
    WHICH PEOPLE on 07-mulchrun (*are based in the Dallas-Fort Worth suburbs*, the place whole) -- and none where none
    is drawn. `[]` when it is."""
    served = (view.get("segment") or {}).get("condition") or None
    return [] if served == (want.get("condition") or None) else [{"segment.condition": served,
                                                                   "want": want.get("condition")}]


def context_states_faults(states: list[dict], drawn: str) -> list:
    """Spec 073 FR-1 (keel-web 113 FR-1): one Save's states as the step's root named them -- the form (four boxes and
    Save), then the wait in its place (*Keel is reading your four answers.*, the counter, the phase bar and the truth
    card; no field, no Save), then the card in the wait's place (the sentence drawn, *Yes, that's it* and *Edit*, none of
    the four boxes). `[]` when every state was what it should be."""
    order = [s.get("state") for s in states]
    faults = []
    if order != ["form", "wait", "card"]:
        faults.append({"states": order, "want": ["form", "wait", "card"]})
    by = {s.get("state"): s for s in states}
    form, wait, card = by.get("form") or {}, by.get("wait") or {}, by.get("card") or {}
    if form and (form.get("boxes") != 4 or form.get("save") != 1):
        faults.append({"form": form, "want": "the four boxes and Save"})
    if wait and (wait.get("status") != vs_screens.CONTEXT_READING or not (wait.get("elapsed") and wait.get("phasebar")
                                                                         and wait.get("truth"))
                 or wait.get("fields") or wait.get("save")):
        faults.append({"wait": wait, "want": f"{vs_screens.CONTEXT_READING!r}, the counter, the phase bar and the truth "
                                             "card; no field, no Save"})
    if card and (card.get("big") != drawn or card.get("yes") != vs_screens.CONTEXT_YES
                 or card.get("edit") != vs_screens.CONTEXT_EDIT or card.get("boxes")):
        faults.append({"card": card, "want": {"big": drawn, "yes": vs_screens.CONTEXT_YES,
                                              "edit": vs_screens.CONTEXT_EDIT, "boxes": 0}})
    return faults


def window_page_faults(page: dict | None, window: dict, typed: dict | None = None) -> list:
    """Spec 097 FR-1 (keel-web 141 FR-1): 2 of 2 as the walk found it and left it -- *2 of 2*, its screen named
    `window`, nothing pre-filled (no chip pressed, the count blank, the unit unpicked), and after the pick the count and
    the unit the entry's window; spec 129 (keel-web 162 FR-1): its heading asks *How far back should {actor_plural}
    look for {occasion clause}?*. `[]` when it was so."""
    if not page:
        return [{"window page": None, "want": "2 of 2 drawn at define/context/window"}]
    drawn, picked = page.get("drawn") or {}, page.get("picked") or {}
    faults = []
    if drawn.get("screen") != "window" or drawn.get("counter") != "2 of 2":
        faults.append({"screen": drawn.get("screen"), "counter": drawn.get("counter"), "want": ("window", "2 of 2")})
    if drawn.get("count") or drawn.get("unit") or drawn.get("pressed"):
        faults.append({"pre-filled": {k: drawn.get(k) for k in ("count", "unit", "pressed")},
                       "want": "no chip pressed, the count blank, the unit unpicked"})
    if (picked.get("count"), picked.get("unit")) != (str(window["count"]), window["unit"]):
        faults.append({"picked": {k: picked.get(k) for k in ("count", "unit")}, "want": window})
    # spec 129 (keel-web 162 FR-1): the heading asks in the founder's circumstance, *How far back should
    # {actor_plural} look for {occasion clause}?* -- never 141's *How recent should an episode be to count?*
    question = " ".join(str(drawn.get("question") or "").split())
    if question and not vs_screens.RECALL_WINDOW_QUESTION.match(question):
        faults.append({"question": question,
                       "want": vs_screens.recall_window_label("{actor_plural}", "{occasion clause}")})
    # spec 148 FR-6 (keel-web 183 FR-1, FR-3): on the walk's 2 of 2 (a first pass, no read) the clause is the founder's
    # typed WHEN said of the people -- never *the last time it happened* where a when was typed -- and the people the
    # typed WHO up to its first comma: one plain sentence
    asked = vs_screens.RECALL_WINDOW_QUESTION.match(question) if question else None
    if asked and typed:
        when, who = typed.get("circumstance"), typed.get("actor")
        want = vs_screens.window_label_of(who, typed_when=when)
        if vs_screens.typed_when_clause_of(when) and asked["clause"] == vs_screens.RECALL_WINDOW_LAST_TIME:
            faults.append({"question": question, "want": want, "rule": "keel-web 183 FR-1: the typed when, never "
                                                                       "the last time it happened"})
        elif question != want:
            faults.append({"question": question, "want": want, "rule": "keel-web 183 FR-1, FR-3"})
    return faults


def _hold_the_window_page(j: Journey) -> None:
    """Spec 097 FR-1: the recall window's own page (keel-web 141) -- drawn with nothing pre-filled, the entry's window
    picked there (the chip that names it, else the count and the unit)."""
    page = j.corridor.window_page
    window = j.founder.window.as_wire()
    faults = window_page_faults(page, window, getattr(j.founder, "context_fields", None))
    j.changed["context_window_page"] = page
    with _step(j, "the recall window has its own page, 2 of 2 at define/context/window: nothing pre-filled, the "
                  "entry's window picked there -- a chip where one names it, else the count and the unit -- and Save "
                  "and continue (keel-web 141 FR-1)", party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"window": window, "faults": []}, {"page": page, "faults": faults})
        if j.strict:
            assert not faults, faults
    if faults and not j.strict:
        _found(j, f"{j.entry.id}: the recall window's own page (keel-web 141 FR-1)", faults)


def _hold_the_context_states(j: Journey, drawn: str) -> None:
    """Spec 073 FR-1: Save, the wait held in the form's place, and the card in the wait's place (keel-web 113 FR-1)."""
    states = (j.corridor.context_states or [[]])[-1]
    faults = context_states_faults(states, drawn)
    j.changed["context_states"] = states
    with _step(j, "the context step is one state at a time: the form, Save, the wait in its place (the counter, the "
                  "phase bar, the truth card), then the card in the wait's place with Edit (keel-web 113 FR-1)",
               party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"states": ["form", "wait", "card"], "faults": []}, {"states": states, "faults": faults})
        if j.strict:
            assert not faults, faults
    if faults and not j.strict:
        _found(j, f"{j.entry.id}: the context step's states (keel-web 113 FR-1)", faults)


def context_reopened(j: Journey) -> None:
    """Spec 073 FR-1, the fourth state (S-005): the confirmed context re-opened -- its sentence the card's, *Continue to
    the problem* and *Edit*, no box -- and *Edit*: the form again, filled with what was confirmed (the four fields, the
    window, the occasion). Nothing is saved: the next leg opens the problem from its own address. Spec 097 FR-2
    (keel-web 141): the form is 1 of 2 (`fields`) with *Continue*, and the window is read on 2 of 2."""
    founder = j.founder
    windowed = vs.serves_gate(j.entry)
    seen = j.changed["context_reopened"] = j.corridor.context_confirmed(j.project_id)
    confirmed = (j.get(j.project("/context")) or {}).get("fields") or {}
    want = {"state": "confirmed", "understands": j.screens["context_card"]["understands"],
            "continue": vs_screens.CONTEXT_CONTINUE, "edit": vs_screens.CONTEXT_EDIT, "boxes": 0,
            "edited": {"state": "form", "fields": founder.context_fields,
                       "window": founder.window.as_wire() if windowed else None,
                       "occasion": None, "save": vs_screens.CONTEXT_SAVE}}
    if windowed:
        # spec 097 FR-2 (keel-web 141 FR-2): Edit opens 1 of 2 filled; Continue opens 2 of 2 with the saved window
        want["edited"].update({"screen": "fields", "continue": vs_screens.CONTINUE})
    with _step(j, "the confirmed context re-opened: the sentence, Continue to the problem and Edit; Edit brings the "
                  "form back filled with what was confirmed, and nothing is saved (keel-web 113 FR-1)",
               party="founder") as h:
        edited = seen.get("edited") or {}
        # spec 128 FR-1 (keel-cloud 196): the form is filled from the served fields, so it is read as spelt -- the four
        # fields word by word through 125's mirror, and no field the founder never typed
        refilled = typist.respelled(founder.context_fields, edited.get("fields") or {})
        h.record_assert(want, {**seen, "respelled": refilled} if refilled else seen)
        assert {k: seen.get(k) for k in ("state", "understands", "continue", "edit", "boxes")} == \
            {k: want[k] for k in ("state", "understands", "continue", "edit", "boxes")}, seen
        unspelt = typist.spelt_faults(founder.context_fields, edited.get("fields") or {}, whole=True)
        assert edited.get("state") == "form" and isinstance(edited.get("fields"), dict) and not unspelt, \
            {"edited": edited, "not as spelt": unspelt}
        assert edited.get("window") == want["edited"]["window"], edited
        assert edited.get("save") == vs_screens.CONTEXT_SAVE, edited
        if windowed:
            assert (edited.get("screen"), edited.get("continue")) == ("fields", vs_screens.CONTINUE), edited
        # keel-web 117 FR-2 (spec 074): the form draws no occasion block any more -- the occasion is the card's line
        assert edited.get("occasion") is None, (edited, confirmed)
        view = j.get(j.project("/context")) or {}
        assert view.get("state") == "CONFIRMED" and view.get("understands") == want["understands"], view


# --------------------------------------------------------------- spec 068 FR-4: keel-web 106's screens, held

def _found(j: Journey, what: str, served) -> None:
    """A back-test's reading of one of 106's screens: a finding, never a stop."""
    j.findings.append({"what": what, "served": served})


def _hold_the_other_market(j: Journey) -> None:
    """keel-web 106 FR-8: for a country under *Another country*, the currency list opens on the country's own currency
    and the served line (*So the questions will be in English, in euros ...*) is drawn -- never the United States'."""
    other = j.changed.get("market_other")
    if not other:
        return
    from harness.browser import OTHER_COUNTRIES                         # noqa: PLC0415
    own = OTHER_COUNTRIES.get(other.get("country"), (None, None))[1]
    faults = []
    if own and other.get("first_currency") != own:
        faults.append({"currency list opens on": other.get("first_currency"), "the country's own": own})
    line = other.get("line") or ""
    if "the questions will be" not in line.lower() or "dollars" in line.lower() and own != "USD":
        faults.append({"line": line or None})
    with _step(j, "the market step for Another country: the currency list opens on the country's own and the served "
                  "line is drawn (keel-web 106 FR-8)", party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"first_currency": own, "line": "So the questions will be ..."}, other)
        if faults and j.strict:
            raise AssertionError(faults)
    if faults:
        _found(j, f"{j.entry.id}: the Another-country fields (keel-web 106 FR-8)", faults)


def occasion_faults(drawn: dict, want: str | None, *, strict: bool = True, line: str | None = "") -> list:
    """keel-web 106 FR-1 as keel-web 117 moved it (spec 074): the card's *I'll ask about* line ends with *Change*, which
    opens the one field in the line's place pre-filled with the noun Keel found (`occasion.noun`, the entry's own on a
    scripted walk) and focused; Esc puts the line back with *Yes, that's it* still the primary; no `.cfield--occasion`
    block anywhere. A card with no served stem draws no *I'll ask about* line (`line` None; keel-web 117 J-4) -- the
    scripted executor writes the plain noun, the shape before keel-cloud 120 -- and so no *Change* and no field: the
    noun is held on the wire instead (`_confirmed_occasion`). `[]` when the card is what it should be."""
    if line is None:
        return [] if not (drawn.get("drawn") or drawn.get("change") or drawn.get("block")) else [
            {"drawn": drawn, "want": "no I'll ask about line, so no Change, no field and no block (keel-web 117 J-4)"}]
    faults = []
    if not drawn.get("drawn"):
        return [{"drawn": False}]
    if strict and drawn.get("value") != want:
        faults.append({"value": drawn.get("value"), "want": want})
    if drawn.get("block"):
        faults.append({"block": drawn.get("block"), "want": "no .cfield--occasion block (keel-web 117 FR-2)"})
    if drawn.get("change") is not None:
        if drawn.get("change") != vs_screens.OCCASION_CHANGE or not drawn.get("line"):
            faults.append({"change": drawn.get("change"), "line": drawn.get("line"),
                           "want": f"*I'll ask about* ending with {vs_screens.OCCASION_CHANGE!r}"})
        if drawn.get("line_while_open") or not drawn.get("line_back") or not drawn.get("focused"):
            faults.append({"line while open": drawn.get("line_while_open"), "line back": drawn.get("line_back"),
                           "focused": drawn.get("focused"), "want": "the field in the line's place, focused; Esc "
                                                                    "puts the line back"})
        if drawn.get("primary") != vs_screens.CONTEXT_YES:
            faults.append({"primary": drawn.get("primary"), "want": vs_screens.CONTEXT_YES})
    return faults


def _hold_the_occasion_field(j: Journey) -> None:
    """keel-web 106 FR-1 (contract 36): the card's *occasion*, pre-filled with the noun Keel found (`occasion.noun`) --
    on a scripted walk the entry's own occasion. Spec 074 (keel-web 117): on the *I'll ask about* line, opened by its
    *Change* and closed by Esc (nothing edited); the block under the card is gone."""
    drawn = j.changed["occasion_field"] = j.corridor.context_occasion()
    want = vs.occasion(j.entry)
    line = (j.screens.get("context_card") or {}).get("ask_about")
    drawn["ask_about"] = line
    faults = occasion_faults(drawn, want, strict=j.strict, line=line)
    with _step(j, "the context card's I'll ask about line carries the occasion and Change, which opens the field "
                  "pre-filled with the noun Keel found; Esc puts the line back; no block under the card (keel-web 106 "
                  "FR-1, 117)", party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"drawn": True, "value": want if j.strict else "the noun Keel found",
                         "change": vs_screens.OCCASION_CHANGE, "block": 0, "faults": []}, {**drawn, "faults": faults})
        if j.strict:
            assert line is None or (drawn.get("drawn") and drawn.get("value") == want), (drawn, want)
            assert not faults, faults
    if not j.strict and line is not None and not drawn.get("drawn"):
        _found(j, f"{j.entry.id}: the context card drew no occasion field (keel-web 106 FR-1)", drawn)
    elif not j.strict and line is not None and drawn.get("value") != want:
        _found(j, f"{j.entry.id}: the occasion field reads {drawn.get('value')!r}; the entry's occasion is {want!r} "
                  "(the founder may edit it; the walk keeps Keel's)", drawn)


def _hold_the_name_suggestion(j: Journey, seen: dict) -> None:
    """keel-web 106 FR-6: the name box opens empty, and the seed's own name, where it carries one, is offered under it
    as a tap-to-use suggestion (`idea-name-suggestion`); a seed with no name offers none."""
    seed_name = vs.seed_idea_name(j.founder.solution_seed)
    suggestion = seen.get("suggestion")
    j.changed["idea_name"] = {"box": (seen.get("unnamed") or {}).get("value"), "suggestion": suggestion,
                              "seed_name": seed_name}
    if j.strict:
        with _step(j, "S2: the name box opens empty, with no suggestion where the seed names nothing (keel-web 106 "
                      "FR-6)", party="founder") as h:
            h.record_assert({"box": "", "suggestion": None}, j.changed["idea_name"])
            assert not (seen.get("unnamed") or {}).get("value") and suggestion is None, j.changed["idea_name"]
    elif suggestion or (seen.get("unnamed") or {}).get("value"):
        _found(j, f"{j.entry.id}: S2 offered {suggestion!r} as the idea's name (box {(seen.get('unnamed') or {}).get('value')!r}); "
                  f"the founder typed {seen.get('typed')!r} (keel-web 106 FR-6)", j.changed["idea_name"])


def _hold_the_friction_row(j: Journey) -> None:
    """keel-web 106 FR-5: on a phone (390 wide) the Purchase-friction row's status words wrap inside their own column,
    never over the value -- read where the study carries the row (a B2B entry)."""
    if not j.entry.b2b():
        return
    read = j.changed["friction_row"] = j.answers.friction_row_at_phone(j.project_id)
    with _step(j, "the Overview's Purchase friction row at 390: the status column never overlaps the value (keel-web "
                  "106 FR-5)", party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"present": True, "overlap": False}, read)
        if j.strict:
            assert read.get("present") and not read.get("overlap"), read
    if not j.strict and read.get("overlap"):
        _found(j, f"{j.entry.id}: the Purchase friction row's status overlaps its value at 390 (keel-web 106 FR-5)", read)


def _hold_the_consumer_words(j: Journey, board: dict | None, insights: dict | None) -> None:
    """keel-web 106 FR-2 (keel-cloud 128 FR-5): a consumer study's report speaks of one person -- no *decision-makers*,
    *the payer*, *per person* or *new money* in its own words (a quote is the person's, never read)."""
    if j.entry.b2b():
        return
    hits = j.changed["consumer_words"] = report_marks.consumer_report_words(board, insights)
    with _step(j, "a consumer study's report says none of decision-makers, the payer, per person, new money "
                  "(keel-web 106 FR-2)", party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert([], hits)
        if j.strict:
            assert not hits, hits
    if hits and not j.strict:
        _found(j, f"{j.entry.id}: the consumer report says {sorted({x['word'] for x in hits})} (keel-web 106 FR-2)", hits)


def needs_input_answer(entry, founder) -> str:
    """Spec 067 FR-5 (keel-cloud 128 FR-15): the one answer a back-test founder gives a context `NEEDS_INPUT` -- the
    entry's own fields said again, with the occasion and the window the entry records (what the interpret most often
    lacks). Never invented: every word is the entry's."""
    fields = founder.context_fields
    occasion = (entry.context or {}).get("occasion")
    parts = [f"Who has it: {fields['actor']}.", f"What they are trying to do: {fields['job']}.",
             f"When it comes up: {fields['circumstance']}.", f"The people I am building this for: {fields['segment']}."]
    if occasion:
        parts.append(f"The occasion: {occasion}.")
    parts.append(f"Counting the last {vs.window_words(founder.window)}.")
    return " ".join(" ".join(p.split()) for p in parts)


def _needs_input(j: Journey, interaction_id: str | None, asked: dict) -> None:
    """Spec 067 FR-5 (keel-cloud 128 FR-15; Lemma, host door: the four fields re-asked whole, a 660 s wait on a card that
    never came): while the context card is awaited, the CONTEXT_INTERPRET interaction is read. On `AWAITING_INPUT` a
    back-test answers ONCE from the entry's own fields (`POST inference-interactions/{id}/answers`) and the question is a
    finding; a second ask -- or any ask on a golden walk, whose scripted interpret never asks -- stops the walk at once,
    naming the question."""
    if not interaction_id:
        return
    view = j.get(f"/v2/inference-interactions/{interaction_id}") or {}
    if view.get("status") != "AWAITING_INPUT":
        return
    questions = [q.get("question") for q in view.get("questions") or [] if q.get("question")]
    turn = len(view.get("turns") or [])
    if asked.get("turn") == turn:
        return                                          # our answer is still on its way to the next turn
    if j.strict or asked:
        raise AssertionError(f"CONTEXT_INTERPRET asked the founder back{' again' if asked else ''} (NEEDS_INPUT): "
                             f"{questions} -- spec 067 FR-5: answered once on a back-test, never waited on")
    content = needs_input_answer(j.entry, j.founder)
    # keel-web 106 FR-7 (spec 068 FR-4): the page draws the one question with its box -- answered there, once; the wire
    # only where the page draws none (a re-ask reopens the fields: named, then the wire)
    on_page = getattr(j, "corridor", None) and j.corridor.needs_input(content)
    with _step(j, "the context interpret asked back (NEEDS_INPUT): answered once from the entry's own fields "
                  "(spec 067 FR-5; keel-cloud 128 FR-15)", party="founder", kind="note") as h:
        if on_page and on_page.get("via") == "page":
            status, body = None, None
            h.record_wire({"questions": questions, "content": content}, on_page)
        else:
            status, body = j.call("POST", f"/v2/inference-interactions/{interaction_id}/answers", {"content": content},
                                  ok=(200, 201, 202))
            h.record_wire({"questions": questions, "content": content, "page": on_page},
                          {"status": status, "body": body})
    if hasattr(j, "changed"):
        j.changed["needs_input"] = {"questions": questions, "page": on_page or None}
    asked.update(turn=turn, questions=questions)
    j.findings.append({"what": "the context interpret asked back for what the founder had typed (NEEDS_INPUT); "
                               "answered once from the entry's fields", "served": {"questions": questions,
                                                                                   "answered": content}})


def _market_inputs(founder: vs.FounderInputs):
    """`evals/preludes.create_project` reads a classic `FounderInputs`; this is the slice of one
    it touches -- the name and the market -- and nothing else."""
    from types import SimpleNamespace
    return SimpleNamespace(project_name=founder.project_name,
                           market=SimpleNamespace(country=founder.country, region=founder.region,
                                                  language=founder.language))


# ------------------------------------------------------------------------- leg 1b: the welcome

#: Spec 054 FR-5: `leg_welcome` adds at most this much to a journey (the sheet seen to the next open's absence read,
#: Skip at once; the cue walk excluded).
WELCOME_BUDGET_S = 5.0
#: Spec 054 FR-2 b: the two sizes Skip is read at -- the harness's window (no context passes a viewport, so
#: Playwright's default) and the phone (design §5).
WELCOME_SIZES = {"1280x720": {"width": 1280, "height": 720}, "390x844": {"width": 390, "height": 844}}
#: `HTMLMediaElement.error.code` 4 (the source cannot be played): Playwright's bundled Chromium (`evals/conftest.py`)
#: does not decode H.264, so the face may never play there -- a note, never a failure or a DRIFT (054 judgement call 1).
MEDIA_ERR_NO_DECODE = 4
#: keel-web 080's welcome is 86 s; the replay's end is sought past it (or past the duration the face reports).
WELCOME_SECONDS = 86.0
#: `welcome.vtt`'s first cue begins at 0.30 s: before it the live caption line is empty by design (`captionAt`).
FIRST_CAPTION_AT = 0.30


def _playing(face: dict | None) -> tuple[bool, str]:
    """054 judgement call 1 as amended by D31: "playing" is `paused` false at the first read; muted or not is recorded. The clock rising over
    600 ms and `readyState` are recorded, and the clock is required to move only where the browser has decoded enough
    to play (`readyState >= 3` at the second read); a MediaError 4 (no H.264 in the bundled Chromium) is a note."""
    if not face:
        return False, "no guide-face to read"
    # keel-web 081 / design D31: sound on by default where the browser allows it, muted with the glyph lit where it
    # refuses -- either is "playing"; the state is recorded, never required (054 call 1 asked for muted before D31).
    sound = "sound on" if face.get("muted") is False else "muted"
    if MEDIA_ERR_NO_DECODE in (face.get("error"), face.get("errorLater")):
        return True, "the browser cannot decode the mp4 (MediaError 4): recorded, not required"
    if face.get("paused") is not False:
        return False, "the face is paused"
    ready = int(face.get("readyStateLater", face.get("readyState")) or 0)
    rising = float(face.get("currentTimeLater") or 0) > float(face.get("currentTime") or 0)
    # spec 057 run D-01: a face that only reached HAVE_ENOUGH_DATA during the 600 ms (readyState 1 -> 4) has not yet had
    # a frame of the window to play in; its clock is owed a move only where it could already play at the first read.
    if ready >= 3 and int(face.get("readyState") or 0) >= 3 and not rising:
        return False, "the face has decoded enough to play but its clock did not move over 600 ms"
    return True, f"playing, {sound}" if rising else f"asked to play, {sound}, still loading (readyState {ready})"


def leg_welcome(j: Journey, *, walk: bool = False) -> None:
    """Spec 054 FR-2 / FR-3 / FR-5 (keel-cloud 106, keel-web 080, design D24): the guide's welcome at the first open of
    the project, judged and then skipped. Every read goes into `j.guide["welcome"]` (and on S-005's local journey
    `walk` and `replay`), which `_score_guide` scores; the leg itself asserts what the marks do not: the sheet is
    there to judge at all, the face plays muted with its captions (judgement call 1), and the leg's seconds."""
    remote = bool(getattr(j.stack, "is_remote", False))
    walk = walk and not remote
    door = "escape" if walk else "skip"
    guide = vs_screens.GuideWelcome(j.page, j.recorder, j.web_base)
    wire = j.guide_wire
    record: dict = {"profile": "remote" if remote else "local", "door": door}
    j.guide["welcome"] = record

    with _step(j, "the guide's welcome is up at the first open of the project, over an overview that said "
                  "welcomeSeen: false (keel-web 080, D24)", party="founder") as h:
        present = guide.present(timeout_s=10)
        started = time.monotonic()
        record["first_frame"] = {"cues_fired": guide.cues_fired(), "current_time": guide.clock()}
        record["first_open"] = {"present": present, "received": wire.received() if wire else None,
                                "url": j.page.url}
        # spec 073 FR-4 (keel-web 114 FR-1): the clip per scope -- `welcome` under ALL, its four files the same key's
        record["clip"] = guide.clip()
        clip = guide_marks.welcome_clip(j.scope)
        h.record_assert({"present": True, "received": {"welcomeSeen": False, "openersSeen": []},
                         "clip": {"clip": clip, "src": f"/guide/{clip}.mp4"}},
                        {**record["first_open"], "clip": record["clip"]})
        assert present, f"G1: no guide-welcome at the first open ({j.page.url})"
        assert record["clip"].get("clip") == clip and record["clip"].get("src") == f"/guide/{clip}.mp4", record["clip"]
    revision_before = j.revision()

    with _step(j, "Skip is visible, enabled and in view at 1280 x 720 and at 390 x 844, and the sheet's only "
                  "control, before any cue (D24)", party="founder") as h:
        original = j.page.viewport_size or WELCOME_SIZES["1280x720"]
        reads = {}
        for name, size in WELCOME_SIZES.items():
            if j.page.viewport_size != size:
                j.page.set_viewport_size(size)
            reads[name] = guide.skip_in_view()
            if name == "1280x720":
                record["controls"] = guide.controls()
        if j.page.viewport_size != original:
            j.page.set_viewport_size(original)
        record["skip_reads"] = reads
        h.record_assert({size: {"visible": True, "enabled": True, "in_view": True, "hit": True}
                         for size in WELCOME_SIZES}, {"reads": reads, "controls": record["controls"],
                                                      "first_frame": record["first_frame"]})

    with _step(j, "the face plays, with sound where the browser allows it (D31), and the captions are on: the live caption has words and "
                  f"the video carries a captions track ending {vs_screens.WELCOME_CAPTIONS}", party="founder") as h:
        face = record["face"] = guide.face()
        playing, how = _playing(face)
        if not playing and how.startswith("the face has decoded enough"):
            # a decoded face whose clock stood still over the 600 ms: the media clock of a headless Chromium under load
            # (builders and gradle beside the run) starts late -- read it once more after 1.5 s before calling it stalled
            j.page.wait_for_timeout(1500)
            face = record["face"] = guide.face()
            record["face"]["second_read"] = True
            playing, how = _playing(face)
        caption = guide.caption()
        nudged = None
        if not caption and guide.seam():
            # The face never played (no decode), so the clock is still 0 and the caption line is empty until the first
            # caption begins (0.30 s): the seam moves the line there, as a playing video would.
            guide.seek(FIRST_CAPTION_AT + guide_marks.SEEK_PAST)
            caption = nudged = guide.caption()
        if not caption and not guide.seam() and float((face or {}).get("currentTimeLater") or 0) >= FIRST_CAPTION_AT:
            # Remote: the clock passed the first caption during the face read, but the line paints on the next
            # timeupdate (about 250 ms apart) -- read it once more rather than fail a race the founder never sees.
            j.page.wait_for_timeout(600)
            caption = guide.caption()
        track = (face or {}).get("track") or {}
        record["captions"] = {"caption": caption, "visible": guide.caption_visible(), "nudged": nudged is not None,
                              "track": track}
        h.record_assert({"playing": True, "muted": "either (D31)", "caption": "words",
                         "track": f"…/{vs_screens.WELCOME_CAPTIONS}"},
                        {"face": face, "how": how, **record["captions"]})
        assert playing, {"face": face, "why": how}
        assert str(track.get("src") or "").endswith(vs_screens.WELCOME_CAPTIONS), track
        # The line is owed words wherever the seam can move it (local) or the clock has passed the first caption; on
        # the remote profile a face that never played (no decode, or still loading) leaves it empty before 0.30 s.
        if not remote or float((face or {}).get("currentTimeLater") or 0) >= FIRST_CAPTION_AT:
            assert caption.strip(), {"caption": caption, "face": face}
    if MEDIA_ERR_NO_DECODE in ((face or {}).get("error"), (face or {}).get("errorLater")):
        with _step(j, "the bundled Chromium cannot decode the welcome's mp4 (MediaError 4): the face shows its poster; "
                      "the cues run on the seam's clock (judgement call 1) -- a note, not a failure",
                   party="founder", kind="note") as h:
            h.request = {"src": (face or {}).get("src")}
            h.response = {"error": (face or {}).get("error"), "caption": caption, "nudged": nudged is not None}

    seconds = time.monotonic() - started
    if walk:
        _walk_the_cues(j, guide)
    else:
        why = guide_marks.REMOTE_WHY if remote else guide_marks.ELSEWHERE_WHY
        j.guide["notes"] = {"G4": why, "G5": why}
        with _step(j, f"the welcome's cue walk and replays are not run on this journey: {why}", party="founder",
                   kind="note") as h:
            h.request = {"profile": record["profile"], "walk": False}
            h.response = {"unmeasured": ["G4", "G5"]}
    resumed = time.monotonic()

    with _step(j, f"{'Escape' if door == 'escape' else 'Skip'} closes the welcome within a second and posts "
                  "guide-seen {what: WELCOME} once, 204; the same POST again is 204; the revision does not move "
                  "(keel-cloud 106)", party="founder") as h:
        press = guide.escape() if door == "escape" else guide.skip()
        record["press"] = press
        after_press = j.revision()
        status, _ = j.call("POST", j.project("/guide-seen"), {"what": "WELCOME"}, ok=(204, 404, 409, 422))
        record["repeat"] = {"status": status}
        record["revision"] = {"before": revision_before, "after_press": after_press, "after_repeat": j.revision()}
        h.record_assert({"requests": [{"method": "POST", "body": {"what": "WELCOME"}, "status": 204}],
                         "gone_ms": f"<= {guide_marks.GONE_MS}", "repeat": 204, "revision": "unchanged"},
                        {"press": press, "repeat": record["repeat"], "revision": record["revision"]})

    with _step(j, "the next open (a plain goto) shows no welcome, and the wire says welcomeSeen: true, openersSeen []",
               party="founder") as h:
        nxt = guide.absent(after=lambda: j.page.goto(f"{j.web_base}/p/{j.project_id}", wait_until="load"))
        seconds += time.monotonic() - resumed
        record["next_open"] = nxt
        record["wire_after"] = (j.get(j.project("/overview")) or {}).get("guide")
        h.record_assert({"count": 0, "received": {"welcomeSeen": True, "openersSeen": []},
                         "wire": {"welcomeSeen": True, "openersSeen": []}},
                        {**nxt, "wire": record["wire_after"]})

    record["seconds"] = round(seconds, 2)
    with _step(j, f"the welcome leg added {seconds:.1f} s (at most {WELCOME_BUDGET_S:.0f} s: the sheet seen to the "
                  "next open's absence read, the cue walk excluded -- FR-5)") as h:
        h.record_assert({"seconds": f"<= {WELCOME_BUDGET_S}"}, {"seconds": record["seconds"]})
        assert seconds <= WELCOME_BUDGET_S, record["seconds"]

    if walk:
        _replay_twice(j, guide)


def hold_the_welcome_clip(j: Journey) -> None:
    """Spec 073 FR-4 (keel-web 114 FR-1): on a study of one scope the welcome the project opened under -- passed by with
    Skip, as on every journey that does not judge it -- is that scope's clip (`data-clip`), its face, poster and
    captions the same key's files."""
    passed = j.changed.get("welcome_pass") or {}
    clip = guide_marks.welcome_clip(j.scope)
    want = {"shown": True, "clip": clip, "src": f"/guide/{clip}.mp4", "poster": f"/guide/{clip}.jpg",
            "track": f"/guide/{clip}.vtt"}
    with _step(j, f"{j.scope}: the welcome is the scope's own clip, {clip} -- its face, poster and captions "
                  "(keel-web 114 FR-1)", party="founder") as h:
        drawn = {k: passed.get(k) for k in want}
        h.record_assert(want, passed)
        assert drawn == want, drawn


def _walk_the_cues(j: Journey, guide) -> None:
    """FR-3 a / b (S-005, local): the twelve cues as served, then a seam seek to each `at + 0.05` in order, the snippet
    and `cuesFired` read after each. The face is paused first so the page's own clock cannot run on past the walk."""
    with _step(j, "the welcome's twelve cues, as served and walked through the seam in order (design §7.1)",
               party="founder") as h:
        served = guide.served_cues()
        walk = {"served": [{"id": c.get("id"), "at": c.get("at")} for c in served],
                "before": guide.cues_fired() or [], "held": guide.hold_face(), "steps": []}
        for cue in served:
            at = round(float(cue.get("at") or 0) + guide_marks.SEEK_PAST, 2)
            guide.seek(at)
            drawn = guide.wait_cue(str(cue.get("id")))
            walk["steps"].append({"id": cue.get("id"), "seek": at, "cue": drawn, "fired": guide.cues_fired()})
        j.guide["walk"] = walk
        h.add_screenshot(guide._b.screenshot("guide-walked"))
        h.record_assert({"ids": list(guide_marks.WELCOME_CUES)}, walk)


def _replay_twice(j: Journey, guide) -> None:
    """FR-3 d (S-005, local): *Play the welcome again* opens the sheet near 0 s with Skip in view and Skip closes it;
    once more, a seek to the end closes it by itself; neither posts, `welcomeSeen` stays true, the revision unmoved."""
    with _step(j, "Play the welcome again twice: Skip closes the first, the end the second, and neither posts "
                  "guide-seen (keel-web 080 FR-4)", party="founder") as h:
        before = j.revision()
        opened = guide.replay()
        first = {"found": opened["found"], "via": opened["via"], "opened": opened["opened"],
                 "current_time": guide.clock(), "skip": guide.skip_in_view()}
        closed = guide.skip() if opened["opened"] else {"gone_ms": None, "requests": []}
        first.update({"closed": closed["gone_ms"] is not None, "closed_by": "skip",
                      "requests": opened["requests"] + closed["requests"]})
        again = guide.replay()
        second = {"found": again["found"], "via": again["via"], "opened": again["opened"]}
        duration = ((guide.face() or {}).get("duration") or 0) if again["opened"] else 0
        ended = guide.end(max(WELCOME_SECONDS, float(duration)) + 0.5) if again["opened"] else \
            {"gone_ms": None, "requests": []}
        second.update({"closed": ended["gone_ms"] is not None, "closed_by": "end",
                       "requests": again["requests"] + ended["requests"]})
        replay = {"first": first, "second": second,
                  "after": (j.get(j.project("/overview")) or {}).get("guide"),
                  "revision": {"before": before, "after": j.revision()}}
        j.guide["replay"] = replay
        h.record_assert({"requests": 0, "welcomeSeen": True, "revision": "unchanged"}, replay)


def _next_write_after_the_welcome(j: Journey) -> None:
    """FR-2 d (G3): the founder's next write after the welcome was marked seen -- the context step's Save -- as the page
    received its answer, on its first press (`Corridor.context` has no second). keel-cloud's `proposeContext` answers
    202 and carries no `expectedRevision`; any 409 here names G3, not a minute's wait for a card. The wire is then
    detached: the page's `guide-seen` requests over the whole window go into the record (G1)."""
    wire = j.guide_wire
    writes = wire.writes_after_guide()
    saves = list(j.corridor.saves)
    first = writes[0] if writes else (saves[-1] if saves else {})
    record = j.guide.setdefault("welcome", {})
    record["next_write"] = {**first, "presses": len(saves) or 1,
                            "refused": [w for w in writes if w.get("status") == 409]}
    record["page_posts"] = wire.guide_posts()
    record["overviews"] = len(wire.overviews())
    wire.detach()
    j.guide_wire = None
    with _step(j, "the next founder write after the welcome -- the context Save -- answered on its first press, no "
                  "409 (the mark moved no revision: keel-cloud 106)", party="founder") as h:
        h.record_assert({"status": "2xx (proposeContext: 202)", "presses": 1, "refused": []},
                        record["next_write"])
        status = first.get("status")
        assert isinstance(status, int) and 200 <= status < 300 and not record["next_write"]["refused"], (
            f"G3: the next write after the welcome answered {status}", record["next_write"])


# ------------------------------------------------------------------ spec 057: the teaching videos (G6-G12)
#
# keel-web 086 / keel-cloud 109 (contract 22). Every read goes into `j.guide` under the mark's record key; a clip the
# served manifest says is absent costs nothing (no wait) and its mark passes as not applicable (guide_marks).

def _remote(j: Journey) -> bool:
    return bool(getattr(j.stack, "is_remote", False))


def teaching_start(j: Journey) -> None:
    """The manifest read once; the records the later legs fill, keyed as `guide_marks.MARKS` reads them."""
    teach = j.teach = vs_screens.GuideTeaching(j.page, j.recorder, j.web_base)
    manifest = teach.manifest()
    present = sorted(k for k, v in manifest.items() if v.get("present"))
    j.guide["report"] = {"applicable": teach.present("report-read")}
    j.guide["overview"] = {"read_present": teach.present("report-read"),
                           "fails_present": teach.present("report-fails"), "reads": []}
    j.guide["stages"] = {}
    j.guide["explainers"] = {"questions": {}, "bands": {}, "owed_bands": []}
    j.guide["openers"] = {"stages": {}, "final": None}
    j.guide["snippets"] = []
    with _step(j, f"the guide's manifest as keel-web serves it: {len(present)} of {len(manifest)} clips present "
                  "(keel-web 086 FR-1; an absent clip draws nothing and its mark passes as not applicable)") as h:
        h.record_assert({"served": True}, {"present": present,
                                           "absent": sorted(k for k in manifest if k not in present)})


def _overview_guide(j: Journey) -> dict:
    return (j.get(j.project("/overview")) or {}).get("guide") or {}


def _snippet(j: Journey, scope: str) -> None:
    text = vs_screens._tc(j.page.locator(f"{scope} {vs_screens.GUIDE_SNIPPET}"))
    if text:
        j.guide.setdefault("snippets", []).append(text)


def opener(j: Journey, vector: str) -> None:
    """G11 (D25): at the stage's first open, the opener sheet when its clip is present -- read, Skip pressed, the POST
    kept; an absent opener is only looked for (no wait)."""
    if j.teach is None:
        return
    key = guide_marks.OPENERS[vector]
    one: dict = {"present": j.teach.present(key)}
    j.guide["openers"]["stages"][vector] = one
    sheet = vs_screens.GuideWelcome(j.page, j.recorder, j.web_base, sheet=vs_screens.GUIDE_OPENER)
    if not one["present"]:
        one["shown"] = sheet.count() > 0
        return
    with _step(j, f"{vector.lower()}: the opener plays once at the stage's first open, Skip posts "
                  f"{{what: OPENER, stage: {vector}}} (D25)", party="founder") as h:
        one["shown"] = sheet.present(timeout_s=10)
        if one["shown"]:
            _snippet(j, vs_screens.GUIDE_OPENER)
            one["press"] = sheet.skip()
        h.record_assert({"shown": True, "posted": {"what": "OPENER", "stage": vector}}, one)


def openers_final(j: Journey) -> None:
    if j.teach is not None:
        j.guide["openers"]["final"] = list(_overview_guide(j).get("openersSeen") or [])


def explainer_band(j: Journey, vector: str, question: dict) -> None:
    """G10 (D27): on each stage's first question, when its explainer is present, the pill opened -- the card's primary
    disabled while the band plays -- and Skip, the primary back."""
    if j.teach is None:
        return
    key = question.get("dimension")
    clip = guide_marks.EXPLAINERS.get(key)
    if not clip or not j.teach.present(clip):
        return
    j.guide["explainers"]["owed_bands"].append(vector)
    with _step(j, f"the explainer on {key}: its band stands in the field's place and disables the card's primary "
                  "while open; Skip gives both back (keel-web 086 FR-5)", party="founder") as h:
        before = {"disabled_before": j.teach.primary_disabled(), "fields_before": j.teach.fields()}
        opened = j.teach.open_pill("explain")
        band = {"dimension": key, "clip": clip, "opened": opened["opened"], **before,
                "disabled_open": j.teach.primary_disabled(), "fields_open": j.teach.fields()}
        if opened["opened"]:
            if opened["band"].get("snippet"):
                j.guide["snippets"].append(opened["band"]["snippet"])
            band.update(j.teach.band_skip())
        band["disabled_after"] = j.teach.primary_disabled()
        band["fields_after"] = j.teach.fields()
        j.guide["explainers"]["bands"][vector] = band
        h.record_assert({"opened": True, "disabled_open": True, "fields_open": 0, "closed": True,
                         "after": "as before"}, band)


def report_sheet(j: Journey) -> None:
    """G6 (D44): the report's first open plays `report-read` in the sheet over the Overview; Skip posts `{report: true}`
    204, the wire remembers `reportSeen`, and the next open draws none. When the clip is absent, nothing is waited for
    (the later report reads count the sheet: none may come)."""
    if j.teach is None or not j.guide["report"]["applicable"]:
        return
    record = j.guide["report"]
    sheet = vs_screens.GuideWelcome(j.page, j.recorder, j.web_base, sheet=vs_screens.GUIDE_REPORT)
    wire = vs_screens.GuideWire(j.page).attach()
    with _step(j, "the report's first open plays report-read in the sheet; Skip posts {report: true} once, 204, and "
                  "the wire says reportSeen: true (keel-web 086 FR-6, keel-cloud 109)", party="founder") as h:
        try:
            j.page.goto(f"{j.web_base}/p/{j.project_id}", wait_until="load")
            present = sheet.present(timeout_s=15)
            wire.wait_overview(5)
            src = j.page.evaluate("(sel) => { const v = document.querySelector(sel); "
                                  "return v ? (v.currentSrc || v.src || '') : null; }",
                                  f"{vs_screens.GUIDE_REPORT} {vs_screens.GUIDE_FACE}")
            received = next((o["guide"] for o in wire.overviews() if o.get("guide") is not None), None)
            record["first_open"] = {"present": present, "received": received, "src": src}
            if present:
                _snippet(j, vs_screens.GUIDE_REPORT)
                record["press"] = sheet.skip()
        finally:
            wire.detach()
        record["wire_after"] = _overview_guide(j)
        record["next_open"] = sheet.absent(after=lambda: j.page.goto(f"{j.web_base}/p/{j.project_id}",
                                                                      wait_until="load"), seen_key="reportSeen")
        h.record_assert({"present": True, "posted": guide_marks.REPORT, "reportSeen": True, "next open": 0},
                        record)


def overview_read(j: Journey, when: str, board: dict) -> None:
    """G7 (D45): the pills one Overview read drew, beside whether the wire had a failed line then and `lineFailedSeen`."""
    if j.teach is None:
        return
    dims = [d for v in (j.standings or {}).get("vectors") or [] for d in v.get("dimensions") or []]
    j.guide["overview"]["reads"].append({
        "when": when, "pills": board.get("guide_pills") or [], "report_sheet": board.get("report_sheet"),
        "failing": any(d.get("status") in guide_marks.FAILING for d in dims),
        "lineFailedSeen": _overview_guide(j).get("lineFailedSeen")})


def watch_line_failed(j: Journey) -> None:
    """G7's second half (local, the seam): *When a line fails* played to its end posts `{lineFailed: true}` and the
    next open draws it without the dot."""
    x = j.guide.get("overview") if j.teach is not None else None
    last = (x or {}).get("reads") or []
    if not x or not x["fails_present"] or not last or not last[-1]["failing"]:
        return
    if _remote(j):
        j.guide.setdefault("notes", {})["G7"] = guide_marks.REMOTE_SEAM_WHY
        return
    with _step(j, "When a line fails, played to its end, posts {lineFailed: true} and its fresh dot is gone at the "
                  "next open (keel-web 086 FR-6)", party="founder") as h:
        opened = j.teach.open_pill("report-fails")
        if opened["band"].get("snippet"):
            j.guide["snippets"].append(opened["band"]["snippet"])
        duration = float((j.teach.manifest().get("report-fails") or {}).get("duration") or 600)
        ended = j.teach.band_end(duration + 0.5) if opened["opened"] else {"closed": False, "requests": []}
        j.page.goto(f"{j.web_base}/p/{j.project_id}", wait_until="load")
        j.page.get_by_test_id("report-views").first.wait_for(state="visible", timeout=30_000)
        fails = [p for p in j.teach.pills() if guide_marks.is_pill(p, "report-fails")]
        watched = {"opened": opened["opened"], **ended, "fresh_after": fails[0].get("fresh") if fails else None,
                   "wire_after": _overview_guide(j)}
        x["watched"] = watched
        h.record_assert({"requests": [guide_marks.LINE_FAILED], "fresh_after": False,
                         "lineFailedSeen": True}, watched)


def stage_band(j: Journey, vector: str) -> None:
    """G8 / G9 (D46 / D47): on the stage page `vector_page` left open, when both chapters are present, the pill's band
    -- chip *1 of 2* and chapter 1's clip; through the seam (local) a seek past chapter 1's end, chip *2 of 2* and
    chapter 2's clip -- then Skip. Absent chapters: recorded, nothing pressed."""
    if j.teach is None:
        return
    b2b = vs.is_b2b(j.entry)
    keys = guide_marks.MONEY_CHAPTERS[b2b] if vector == "COMMERCIAL" else guide_marks.STAGE_CHAPTERS[vector]
    one: dict = {"chapters": list(keys), "b2b": b2b, "applicable": all(j.teach.present(k) for k in keys)}
    j.guide["stages"][vector] = one
    if not one["applicable"]:
        one["pills"] = j.teach.pills()
        return
    if not j.page.locator("[data-testid='guide-pill-stage']").count():
        # keel-web 155 FR-9 (the founder, 2026-10-31): *How to read these charts* -- the stage page's pill and band --
        # is behind the build flag VITE_KEEL_SHOW_CHART_GUIDE, off on every build until the clips are re-recorded; with
        # no pill drawn the chapters cannot be played, so G8 / G9 are not applicable, named, never a pass
        one.update(applicable=False, not_drawn="keel-web 155 FR-9: the chart guide is behind VITE_KEEL_SHOW_CHART_GUIDE "
                                               "(off on this build): no stage pill drawn", pills=j.teach.pills())
        return
    with _step(j, f"the {vector.lower()} page's band plays two chapters, {keys[0]} then {keys[1]}, the chip 1 of 2 "
                  "then 2 of 2 (keel-web 086 FR-7)", party="founder") as h:
        opened = j.teach.open_pill("stage")
        band = opened["band"]
        one.update({"opened": opened["opened"], "chip_first": band.get("chip"), "src_first": band.get("src"),
                    "seam": j.teach.seam()})
        if band.get("snippet"):
            j.guide["snippets"].append(band["snippet"])
        if opened["opened"] and one["seam"]:
            first = float((j.teach.manifest().get(keys[0]) or {}).get("duration") or 0)
            j.teach.seek(first + 0.05)
            one["chip_second"] = j.teach.wait_chip("2 of 2")
            one["src_second"] = j.teach.band().get("src")
        elif not one["seam"]:
            j.guide.setdefault("notes", {})["G8"] = guide_marks.REMOTE_SEAM_WHY
        if opened["opened"]:
            one.update(j.teach.band_skip())
        h.record_assert({"chip": ["1 of 2", "2 of 2"], "chapters": list(keys), "closed": True}, one)


def captions_read(j: Journey) -> None:
    """G12 (D42): every present clip's served `/guide/<key>.vtt`, its project words (the text is not kept)."""
    if j.teach is None:
        return
    clips = {}
    manifest = j.teach.manifest()
    for key, row in sorted(manifest.items()):
        if row.get("present"):
            text = j.teach.vtt(key)
            clips[key] = {"served": text is not None, "words": guide_marks.project_words(text),
                          "cues": (text or "").count("-->")}
    # spec 059: the three page clips are read with the rest; `present` and `manifest` let G12 say none was skipped
    j.guide["captions"] = {"clips": clips, "snippets": list(j.guide.get("snippets") or []),
                           "present": sorted(k for k, row in manifest.items() if row.get("present")),
                           "manifest": len(manifest)}


# ------------------------------------------------------- spec 059: Interviews › Sent reworked (G13-G17)
#
# keel-web 088 / keel-cloud 111 (contract 24). The founder journey (S-005, `j.teach` set) holds the Interviews sheet up
# at its first open of Sent and judges it; every other open of Sent, on every journey, passes it by
# (`iv_screens.pass_interviews_sheet`, through `Interviews.land` / `Persona.sent`). The readings go into `j.guide`.

def _downloads(page):
    """A press that downloads a file, read back as text."""
    def press(click) -> str:
        from pathlib import Path                              # noqa: PLC0415
        with page.expect_download(timeout=20_000) as got:
            click()
        return Path(got.value.path()).read_text(encoding="utf-8")
    return press


def _guide_on(j: Journey) -> bool:
    """keel-web 088 `interviewsGuideOn`: the Interviews placements only on a contract-24 cloud."""
    return "interviewsSeen" in _overview_guide(j)


def interviews_sheet(j: Journey, sent) -> dict | None:
    """G13 (spec 059 FR-1): the founder's first open of Sent, the sheet held up -- `page-interviews-first` read, Skip
    pressed, the POST kept -- then the wire's `interviewsSeen` and the next open (none). Every later open of Sent is kept
    by the Sent-open helper in the record's `later`. Returns what W1 drew (or None), as `Interviews.land` does."""
    record = j.guide["interviews"] = {"judged": True, "applicable": j.teach.present(iv_screens.INTERVIEWS_CLIP),
                                      "later": []}
    sheet = vs_screens.GuideWelcome(j.page, j.recorder, j.web_base, sheet=iv_screens.GUIDE_INTERVIEWS)
    wire = vs_screens.GuideWire(j.page).attach()
    with _step(j, "Sent's first open plays page-interviews-first in the sheet; Skip posts {interviews: true} once, "
                  "204, and the wire says interviewsSeen: true (keel-web 088 FR-0, keel-cloud 111)",
               party="founder") as h:
        try:
            walked = sent.land(j.project_id, sheet="hold")
            present = sheet.present(timeout_s=iv_screens.SHEET_WAIT_S if record["applicable"] else 3)
            src = j.page.evaluate("(sel) => { const v = document.querySelector(sel); "
                                  "return v ? (v.currentSrc || v.src || '') : null; }",
                                  f"{iv_screens.GUIDE_INTERVIEWS} {vs_screens.GUIDE_FACE}")
            received = next((o["guide"] for o in reversed(wire.overviews())
                             if isinstance(o.get("guide"), dict) and "interviewsSeen" in o["guide"]), None)
            record["first_open"] = {"present": present, "received": received, "src": src}
            if present:
                _snippet(j, iv_screens.GUIDE_INTERVIEWS)
                record["press"] = sheet.skip()
        finally:
            wire.detach()
        record["wire_after"] = _overview_guide(j)
        record["next_open"] = sheet.absent(
            after=lambda: j.page.goto(f"{j.web_base}/p/{j.project_id}/interviews/sent", wait_until="load"),
            seen_key="interviewsSeen", screen=".sent__kinds")
        h.record_assert({"present": True, "posted": guide_marks.INTERVIEWS, "interviewsSeen": True, "next open": 0},
                        record)
    return walked


def sent_pill(j: Journey) -> None:
    """G14's Sent half (keel-web 088 FR-1, D43): *How this page works* opens the band in the pill's place -- chapter 1
    *Where to start* on `page-interviews-first`, through the seam (local) chapter 2 *This page* on `page-sent` -- and
    Skip gives the pill back. Chapters absent: the pills read, nothing pressed."""
    if j.teach is None:
        return
    one: dict = {"applicable": all(j.teach.present(k) for k in guide_marks.SENT_CHAPTERS) and _guide_on(j)}
    j.guide.setdefault("page_pills", {})["sent"] = one
    pills = lambda: [p for p in j.teach.pills() if p.get("testid") == "guide-pill-page"]  # noqa: E731
    if not one["applicable"]:
        one["pills"] = pills()
        return
    with _step(j, "Sent's pill How this page works opens the band in its own place: Chapter 1 of 2 · Where to start, "
                  "then 2 of 2 · This page; Skip gives the pill back (keel-web 088 FR-1)", party="founder") as h:
        one["pills"] = pills()
        opened = j.teach.open_pill("page")
        band = opened["band"]
        one.update({"opened": opened["opened"], "chip_first": band.get("chip"), "src_first": band.get("src"),
                    "seam": j.teach.seam(),
                    "in_place": j.page.evaluate(
                        "() => !!document.querySelector('.sent__guide [data-testid=guide-band]') && "
                        "!document.querySelector('.sent__guide [data-testid=guide-pill-page]')")})
        if band.get("snippet"):
            j.guide["snippets"].append(band["snippet"])
        if opened["opened"] and one["seam"]:
            first = float((j.teach.manifest().get(guide_marks.SENT_CHAPTERS[0]) or {}).get("duration") or 0)
            j.teach.seek(first + 0.05)
            one["chip_second"] = j.teach.wait_chip("2 of 2")
            one["src_second"] = j.teach.band().get("src")
        elif not one["seam"]:
            j.guide.setdefault("notes", {})["G14"] = guide_marks.REMOTE_SEAM_WHY
        if opened["opened"]:
            one.update(j.teach.band_skip())
        one["pill_back"] = len(pills()) == 1
        h.record_assert({"chips": list(guide_marks.SENT_CHIPS), "in place": True, "closed": True, "pill back": True},
                        one)


def sent_reading(j: Journey, when: str, sent=None) -> None:
    """G15 and G17 (keel-web 088 FR-1, FR-3), on the guide journey: Sent's regions top to bottom and every control
    named *How it works*; each role card's count beside the wire's kinds and the register's own rows."""
    if j.teach is None:
        return
    sent = sent or iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    me = j.get("/v2/me") or {}
    # keel-web 187 (spec 154, IM30 retired): Sent draws no who-asks band on either door -- who asks is on each kind's
    # card (*{Face} asks*); 088's band is owed nowhere now
    band_owed = False
    if band_owed:
        try:
            j.page.get_by_test_id("persona-line").wait_for(state="visible", timeout=15_000)
        except Exception:  # noqa: BLE001 - its absence is the mark's to read
            pass
    with _step(j, f"Sent {when}: top to bottom the kicker and total, the pill, the who-asks band, the role cards, the "
                  "links, no How it works; each card's count in its action row as the register counts "
                  "(keel-web 088 FR-1, FR-3)", party="founder") as h:
        order = sent.order()
        register = j.get(j.project("/invitations")) or {}
        drawn = sent.register()
        cards = sent.kinds()
        pill_owed = any(j.teach.present(k) for k in guide_marks.SENT_CHAPTERS) and _guide_on(j)
        x = j.guide.setdefault("sent_order", {"readings": [], "band_owed": False})
        x["readings"].append({"when": when, **order, "pill_owed": pill_owed, "band_owed": band_owed})
        x["band_owed"] = x["band_owed"] or band_owed
        counts = {"when": when, "cards": cards, "drawn_rows": len(drawn),
                  "kinds": [{k: kind.get(k) for k in ("label", "respondentType", "linksMade", "answered", "aim")}
                            for kind in register.get("kinds") or []],
                  "invitations": [{"respondentType": v.get("respondentType"), "status": v.get("status")}
                                  for v in register.get("invitations") or []]}
        j.guide.setdefault("role_counts", {"readings": []})["readings"].append(counts)
        h.record_assert({"order": list(guide_marks.SENT_ORDER), "how it works": 0,
                         "counts": {k["label"]: guide_marks.role_count_words(k) or "nothing sent yet"
                                    for k in counts["kinds"]}},
                        {"order": order, "cards": cards})


def links_reading(j: Journey, when: str, sent=None) -> None:
    """G16 (keel-web 088 FR-4): the links table over every link -- its frame (heading, range, Next, the search row),
    Next once past ten, one row's name searched then cleared, *Made* sorted and sorted back, and the .csv downloaded."""
    sent = sent or iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    with _step(j, f"the links table {when}: one name searched and cleared, Made sorted both ways, the range and Next, "
                  "Download (.csv) in the search row with every link (keel-web 088 FR-4)", party="founder") as h:
        rows = sent.register()
        n = len((j.get(j.project("/invitations")) or {}).get("invitations") or [])
        frame = sent.links()
        one: dict = {"when": when, "n": n, "drawn": len(rows), "frame": frame}
        if n > guide_marks.PAGE_SIZE:
            one["next_page"] = sent.go_next()
        if frame.get("search"):
            texts = {r.get("Who"): " ".join(str(r.get(k) or "") for k in ("Who", "Format", "Status")).lower()
                     for r in rows}
            term = next((w for w in frame.get("rows") or [] if w and
                         sum(w.lower() in t for t in texts.values()) == 1), None)
            if term:
                found = sent.search(term)
                cleared = sent.search("")
                one["search"] = {"term": term, "found": found["rows"], "range": found["range"],
                                 "cleared": {"rows": cleared["rows"], "range": cleared["range"]}}
        sort = sent.sort("made")
        one["sort"] = {**sort, "back": sent.sort("made")}
        text = sent.download(_downloads(j.page))
        one["csv"] = {"header": (text.splitlines() or [""])[0], "lines": guide_marks.csv_lines(text)}
        j.guide.setdefault("links", {"readings": []})["readings"].append(one)
        want, on = guide_marks.range_owed(n)
        h.record_assert({"n": n, "range": want, "next": on, "csv lines": n + 1,
                         "sort": ["descending", "ascending", "descending"]}, one)


# ----------------------------------------------------------------------------- leg 2: interpret

def leg_interpret_problem(j: Journey) -> None:
    """The problem seed typed into the chat (the entry's own problem statement), PROBLEM_INTERPRET's
    card, and *Yes, that's the problem* -- which chains the PROBLEM calibration questions."""
    try:
        card = j.corridor.seed(j.project_id, "PROBLEM", j.founder.problem_seed, resend=getattr(j, "retries", 0))
    finally:
        _resent(j, "PROBLEM")
    want = vs.problem_result(j.entry)
    with _step(j, "the problem card is the entry's own interpretation", party="founder") as h:
        h.record_assert(want["statement"] if j.strict else "a statement", card["claim"])
        assert card["claim"].strip(), card
        if j.strict:
            assert card["claim"] == want["statement"], card
    j.corridor.confirm_seed("PROBLEM", j.scope)
    with _step(j, "the confirmed statement and the offer's name are the entry's, on the wire") as h:
        review = j.get(j.project("/review/PROBLEM")) or {}
        h.record_assert({"statement": card["claim"]}, {"statement": review.get("statement")})
        assert review.get("statement") == card["claim"], review.get("statement")


def _resent(j: Journey, vector: str | None = None) -> None:
    """Spec 062: each time the back-test's founder sent a seed again (the chat refused the model's answer or asked),
    a finding -- with the product's own diagnostic for every refused job of that vector's screen (062 follow-up,
    2026-10-22: 11-issen's PROBLEM seed was refused four times and the chat said only *a shape this step can't use*;
    the reason, P1 on the word *apps*, was in the interaction row alone)."""
    resent = list(getattr(j.corridor, "resent", None) or [])
    if resent:
        j.corridor.resent = []
    refused: list[dict] = []
    if resent or vector:
        screen = {"PROBLEM": "PROBLEM_INTERPRET", "SOLUTION": "SOLUTION_MECHANISM"}.get(vector or "")
        try:
            rows = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
        except Exception:  # noqa: BLE001 - the diagnostic is evidence, never the end of the walk
            rows = []
        refused = [{"status": r.get("status"), "diagnostic": r.get("diagnostic") or r.get("refusal")}
                   for r in rows if (screen is None or r.get("screen") == screen)
                   and r.get("status") in TERMINAL_BAD | {"RESULT_INVALID"}]
    for n, row in enumerate(resent):
        finding = {"what": f"{row['vector']} seed sent again", "refused": row["chat said"]}
        # spec 064 FR-9 (keel-web 093): a refusal on Keel's door leads with the web's own words -- the anchor kept
        if vs_screens.REFUSED_LEAD in str(row["chat said"]):
            finding["anchor"] = vs_screens.REFUSED_LEAD
        if n < len(refused):
            finding["diagnostic"] = refused[n]
        j.findings.append(finding)
    if refused and not resent:
        j.findings.append({"what": f"{vector} seed refused", "diagnostics": refused})


def leg_interpret_solution(j: Journey) -> None:
    """The solution seed, SOLUTION_MECHANISM's card and *Looks right* (which chains the SOLUTION
    calibration), and then **the idea as the solution's first question** (keel-web 063 S2): the three lines
    the mechanism drafted, read on the Check screen under *Solution · 1 of n*, saved untouched -- Save is the
    approval the lock and every invitation wait on."""
    try:
        card = j.corridor.seed(j.project_id, "SOLUTION", j.founder.solution_seed, resend=getattr(j, "retries", 0))
    finally:
        _resent(j, "SOLUTION")
    m = j.entry.solution_mechanism
    with _step(j, "the mechanism card draws the entry's own actor, trigger, mechanism and output",
               party="founder") as h:
        want = [m["trigger"], m["mechanism"], m["output"]] if j.strict else []
        missing = [part for part in want if part not in card["text"]]
        h.record_assert(want, card)
        assert card["text"].strip(), card
        assert not missing, missing
    with _step(j, "the mechanism card offers no *Someone else would use it* (keel-web 070 F8): who decides is asked "
                  "once, on the persona step", party="founder") as h:
        offered = [words for words in vs_screens.SOMEONE_ELSE_USES if words in card["text"]]
        h.record_assert([], offered)
        assert not offered, offered
    j.corridor.confirm_seed("SOLUTION")
    view = _wait_calibration(j, "SOLUTION")
    typed = j.founder.idea_name
    _idea_unnamed(j, typed)
    seen = j.corridor.idea_check(typed)
    j.framing["idea"] = [seen]
    _hold_the_name_suggestion(j, seen)
    _hold_the_brand_plate(j, seen)
    reveal_heard_once(j, seen)
    if seen["reloaded"]:
        # runs/DRIFT.md #78, closed by keel-web 066 (IdeaCheck refills from the served idea): spec 041 reloaded the page
        # once. The page object still reloads (so the bundle shows what followed), and the journey fails here.
        with _step(j, f"{j.entry.id}: DRIFT #78 came back -- S2 drew three empty lines and needed a reload "
                      "(closed by keel-web 066)", party="founder") as h:
            h.record_assert({"reloaded": False}, {"reloaded": True, "lines after the reload": seen["lines"]})
            raise AssertionError("DRIFT #78 came back: S2's lines were empty until the page was reloaded")
    with _step(j, "S2: What it is carries keel-web 066's live counter, n / 5 words, and Save is off over five "
                  "(keel-cloud 090 L5, D14)", party="founder") as h:
        counter = seen.get("counter") or {}
        drawn_words = len(seen["lines"]["what"].split())
        over = counter.get("over") or {}
        want = {"drawn": {"text": f"{drawn_words} / 5 words", "over": False, "save_enabled": drawn_words > 0},
                "over": {"typed": over.get("typed"), "text": f"{len(str(over.get('typed')).split())} / 5 words",
                         "over": True, "save_enabled": False},
                "named": {"text": f"{len(typed.split())} / 5 words", "over": False, "save_enabled": True}}
        named = dict(counter.get("named") or {})
        waiting = named.pop("waiting", None)
        seen_counter = {**counter, "named": named}
        h.record_assert(want, {**counter, "named_waiting": waiting})
        if not j.strict and (j.feedback.get("idea") or {}).get("served"):
            # a back-test idea that arrived named (14-code-four): the box is pre-filled and Save stays off until an
            # edit, which is the page's rule for a served name, not spec 066's counter on an empty box -- recorded, not
            # held (the finding on the name itself is already named)
            j.findings.append({"what": f"{j.entry.id}: S2's counter read on a pre-filled name box ({seen['lines']['what']!r}); "
                                       "the empty-box counter rule was not held", "served": counter})
        else:
            assert seen_counter == want, json.dumps({"screen": counter, "want": want}, indent=2)
            assert len(str(counter["over"]["typed"]).split()) == 6, counter
    with _step(j, "S2: the idea's how and belief are the mechanism's, the what line the name the founder typed "
                  "(keel-cloud 097 F7), under Solution · 1 of n, and Save approved them on the wire",
               party="founder") as h:
        idea = j.get(j.project("/idea")) or {}
        want = vs.idea_view(j.entry)
        total = len(view.get("questions") or []) + STAGE_OFFSET["SOLUTION"]
        name = vs.idea_name_of(typed)
        h.record_assert({**({k: want[k] for k in ("how", "belief")} if j.strict else {}), "typed": typed, "name": name,
                         "approved": True, "progress": f"Solution · 1 of {total}"},
                        {"screen": seen, "wire": idea})
        assert all((idea.get(k) or "").strip() for k in ("what", "how", "belief")), idea
        assert {k: idea.get(k) for k in ("how", "belief")} == {k: seen["lines"][k] for k in ("how", "belief")}, (
            idea, seen["lines"])
        assert not (idea.get("what") or "").lower().startswith("imagine"), idea
        assert idea.get("what") == name, (idea.get("what"), name)
        assert idea.get("approved") is True, idea
        assert idea.get("shortName") == idea.get("what"), idea
        _hold_frame(seen["frame"], "SOLUTION", 1, total)
        if j.strict:
            assert {k: seen["lines"][k] for k in ("how", "belief")} == {k: want[k] for k in ("how", "belief")}, (
                seen["lines"], want)
            assert idea.get("shortName") == vs.idea_name(j.entry), (idea, vs.idea_name(j.entry))
        j.idea_name = str(idea.get("shortName") or "")
        # spec 118 FR-4c(d) (keel-cloud 185 FR-2, keel-web 156 FR-3): the plain words of what it is, Keel's suggestion the
        # walk accepted (or the founder's own), which the strangers' card composes beside the name
        j.idea_what_it_is = idea.get("whatItIs")
        j.idea_line = idea.get("line") or None
        _note_what_it_is(j, idea)                                       # spec 130 (keel-cloud 197 FR-3)
        # spec 064 FR-5b (keel-cloud 121 J1, keel-web 097): the idea's notes are recomputed on every read and never
        # refuse. Spec 107 (keel-cloud 175): a word the founder typed is never noted -- 05-paidly's scripted how says
        # *platform*, but so does its own solution seed, so its card carries no J1 note, like every other golden card
        j.feedback.setdefault("idea_notes", idea.get("notes"))
        if j.strict:
            words = [n.get("word") for n in idea.get("notes") or [] if n.get("rule") == "J1"]
            owed = vs.expected_j1(j.entry, idea.get("audienceWords") or ())
            assert [w.lower() for w in words] == [w.lower() for w in owed], (idea.get("notes"), owed)
        named = j.feedback.setdefault("idea", {})
        named.update({"stored": idea.get("what"), "approved": idea.get("approved"), "typed_name": name})
        if not NAME_ON_THE_WIRE:
            named["screen"] = seen["unnamed"]
    if not NAME_ON_THE_WIRE:
        with _step(j, "S2 demands the name (keel-web 070 F7): the what box empty with its placeholder *Name it in up "
                      "to five words*, 0 / 5 words and Save off, until the founder typed one", party="founder") as h:
            want = {"value": "", "placeholder": feedback_marks.NAME_PLACEHOLDER, "save_enabled": False}
            h.record_assert(want, seen["unnamed"])
            if not j.strict and (j.feedback.get("idea") or {}).get("served"):
                # a back-test idea that arrived named (14-code-four): the box opened on the served name; the empty-box
                # demand is recorded, not held (the name itself is already a finding)
                j.findings.append({"what": f"{j.entry.id}: S2 opened on the served name {seen['unnamed'].get('value')!r}; "
                                           "the empty-box demand (keel-web 070 F7) was not held", "seen": seen["unnamed"]})
            else:
                assert seen["unnamed"] == want, seen["unnamed"]
    if typed != m["short_name"]:
        with _step(j, f"{j.entry.id}: the founder named the idea {typed!r} on S2, not the mechanism card's "
                      f"{m['short_name']!r} (keel-cloud 090, D14)", party="founder") as h:
            plan = j.get(j.project("/plan")) or {}
            h.record_assert({"shortName": vs.idea_name_of(typed), "plan.idea.what": vs.idea_name_of(typed)},
                            {"idea": idea, "plan.idea": plan.get("idea")})
            assert j.idea_name == vs.idea_name_of(typed) != m["short_name"], (j.idea_name, m["short_name"])
            assert len(typed.split()) <= 5, typed
            assert ((plan.get("idea") or {}).get("what")) == j.idea_name, plan.get("idea")


#: Spec 046 T004: True names the idea on the wire (`PUT idea`) before S2, so the screen opens on the name and its Save
#: approves it -- the stand-in until keel-web 070's S2 (the wire phase). False, since 070: S2 opens empty and the
#: journey types the name there.
NAME_ON_THE_WIRE = False


def _idea_unnamed(j: Journey, typed: str) -> None:
    """keel-cloud 097 F7 (spec 046 FM4): Keel no longer drafts the idea's name. The mechanism card landed with `what`
    null (no r11 seed carries a product name -- `vs.seed_idea_name`), and the server refuses an unnamed idea: approve
    is 422 IDEA_NAME_REQUIRED (097 call 16), and so is `PUT idea` with an empty name; neither writes. The journey then
    names it -- on the wire, `PUT idea` with the name it types (`NAME_ON_THE_WIRE`), until S2 types it."""
    seed_name = vs.seed_idea_name(j.founder.solution_seed)
    with _step(j, "the idea arrives unnamed (keel-cloud 097 F7): what is null, approve and an empty name are refused "
                  "422 IDEA_NAME_REQUIRED, and nothing is written", party="founder", kind="assert") as h:
        idea = j.get(j.project("/idea")) or {}
        revision = j.revision()
        named_on_arrival = not j.strict and (seed_name is not None or idea.get("what"))
        if named_on_arrival:
            # the two refusal probes are for an unnamed idea; on a named one they would write (a back-test seed that
            # names its product), so they are not sent
            approve = empty = None
            approve_body = empty_body = {}
        else:
            approve, approve_body = j.call("POST", j.project("/idea/approve"), {"expectedRevision": revision},
                                           ok=(200, 422))
            empty, empty_body = j.call("PUT", j.project("/idea"), {
                "expectedRevision": revision, "what": "", "how": idea.get("how"), "belief": idea.get("belief")},
                ok=(200, 422))
        after = j.get(j.project("/idea")) or {}
        refusals = {"approve": {"status": approve, "code": _refusal(approve_body)},
                    "empty": {"status": empty, "code": _refusal(empty_body)}}
        j.feedback["idea"] = {"seed_name": seed_name, "served": idea.get("what"), "refusals": refusals,
                              "typed": typed, "named_on": "wire" if NAME_ON_THE_WIRE else "screen"}
        h.record_assert({"seed name": None, "what": None, "approve": [422, feedback_marks.IDEA_NAME_REQUIRED],
                         "empty": [422, feedback_marks.IDEA_NAME_REQUIRED], "revision": revision},
                        {"seed name": seed_name, "idea": idea, "refusals": refusals, "after": after,
                         "bodies": [approve_body, empty_body]})
        if named_on_arrival:
            # a back-test seed may name the product (14-code-four's does, in every sentence); 097 F7 is a rule for
            # Keel's drafting, not for the founder's words -- what the wire served is recorded as a finding for the
            # judge (did Keel copy the seed's name into `what`?) and the walk goes on, naming it as the founder would
            j.findings.append({"what": "the idea arrived named (keel-cloud 097 F7 says Keel drafts no name): the seed "
                                       f"names {seed_name!r}, the wire served what={idea.get('what')!r}",
                               "served": {k: idea.get(k) for k in ("what", "approved", "shortName")}})
        else:
            assert seed_name is None, seed_name
            assert idea.get("what") is None and idea.get("approved") is False, idea
            for refusal in refusals.values():
                assert (refusal["status"], refusal["code"]) == (422, feedback_marks.IDEA_NAME_REQUIRED), refusals
        assert after.get("approved") is False and (named_on_arrival or after.get("revision") == revision), after
    if not NAME_ON_THE_WIRE:
        return
    with _step(j, f"the journey names the idea {vs.short_name(j.entry)!r} on the wire (PUT idea, spec 046 T004 until "
                  "keel-web 070's page objects) -- not approved until S2's Save", party="founder", kind="protocol") as h:
        body = {"expectedRevision": j.revision(), "what": vs.short_name(j.entry), "how": idea.get("how"),
                "belief": idea.get("belief")}
        _, named = j.call("PUT", j.project("/idea"), body)
        j.page.reload(wait_until="load")
        h.record_wire(body, named)
        assert named.get("what") == vs.idea_name_of(vs.short_name(j.entry)) and named.get("approved") is False, named


# ----------------------------------------------------------------------------- leg 3: calibrate

def _hold_frame(frame: dict, vector: str, position: int, total: int) -> None:
    """keel-web 063 FR-003 / FR-009: *Stage · k of n*, n dots with the k-th the hollow one (a question's
    Answer, Check and Choose share it), and the side nav locked with no link in it."""
    assert frame["progress"] == f"{STAGE_WORD[vector]} · {position} of {total}", frame
    assert frame["dots"] == total and frame["now"] == position, frame
    assert frame["done"] == position - 1, frame
    assert frame["nav_locked"] and frame["nav_links"] == 0, frame
    # Spec 054 FR-2 e (G1): the welcome never returns once seen -- no sheet over any corridor frame.
    assert frame.get("welcome", 0) == 0, frame


def _typed_labels(answer: vs.CalibrationAnswer) -> list[str]:
    """The entry's typed items, in its order: the list `pickedIndex` indexes (spec 104 FR-1)."""
    return [item.get("label") for item in (answer.listed or {}).get("items") or []]


def _drafted_labels(question: dict) -> list[str]:
    """The rows the Choose screen draws: the list Keel drafted, saved untouched on the Check screen."""
    return [row.get("label") for row in (question.get("draft") or {}).get("items") or []]


def _drafted_rows(question: dict) -> list[dict]:
    return [row for row in (question.get("draft") or {}).get("items") or [] if isinstance(row, dict)]


def keel_suggested(question: dict) -> list[dict]:
    """Spec 112 FR-2 (keel-cloud 171 FR-2): the drafted rows served `suggested: true` on Adoption friction -- Keel's one
    one-time step, last, with its why (`suggestedWhy` on the wire) -- as `{label, why}`, in the drafted order. Read off
    the flag, never by diffing labels; `[]` on every other dimension (Compatibility's and Purchase friction's marks are
    not this finding's)."""
    if question.get("dimension") != ADOPTION_KEY:
        return []
    return [{"label": row.get("label"), "why": row.get("suggestedWhy") or row.get("suggested_why")}
            for row in _drafted_rows(question) if row.get("suggested")]


def _keels_suggestion(question: dict) -> bool:
    """Spec 138 FR-1: where a row served `suggested: true` is Keel's own -- Adoption friction (keel-cloud 171: Keel's
    one one-time step, last) and Purchase friction (Keel's suggested step). On Compatibility keel-cloud 121 marks ONE
    of the founder's own conditions `suggested` (the one most likely to be missing, with `suggestedWhy`): the row is
    the founder's, reworded by Keel's capital letter at most, so the flag says nothing about whose it is there."""
    return question.get("dimension") in (ADOPTION_KEY, PURCHASE_FRICTION_KEY)


def _founders_rows(question: dict) -> list[str]:
    """Spec 112 FR-2: the drafted rows a typed label may be found near -- every row but a `suggested` one, which is
    Keel's (keel-cloud 171) and never the founder's reworded. Spec 138 FR-1: the drop holds on Adoption friction and
    Purchase friction alone (`_keels_suggestion`); on Compatibility and every other dimension every drafted row is the
    founder's (cycle 13's 10-palus SOLUTION stop: the picked condition was the one 121 marked, and was dropped)."""
    keels = _keels_suggestion(question)
    # spec 147 FR-3 (keel-cloud 236 FR-2): the suggestion the review added at the Check is Keel's, never the founder's
    added = set(question.get("review_suggested") or [])
    return [row.get("label") for row in _drafted_rows(question) if not (keels and row.get("suggested"))
            and row.get("label") not in added]


#: Spec 108 FR-1: the modals folded to one word -- a reworded tense (*could be forwarded* / *can be forwarded*).
_MODALS = frozenset({"could", "can", "would", "will"})
#: The words a label's content is read without: articles, prepositions, pronouns, the verb *to be*, the modals and
#: the *s* of a possessive. *No* / *not* / *nobody* are kept -- a negation is content.
_NOT_CONTENT = frozenset("""a an the to of on in at by for with from into onto over up out off as and or but if so
    that this these those it its they them their theirs there he him his she her we us our you your my me i
    is are was were be been being am s""".split()) | _MODALS
#: A negation is never folded away: two labels are near only where they carry the same ones (*can't* reads *not*).
_NEGATIONS = frozenset({"no", "not", "never", "nobody", "none", "nothing", "without"})


def _fold(word: str) -> str:
    """One word folded (spec 108 FR-1): a modal to *can*; the inflections *-s / -ed / -ing* taken off, then a last
    *e* (so *pair* / *paired*, *charge* / *charging*, *glasses* / *glass* fold alike). Short words are kept."""
    if word in _MODALS:
        return "can"
    if word == "t":
        return "not"
    for suffix in ("ing", "ed", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3 and not word.endswith("ss"):
            word = word[:-len(suffix)]
            break
    return word[:-1] if word.endswith("e") and len(word) > 3 else word


def _folded_words(label: str) -> list[str]:
    """A label's words, lowercased, a possessive *'s* and punctuation dropped (any other apostrophe splits), each
    folded."""
    text = re.sub(r"['\u2019]s\b", "", (label or "").lower())
    return [_fold(w) for w in re.findall(r"[a-z0-9]+", text)]


def _content_words(label: str) -> frozenset[str]:
    return frozenset(w for w in _folded_words(label) if w not in _NOT_CONTENT)


def nearest_rows(want: str, rows: list[str], typed: list[str]) -> list[str]:
    """Spec 108 FR-1: the drafted rows nearest a typed label that no row equals, by the nearest tier that has any:
    (1) the same words once folded (`_folded_words`); (2) a row carrying every content word of the typed label;
    (3) a row whose content words are all the typed label's and at least half of them (13-aircaps 2026-10-30 drafted
    *Wear the glasses, paired to the phone* as *Pair the glasses to their phone*, which drops *wear*). A row that is
    another of the founder's typed labels word for word is the founder's own, never a candidate, nor is a row whose
    negations differ (*not*, *no*, *never* ...). One row back is the pick; none or more than one, the stop of spec 104 stands."""
    folded, content = _folded_words(want), _content_words(want)
    others = [row for row in rows if row != want and row not in typed
              and _content_words(row) & _NEGATIONS == content & _NEGATIONS]
    tiers = (
        lambda row: _folded_words(row) == folded,
        lambda row: bool(content) and content <= _content_words(row),
        lambda row: bool(content) and bool(_content_words(row)) and _content_words(row) <= content
        and 2 * len(_content_words(row)) >= len(content),
    )
    for near in tiers:
        found = [row for row in others if near(row)]
        if found:
            return found
    return []


def keel_left_out(question: dict, answer: vs.CalibrationAnswer) -> list[str]:
    """Spec 108 FR-2: the typed rows the draft left out -- no drafted row of that label and none near it -- in the
    entry's order. Spec 143 FR-2 (keel-cloud 232 FR-3): a row the review changed (its `typed` the founder's words) or
    put aside (`putAside`) is present, never left out."""
    typed, rows = _typed_labels(answer), _drafted_labels(question)
    draft = question.get("draft")
    # spec 147 FR-3 (keel-cloud 236 FR-1): Keel's rows are read back too -- a row it drafted near a typed one and the
    # review then changed or put aside is found by the words it was saved with (`as_drafted`: its `typed`), present
    near_rows = _founders_rows(question) + [w for w in vs.as_drafted(draft) if w and w not in rows]
    # spec 112 FR-2: a suggested row (keel-cloud 171) is Keel's, never near a typed one
    return [label for label in typed if label not in rows and not vs.held_by_review([label], draft)
            and not nearest_rows(label, near_rows, typed)]


def _choose_label(j: Journey, question: dict, answer: vs.CalibrationAnswer) -> tuple[str, int]:
    """The one item Choose picks, and its row on the drafted list: the entry's own (its `pickedIndex`, which
    indexes the entry's TYPED items). Spec 104 FR-1: on a live journey Keel's list writer may draft rows of its own
    beside the founder's (21-codyco 2026-10-30 prepended *Forward unanswered calls to Codyco*), so the row is found
    by its label, never by the index. Spec 108 FR-1: the drafted list should keep the founder's labels word for word
    (spec 081) but sometimes rewords one (21-codyco's compatibility draft moved *could* to *can* the same day), so
    where no row equals the typed label the one nearest row (`nearest_rows`) is picked and a DRIFT finding names the
    rewording; where no row or more than one is that near the walk stops by name, never a fall-back to row 0 -- and
    where none is (FR-2), a finding names the typed rows the draft left out. The golden walk (`strict`) is
    unchanged: the scripted list is the entry's own, the index is its row. Spec 112 FR-2 (keel-cloud 171 FR-2, FR-3):
    the pick never lands on a row served `suggested` (Adoption friction's one-time step, Keel's) unless the entry's
    typed pick is that row word for word -- a typed label found on both is the founder's row, and the near rows of
    spec 108 are the founder's rows alone (`_founders_rows`). Spec 138 FR-3: that rule is read on Adoption friction
    and Purchase friction (`_keels_suggestion`); on Compatibility a `suggested` row is the founder's own (keel-cloud
    121), so the first row equal to the typed label is the pick and a near one is found as on any founder row."""
    typed = _typed_labels(answer)
    index = (answer.listed or {}).get("pickedIndex") or 0
    if j.strict and not vs.review_changed(question.get("draft")):
        return typed[index], index
    want = typed[index]
    rows = _drafted_labels(question)
    founders = _founders_rows(question)
    if want in rows:
        keels = _keels_suggestion(question)
        flagged = [keels and bool(row.get("suggested")) for row in _drafted_rows(question)]
        at = next((i for i, label in enumerate(rows) if label == want and not flagged[i]), rows.index(want))
        return want, at
    key = question.get("dimension")
    changed = review_changed_pick(question, want)
    if changed is not None:
        # spec 143 FR-2 (keel-cloud 232 FR-3): the review changed the founder's row -- picked by its label as served (the
        # changed words), never put back
        j.findings.append({"what": f"the review changed the founder's row '{want}' to '{rows[changed]}' (keel-cloud "
                                   "232); picked as served", "served": {"dimension": key, "typed": want,
                                                                        "label": rows[changed], "rows": rows}})
        return rows[changed], changed
    aside = next((row for row in vs.put_aside_of(question.get("draft")) if vs.typed_is(want, row)), None)
    if aside is not None:
        # spec 144 FR-2 (keel-cloud 233 FR-3 / FR-4): the review put the planned pick aside -- the pick falls to the first
        # founder row still on the list (recorded), never put back; none left stops by name
        fell = first_founder_row(question, typed)
        if fell is None:
            # spec 147 FR-3 (keel-cloud 236 FR-2): the suggestion the review added in its place is a valid pick; spec
            # 149 FR-3 (keel-cloud 243 FR-3): several may stand now -- Keel's row in place of the planned pick first
            rows_served = _drafted_rows(question)
            suggested = [(i, row.get("label")) for i, row in enumerate(rows_served)
                         if row.get("label") in set(question.get("review_suggested") or [])]
            by = vs.replaced_by(aside, question.get("draft"))
            fell = next(((i, label) for i, label in suggested if by and vs._same_words(label, by)),
                        suggested[0] if suggested else None)
        if fell is None:
            raise vs.VectorsScriptError(f"{key}: the founder's picked item {want!r} was put aside by the review "
                                        "(keel-cloud 233) and no founder row is left on the list -- never put back")
        at, label = fell
        picked = {"planned": want, "why": aside.get("why"), "picked": label, "row": at}
        # spec 149 FR-3 (keel-cloud 243 FR-4): the pair, where one stands -- Keel's row in place of the planned pick
        # (`replacedBy`), and the row picked in place of another (`inPlaceOf`)
        by = vs.replaced_by(aside, question.get("draft"))
        if by:
            picked["replacedBy"] = by
        stood_for = vs.in_place_of(next((i for i in vs.served_items(question.get("draft"))
                                         if vs._same_words(i.get("label"), label)), None))
        if stood_for:
            picked["inPlaceOf"] = stood_for
        if isinstance(getattr(j, "review_picks", None), dict):
            j.review_picks[key] = picked
        to = "Keel's review suggested in its place (keel-cloud 236 FR-2)" \
            if label in set(question.get("review_suggested") or []) else "the first founder row still on the list"
        j.findings.append({"what": f"the review put the founder's picked row '{want}' aside (keel-cloud 233); the pick "
                                   f"fell to {to}, '{label}'",
                           "served": {"dimension": key, **picked, "rows": rows}})
        return label, at
    near = nearest_rows(want, founders, typed)
    if len(near) == 1:
        j.findings.append({"what": f"DRIFT: Keel reworded the founder's row '{want}' as '{near[0]}' (spec 081)",
                           "served": {"dimension": key, "typed": want, "drafted": near[0], "rows": rows}})
        return near[0], rows.index(near[0])
    said = f"Keel drafted {rows!r}, the founder typed {typed!r}"
    if near:
        said += f"; {len(near)} rows are as near ({near!r}, spec 108 FR-1)"
    else:
        left_out = keel_left_out(question, answer)
        if left_out:
            j.findings.append({"what": f"{vs.NAMES.get(key, key)}: Keel left out: "
                                       + ", ".join(f"'{label}'" for label in left_out),
                               "served": {"dimension": key, "drafted": rows, "typed": typed, "left out": left_out}})
            said += f"; Keel left out {left_out!r} (spec 108 FR-2)"
    raise vs.VectorsScriptError(
        f"{key}: the founder's picked item {want!r} is not on the drafted list (spec 104 FR-1); {said}")


def first_founder_row(question: dict, typed: list[str]) -> tuple[int, str] | None:
    """Spec 144 FR-2: the first row on the served list that is the founder's -- its label one they typed (folded as
    `_folded_words` reads it) or its `typed` their words (a row the review changed) -- never Keel's suggestion where the
    mark is Keel's (`_keels_suggestion`); `(row, label as served)`, or None where none is left."""
    keels = _keels_suggestion(question)
    folded = {tuple(_folded_words(t)) for t in typed}
    added = set(question.get("review_suggested") or [])              # spec 147 FR-3: the review's, Keel's own
    for at, row in enumerate(_drafted_rows(question)):
        if (keels and row.get("suggested")) or row.get("label") in added:
            continue
        label = row.get("label")
        if tuple(_folded_words(label)) in folded or any(vs.typed_is(t, row) for t in typed):
            return at, label
    return None


def review_changed_pick(question: dict, want: str) -> int | None:
    """Spec 143 FR-2 (keel-cloud 232 FR-3): the drafted row the review changed from the founder's `want` (its `typed`
    their words), by its place on the drafted list; None where no row carries it."""
    items = (question.get("draft") or {}).get("items") or []
    return next((i for i, row in enumerate(items) if vs.typed_is(want, row)), None)


def keel_added(question: dict, answer: vs.CalibrationAnswer) -> list[str]:
    """Spec 104 FR-3: the drafted rows the entry did not type, in the drafted order -- what the product invented. Spec
    112 FR-2 (keel-cloud 171 FR-2): on Adoption friction the rows served `suggested: true` (`keel_suggested`), read off
    the flag instead of diffing labels -- Keel's own step is marked, so a reworded founder row is never called Keel's.
    Spec 138 FR-2: elsewhere a drafted row the founder typed once folded (`_folded_words`: case, stops, spacing -- 10-palus'
    *Could wait ...* for the typed *could wait ...*) is the founder's, and a row near a typed label no row equals
    (`nearest_rows`, spec 108's DRIFT) is the founder's reworded -- neither is *Keel added*. A row Keel marked
    `suggested` where the mark is Keel's (Purchase friction's step, `_keels_suggestion`) stays Keel's unless typed word
    for word."""
    if question.get("dimension") == ADOPTION_KEY:
        return [row["label"] for row in keel_suggested(question)]
    typed = _typed_labels(answer)
    draft = question.get("draft")
    added = set(question.get("review_suggested") or [])
    # spec 147 FR-3 (keel-cloud 236 FR-1): every row read by the words it was saved with -- a changed row's `typed` (the
    # founder's, or Keel's own where the review rewrote Keel's row), a put-aside row's -- so a row the review moved is
    # the same row it was on the draft, and a Keel's row put aside is present
    said = [(row, row.get("typed") or row.get("label")) for row in _drafted_rows(question)
            if row.get("label") not in added]
    said += [(row, row.get("typed")) for row in vs.put_aside_of(draft) if row.get("typed")]
    words = [w for _, w in said]
    founders = [w for row, w in said if w in set(_founders_rows(question)) or row.get("typed")
                or row in vs.put_aside_of(draft)]
    folded = {tuple(_folded_words(label)) for label in typed}
    near = {row for label in typed if label not in words for row in nearest_rows(label, founders, typed)}
    keels = _keels_suggestion(question)
    aside = vs.put_aside_of(draft)
    # spec 143 FR-2 (keel-cloud 232 FR-3): a row the review changed from one the founder typed is theirs, never Keel's;
    # spec 147 FR-3: the review's own suggestion is named apart (`_name_keel_added`); a Keel's row put aside is named by
    # its words, *(put aside)*
    out = []
    for row, w in said:
        if w in typed or any(vs.typed_is(label, row) for label in typed):
            continue
        if (keels and row.get("suggested")) or (tuple(_folded_words(w)) not in folded and w not in near):
            out.append(f"{w} (put aside)" if row in aside else row.get("label"))
    return out


def keel_unmarked(question: dict, answer: vs.CalibrationAnswer) -> list[str]:
    """Spec 112 FR-2, beyond its letter (tasks.md): on Adoption friction the drafted rows that are neither typed, nor
    near a typed one (spec 108), nor marked `suggested` -- a row keel-cloud 171 FR-1 says the writer never drafts (the
    founder's efforts only, Keel's one step marked). 104's *Keel added* signal for them is kept so an unmarked invention
    is still named."""
    if question.get("dimension") != ADOPTION_KEY:
        return []
    typed = _typed_labels(answer)
    founders = _founders_rows(question)
    near = {row for label in typed if label not in founders for row in nearest_rows(label, founders, typed)}
    return [label for label in founders if label not in typed and label not in near]


def _name_keel_added(j: Journey, key: str, question: dict, answer: vs.CalibrationAnswer) -> None:
    """Spec 104 FR-3: one finding per picked dimension whose drafted list carries rows the entry did not type. No
    fault; the judge reads it. Spec 112 FR-2: on Adoption friction the finding names Keel's marked step and its why --
    *Adoption friction: Keel suggested: '...' -- why* -- and, apart, any row drafted unmarked (`keel_unmarked`)."""
    if key == ADOPTION_KEY:
        suggested = keel_suggested(question)
        if suggested:
            j.findings.append({"what": f"{vs.NAMES[key]}: Keel suggested: " + ", ".join(
                f"'{row['label']}' -- {row['why'] or '(no why served)'}" for row in suggested),
                "served": {"dimension": key, "drafted": _drafted_labels(question), "typed": _typed_labels(answer),
                           "suggested": suggested}})
        unmarked = keel_unmarked(question, answer)
        if unmarked:
            j.findings.append({"what": f"{vs.NAMES[key]}: Keel added, unmarked: "
                                       + ", ".join(f"'{label}'" for label in unmarked),
                               "served": {"dimension": key, "drafted": _drafted_labels(question),
                                          "typed": _typed_labels(answer), "added": unmarked}})
        return
    added = keel_added(question, answer)
    if added:
        j.findings.append({"what": f"{vs.NAMES[key]}: Keel added: " + ", ".join(f"'{label}'" for label in added),
                           "served": {"dimension": key, "drafted": _drafted_labels(question),
                                      "typed": _typed_labels(answer), "added": added}})
    # spec 147 FR-3 (keel-cloud 236 FR-2): the suggestion the review added at the Check -- Keel's own, named as Keel's rows
    # are, never a stop
    suggested = vs.review_suggested(question.get("draft"), question.get("answer_draft")) \
        if question.get("review_suggested") else []
    if suggested:
        # spec 149 FR-3 (keel-cloud 243 FR-3): a suggestion in place of a row put aside says which
        j.findings.append({"what": f"{vs.NAMES[key]}: Keel's review suggested at the Check: " + ", ".join(
            f"'{row['label']}'" + (f" in place of '{row['inPlaceOf']}'" if row.get("inPlaceOf") else "")
            + f" -- {row['why']}" for row in suggested)
            + (" (keel-cloud 243 FR-3)" if any(row.get("inPlaceOf") for row in suggested) else " (keel-cloud 236 FR-2)"),
            "served": {"dimension": key, "drafted": _drafted_labels(question), "typed": _typed_labels(answer),
                       "suggested": suggested}})


#: Spec 116 FR-2 (keel-web 150 FR-1): Current solution's question before 150 -- the served words, kept by 150 only where
#: the context serves no job (never on a walk: step 1 always types one).
CURRENT_SOLUTION_OLD_QUESTION = "How do they deal with it today?"
CURRENT_SOLUTION_KEY = "problem.current_solution_satisfaction"
BUYER_PAYER_KEY = "commercial.buyer_payer_alignment"


def choose_faults(choose: dict | None, key: str, *, row: int | None, b2b: bool = False) -> list[dict]:
    """Spec 116 FR-1 (keel-web 149): one Choose as the walk read it -- the radio found by its label (spec 104) and the
    `pickedIndex` the press PUT equal to `row`, the drafted row that label was found at (`_choose_label`), never the
    drawn position. Buyer and payer since spec 132 FR-10 (keel-web 168 FR-3): picked by index, never by label -- two
    options at most, *Nobody else* first (index 0) and one option holding every role joined with *and*
    (`vs_screens.roles_joined`, index 1), the served index the one pressed (`row`); the title *Which one do you want to
    test?*, the recall line naming the roles, a belief under each option, and the bar's case -- *the one you pick* before
    a pick, the roles in a sentence, *nobody else* on Nobody else (`vs_screens.buyer_payer_bar`); a list holding only
    *Nobody else* no radiogroup but the statement (`BUYER_PAYER_CONFIRM_ONLY`) and its belief, sent as 0. Every miss is
    one fault `{what, drawn, want}`.

    Spec 139 FR-3 (keel-web 175 FR-3): on a B2B study (`b2b`, the served `CalibrationView.b2b`) the bar is the
    decision-maker's present-tense form (`vs_screens.BUYER_PAYER_BAR_B2B`) -- *the one you pick* before a pick, the roles
    after it, *Nobody else* its one *for* answer with no *Decided alone counts as support.*; where the user pays, 149 /
    173's bar as before."""
    if not choose:
        return [{"what": "no Choose screen was read", "drawn": choose, "want": "the pick"}]
    faults: list[dict] = []

    def fault(what: str, drawn, want) -> None:
        if drawn != want:
            faults.append({"what": what, "drawn": drawn, "want": want})

    label, options = choose.get("label"), list(choose.get("options") or [])
    if key in (COMPATIBILITY_KEY, ADOPTION_KEY) and "asked_line" in choose:
        # spec 154 FR-0 (keel-web 186 FR-2, keel-cloud 245 FR-3): under the picked row, the served question -- *Asked as
        # "..."* -- or *Keel will ask this row as written.*; the writing line waited out (90 s) before the read (a Choose
        # read without the key is a reading from before 186, held to the pick alone)
        line = choose.get("asked_line") or {}
        if line.get("kind") in ("asked", "as_written", "writing") or line.get("wire"):
            # owed where the wire serves the row's question by then (keel-cloud 245 FR-4); where it serves none -- the
            # Save's asked job not started before the Choose (on keel-cloud dfdad66a Adoption friction's starts at the
            # Choose's Save) -- nothing can be drawn, and the leg files it as a finding instead
            fault("the asked line under the pick (keel-web 186)", line.get("kind") in ("asked", "as_written"), True)
        if line.get("kind") == "asked":
            fault("the asked line's lead", (line.get("lead") or "").startswith(vs_screens.CHOOSE_ASKED_LEAD), True)
            fault("the asked line's question", bool(line.get("question")), True)
        elif line.get("kind") == "as_written":
            fault("the as-written line's words", line.get("text"), vs_screens.CHOOSE_ASKED_AS_WRITTEN)
    if key != BUYER_PAYER_KEY:
        fault("the pick by label", label in options, True)
        fault("the served pickedIndex", choose.get("served_index"), row)
        return faults
    nobody = vs.NOBODY_ELSE[1]
    fault("the served pickedIndex", choose.get("served_index"), row)
    if choose.get("confirm"):
        # keel-web 168 T006: only *Nobody else* -- a statement to confirm, no radiogroup, Continue sends 0
        fault("the statement", choose.get("statement"), vs_screens.BUYER_PAYER_CONFIRM_ONLY)
        fault("the pick", row, vs_screens.BUYER_PAYER_NOBODY_INDEX)
        fault("a belief under the statement", len(choose.get("beliefs") or []), 1)
        return faults
    fault("the pick by index", choose.get("index"), row)
    fault("the Choose title", choose.get("prompt"), vs_screens.BUYER_PAYER_CHOOSE_PROMPT)
    fault("Nobody else drawn first", options[:1], [nobody])
    fault("two options at most", len(options) <= 2, True)
    roles = list(choose.get("roles") or [])
    joined = vs_screens.roles_joined(roles)
    if roles:
        drawn = " ".join((options[1] if len(options) > 1 else "").split())
        fault("one option holding every role", drawn.startswith(joined), True)
        tail = f"Who else has to agree: {', '.join(roles)}, from your last answer."
        recall = choose.get("recall") or ""
        if not recall.endswith(tail):
            faults.append({"what": "the recall line", "drawn": recall, "want": f"... {tail}"})
    fault("a belief under each option", len(choose.get("beliefs") or []), len(options))
    before = vs_screens.buyer_payer_bar((choose.get("test_before") or {}).get("bar"))
    fault("the bar before a pick", (before or {}).get("case"), "unpicked")
    after = vs_screens.buyer_payer_bar((choose.get("test") or {}).get("bar"))
    fault("the bar after the pick", ((after or {}).get("case"), (after or {}).get("who")),
          ("nobody", vs_screens.BUYER_PAYER_NOBODY) if row == vs_screens.BUYER_PAYER_NOBODY_INDEX
          else ("role", vs_screens.role_in_sentence(joined)))
    # spec 137 FR-3 (keel-web 173 FR-5, keel-cloud 213 FR-5c): *decided alone* counts as support where Nobody else is
    # tested, and only there; spec 139 FR-3 (keel-web 175 FR-3, judgement call 2): never on the decision-maker's link,
    # whose bar names it in the present
    fault("the bar's form", ((before or {}).get("b2b"), (after or {}).get("b2b")), (b2b, b2b))
    fault("the bar says deciding alone counts", (after or {}).get("alone"),
          row == vs_screens.BUYER_PAYER_NOBODY_INDEX and not b2b)
    return faults


def answer_boxes_faults(seen: dict | None, key: str, text: str | None) -> list[dict]:
    """Spec 116 FR-2 (keel-web 150): one typed Answer as the walk read it -- where the screen drew Current solution's two
    boxes, each held to the corpus Answer split as 150 splits it (`vs_screens.split_answer`), the second box's heading,
    and the question naming the people and the job (*How do {actor_plural} {job} today?*, never the old served words);
    on every Answer the draft POST's one text, the boxes joined (`join_answer`) or the one box's text trimmed -- and
    since keel-web 177 (spec 140 FR-4b), where the draft carried `how`, its two fields, each box as typed. Every miss is
    one fault `{what, drawn, want}`."""
    if not seen or not text:
        return []
    faults: list[dict] = []

    def fault(what: str, drawn, want) -> None:
        if drawn != want:
            faults.append({"what": what, "drawn": drawn, "want": want})

    two = "boxes" in seen
    what, how = vs_screens.split_answer(text)
    if two:
        fault("the two boxes", seen.get("boxes"), {"what": what, "how": how})
    if "sent_how" in seen:
        # spec 140 FR-4b (keel-web 177 FR-1, keel-cloud 228): the page sends the two boxes apart -- `answer` the first,
        # `how` the second (`""` when it is empty) -- so the draft is read as its two fields where `how` is present
        fault("the draft's two fields", {"answer": seen.get("sent_answer"), "how": seen.get("sent_how")},
              {"answer": what.strip(), "how": how.strip()} if two else {"answer": text.strip(), "how": ""})
    else:
        fault("the draft's one Answer", seen.get("sent_answer"),
              vs_screens.join_answer(what, how) if two else text.strip())
    if two and key == CURRENT_SOLUTION_KEY:
        fault("the second box's heading", seen.get("how_question"), vs_screens.CURRENT_SOLUTION_HOW_QUESTION)
        asked = seen.get("question") or ""
        if not vs_screens.CURRENT_SOLUTION_ASKED.match(asked) or asked == CURRENT_SOLUTION_OLD_QUESTION:
            faults.append({"what": "the question names the people and the job", "drawn": asked,
                           "want": "How do {actor_plural} {job} today?"})
    return faults


IMPORTANCE_KEY = "problem.importance"
COMPATIBILITY_KEY = "solution.compatibility"
FREQUENCY_KEY = "problem.frequency"
PURCHASE_FRICTION_KEY = "commercial.purchase_friction"
COMMITMENT_KEY = "commercial.commitment"


def said_faults(screen: dict | None, key: str, *, b2b: bool) -> list[dict]:
    """Spec 117 FR-1 / FR-3 (keel-web 153, keel-cloud 179): what one founder screen says it tests, as the walk read it --
    the Answer hint on Importance (`IMPORTANCE_ANSWER_HINT`) and Compatibility (`COMPATIBILITY_ANSWER_HINT`, the people
    or none); Commitment's Check bar (153's naming the deciders on a B2B study, today's elsewhere); on the Choose
    screens of Purchase friction and Compatibility the title *Which one do you want to test?* (`CHOOSE_PROMPT`; Buyer
    and payer's is `choose_faults`'), Purchase friction's intro and its bar before and after the pick, and the box's
    kept-conditions line on Compatibility alone (before and after the pick); Frequency's range hint under its boxes.
    Spec 129 (keel-web 164 W5, W8): Purchase friction's bar is the stage card's framing, by the time box as walked
    (`vectors_screens.purchase_friction_choose_bar`), and a single question's intro says the escape only where the
    question draws the chip, in its words. Every miss is one fault `{what, drawn, want}`."""
    if not screen:
        return []
    faults: list[dict] = []

    def fault(what: str, drawn, want) -> None:
        if drawn != want:
            faults.append({"what": what, "drawn": drawn, "want": want})

    kind = screen.get("screen")
    if kind == "answer":
        # spec 139 FR-3 (keel-web 175 FR-2, FR-7): the chip's line on every list Answer, and Importance's own row tagged
        # *yours* where it is drawn
        if "leave_out_line" in screen:
            fault("the chip's line", screen.get("leave_out_line"), vs_screens.LEAVE_OUT_LINE)
        if screen.get("chip") is not None:
            fault("the chip pressed", screen.get("chip"), vs_screens.LEAVE_OUT_CHIP)
        if screen.get("own_row"):
            fault("the own row's tag", (screen.get("own_row") or {}).get("tag"), vs_screens.OWN_ROW_TAG)
        hint = " ".join(str(screen.get("hint") or "").split())
        if key == IMPORTANCE_KEY:
            fault("the Answer hint", hint, vs_screens.IMPORTANCE_ANSWER_HINT)
        elif key == COMPATIBILITY_KEY and not vs_screens.COMPATIBILITY_ANSWER_HINT.match(hint):
            # spec 132 FR-10 (keel-web 168 FR-1): the people once, the list's own count and cap, no *Up to 25 words*
            faults.append({"what": "the Answer hint", "drawn": hint,
                           "want": vs_screens.COMPATIBILITY_ANSWER_HINT_WANT})
    elif kind == "check" and key == COMMITMENT_KEY:
        bar = vs_screens.commitment_bar((screen.get("test") or {}).get("bar"))
        fault("the Commitment bar", (bar or {}).get("case"), "decider" if b2b else "same")
    elif kind == "check" and key == BUYER_PAYER_KEY and screen.get("rows"):
        # spec 139 FR-3 (keel-web 175 FR-1): *Nobody else* first, locked, before the two fixed role rows
        first = (screen.get("rows") or [{}])[0]
        fault("Nobody else drawn first on Check", (first.get("nobody_else"), first.get("text"), first.get("locked")),
              (True, vs.NOBODY_ELSE[1], True))
    elif kind == "choose":
        if key in (PURCHASE_FRICTION_KEY, COMPATIBILITY_KEY):
            fault("the Choose title", screen.get("prompt"), vs_screens.CHOOSE_PROMPT[key])
        if key == PURCHASE_FRICTION_KEY:
            fault("the Choose intro", screen.get("intro"), vs_screens.PURCHASE_FRICTION_CHOOSE_INTRO)
            # spec 129 (keel-web 164 W8): the bar in the stage card's framing -- before the time is typed *under your
            # time*, then *under {the time as typed}*, *quick or not needed* where no time is asked or it is not sure
            timed = bool(screen.get("duration_drawn"))
            said = None if screen.get("duration_unsure") == "ticked" else vs_screens.duration_said(screen.get("duration"))
            # spec 132 FR-9 (keel-web 166 FR-2): where the time is asked, the box holds its belief and bar until the
            # time is given -- before a pick the pending line and no bar; after the pick the muted line naming the
            # step (`keeltest-waiting`) and no `.keeltest__b`; then the bar for the time typed, or *not sure*'s
            fault("the bar before a pick", (screen.get("test_before") or {}).get("bar") or "",
                  "" if timed else vs_screens.purchase_friction_choose_bar(timed))
            if timed:
                waiting = screen.get("waiting") or ""
                held = waiting.startswith("Say how long ") and waiting.endswith(
                    " takes on their side, or that you're not sure.")
                fault("the held box's line before the time", waiting if not held else "held",
                      "held")
                fault("no bar before the time", screen.get("waiting_bar") or "", "")
            fault("the bar after the pick", (screen.get("test") or {}).get("bar"),
                  vs_screens.purchase_friction_choose_bar(timed, said))
        if key == COMPATIBILITY_KEY:
            # spec 139 FR-3 (keel-web 175 FR-4): a fact's bar *... say no.*, never *say partly, or no.*
            faults += vs_screens.compatibility_bar_faults((screen.get("test") or {}).get("bar"))
        kept = vs_screens.COMPATIBILITY_KEPT_NOTE if key == COMPATIBILITY_KEY else ""
        fault("the box's line before a pick", screen.get("note_before") or "", kept)
        fault("the box's line after the pick", screen.get("note") or "", kept)
    elif kind == "single" and key == FREQUENCY_KEY:
        fault("the range hint", screen.get("range_hint"), vs_screens.FREQUENCY_RANGE_HINT)
    if kind == "single" and screen.get("intro") and "chip_served" in screen:
        # spec 129 (keel-web 164 W5): the intro's escape only where the question draws the chip, in its words
        found = vs_screens.CALIBRATION_ESCAPE_ANY.search(screen["intro"])
        chip = screen.get("chip_served")
        fault("the intro's escape", found.group(0) if found else None,
              vs_screens.CALIBRATION_ESCAPE.format(chip=chip) if chip else None)
    return faults


def leg_calibrate(j: Journey, vector: str) -> None:
    """One stage, on its screens, one dimension a screen (keel-web 063): CALIBRATION_QUESTIONS READY; each
    single question answered the way the entry answers it; each list dimension's Answer typed (the
    founder's words, `POST calibration/{vector}/draft`), its Check screen waited out while Keel drafts the
    list and saved untouched, and where it picks its Choose screen picking the entry's own item. Asserted
    on the screens -- every screen's *Stage · k of n*, dots and locked nav; each drafted list the entry's own
    words; the *Keel will test* box (none pre-picked on Choose) the entry's belief sentence; the stage's last
    primary naming the next stage -- and on the wire: the slice, every answer stored (a list's items with
    code's positional codes, its `asked` faces, its picked index, its phrase), the review complete with the
    entry's belief sentences and LEFT_OUT exactly where the founder was unsure."""
    view = _wait_calibration(j, vector)
    with _step(j, f"{vector.lower()}: the calibration offers exactly the registry's slice, in order",
               party="founder") as h:
        keys = [q.get("dimension") for q in view.get("questions") or []]
        want = vs.founder_keys(j.entry, vector)
        h.record_assert(want, keys)
        assert keys == want, keys
    j.corridor.wait_questions()
    answers = {a.dimension: a for a in j.founder.calibration[vector]}
    total = len(view.get("questions") or []) + STAGE_OFFSET[vector]
    questions = view.get("questions") or []
    if questions:
        explainer_band(j, vector, questions[0])
    conflicts = len(j.corridor.conflicts)
    for question in questions:
        key = question["dimension"]
        answer = answers[key]
        if not vs.is_list(key):
            if key == "commercial.existing_sacrifice" and not answer.unsure:
                _old_cost_on_the_wire(j, question, answer)
            j.framing[key] = [j.corridor.single(question, answer.as_wire())]
            if key in ("commercial.existing_sacrifice", "commercial.price") and j.framing[key][0].get("chain"):
                # spec 096 FR-2: the rate box is drawn from the view as it was before this screen's own save (`view`,
                # read once before the walk); the save then moves it to the entry's own rate
                _hold_the_chain_screen(j, key, j.framing[key][0], drawn_rate=view.get("hourlyRate"))
            if key == "commercial.price":
                _hold_the_price_boxes(j, j.framing[key][0])
                _hold_the_price_sent(j, j.framing[key][0])
                _hold_the_free_pill(j, j.framing[key][0])
            continue
        _keep_draft(j, question, "first", None)
        if answer.unsure:
            j.framing[key] = [j.corridor.list_answer(question, None)]
            continue
        seen = [j.corridor.list_answer(question, answer.text)]
        drafted = _wait_calibration(j, vector)
        question = next((q for q in drafted.get("questions") or [] if q.get("dimension") == key), question)
        _keep_draft(j, question, "answer", answer.text)
        seen.append(_check_screen(j, question, key))
        _hold_check_intro(j, question, seen[-1])
        if seen[-1].get("review_hold") is not None:
            # spec 144 FR-1 / FR-2 (keel-cloud 233): what the hold did, and Choose picks on the list as the review left it
            question = _after_the_review(j, vector, question, seen[-1])
        if key == COMMITMENT_KEY:
            _hold_commitment_check(j, question, seen[-1])
        if key == PURCHASE_FRICTION_KEY:
            _read_purchase_steps(j)                    # spec 175 FR-5 (keel-cloud 288 FR-16)
        if key in vs.PICKED:
            if not j.strict:
                _name_keel_added(j, key, question, answer)
            if key == BUYER_PAYER_KEY:
                # spec 132 FR-3 / FR-10 (keel-web 168 FR-3): Buyer and payer's Choose is picked by index -- 1, every role
                # the Answer names joined, wherever it names one (never *Nobody else*: Palus's board); 0 where it names
                # nobody (a statement to confirm) -- never by a role's label
                pick = vs.buyer_payer_pick(j.entry)
                seen.append(j.corridor.list_choose(question, None, index=pick))
                seen[-1]["row"] = pick
                seen[-1]["roles"] = vs.buyer_payer_roles(j.entry)
                j.framing[key] = seen
                continue
            try:
                label, row = _choose_label(j, question, answer)
            except vs.VectorsScriptError:
                # spec 104 FR-1: the walk stops here, by name, with what was drafted beside what was typed
                with _step(j, f"{key}: the founder's picked row is on Keel's drafted list, found by its label "
                              "(spec 104 FR-1)", party="founder") as h:
                    h.record_assert({"picked": _typed_labels(answer)[(answer.listed or {}).get("pickedIndex") or 0]},
                                    {"drafted": _drafted_labels(question)})
                    raise
            # spec 118 FR-2 (keel-cloud 182 FR-1, keel-web 155 T021): Purchase friction's Choose takes the founder's time
            # beside the step -- the entry's own `duration`, sent on the save
            # spec 130 (keel-cloud 199 FR-4): *not sure* where the entry's sources give no time (`walker_duration`)
            duration = vs.walker_duration(j.entry) if key == vs.PURCHASE_FRICTION_KEY else None
            seen.append(j.corridor.list_choose(question, label, duration=duration,
                                           wire_question=lambda: served_question(j, vector, key, label)))
            seen[-1]["row"] = row       # spec 116 FR-1: the drafted row the label was found at
            _choose_after_the_review(j, question, seen[-1])
        j.framing[key] = seen
    refused = j.corridor.conflicts[conflicts:]
    if refused:
        # runs/DRIFT.md #80, closed by keel-cloud 091 FR-A (`GET calibration/{vector}` reads the interaction first and
        # the project second, so a READY is always over the drafted project): spec 041 pressed again after the poll.
        # Spec 042 keeps the page object's second press only so the bundle shows what followed, and fails here.
        with _step(j, f"{j.entry.id}: DRIFT #80 came back -- {len(refused)} {vector.lower()} write(s) refused 409 "
                      "after a redraft (closed by keel-cloud 091)", party="founder") as h:
            h.record_assert({"refused": 0}, refused)
            raise AssertionError(f"DRIFT #80 came back: {json.dumps(refused)}")

    with _step(j, f"{vector.lower()}: every screen reads {STAGE_WORD[vector]} · k of {total} with its dots, "
                  "the side nav locked, and the stage's last primary names the next stage",
               party="founder") as h:
        frames = {k: [s["frame"] for s in j.framing[k]] for k in keys}
        exit_label = vs_screens.stage_exit(vector, j.scope)     # spec 071: the scope's last stage goes to Before
        h.record_assert({"total": total, "exit": exit_label}, frames)
        for position, key in enumerate(keys, start=1 + STAGE_OFFSET[vector]):
            for frame in frames[key]:
                _hold_frame(frame, vector, position, total)
        last = j.framing[keys[-1]][-1]
        if not answers[keys[-1]].unsure:
            assert last["primary"] == exit_label, last["primary"]

    with _step(j, f"{vector.lower()}: each drafted list is the entry's own on its Check screen, Choose "
                  "opens with nothing picked, and the Keel-will-test box reads the entry's belief",
               party="founder") as h:
        mismatches = []
        lower_case = []
        for key in keys:
            seen = j.framing[key]
            if not vs.is_list(key) or answers[key].unsure:
                continue
            check = next(s for s in seen if s["screen"] == "check")
            choose = next((s for s in seen if s["screen"] == "choose"), None)
            if choose is not None and not choose.get("confirm"):
                # spec 132 FR-10 (keel-web 168 T006): a Nobody-else-only list is a statement, opened on its one answer
                if choose["picked_before"] or choose["test_before"]["belief"] != KEEL_TEST_PENDING:
                    mismatches.append({"dimension": key, "choose": "something was pre-picked", "seen": choose})
            if not j.strict:
                continue
            drawn = _drawn_list(key, check)
            want = _corpus_list(j.entry, key)
            if drawn != want:
                mismatches.append({"dimension": key, "screen": drawn, "corpus": want})
            # spec 113 FR-1: Relative advantage's recorded 152 words read through keel-cloud 173's one rule
            sentence = corpus_mod.engine_belief(j.entry, key)
            if key == "problem.importance":
                # spec 141 FR-8 (keel-cloud 223 FR-1): the belief names code's own row where the record names the corpus's
                sentence = importance_belief_on_code_own_row(j.entry, sentence)
            box = (choose or check).get("test_after") or (choose or check)["test"] \
                if (choose or key in KEEL_SET) else None
            if box is None or box["belief"] == sentence:
                continue
            if key == "commercial.buyer_payer_alignment" and _capital(box["belief"]) == sentence:
                lower_case.append({"dimension": key, "keel will test": box["belief"], "server": sentence})
                continue
            mismatches.append({"dimension": key, "keel will test": box["belief"], "corpus": sentence})
        h.record_assert([], mismatches)
        # spec 130 amendment (2026-11-02 22:50 ET): the sharing journeys S-018..S-020 walk S-016's study with
        # strict=False -- a belief the golden corpus words differently is a finding there, never a stop; S-016 itself
        # and the corpus scenarios stay strict
        if j.strict:
            assert not mismatches, json.dumps(mismatches, indent=2)
        elif mismatches:
            j.findings.append({"what": "the golden corpus words a belief differently (read as a note, strict=False)",
                               "mismatches": mismatches})
    if lower_case:
        # runs/DRIFT.md #79, closed by keel-web 066 (fillBelief capitalises): spec 041 held the preview equal but for
        # its first letter. Spec 042 fails the journey if the lower-case head is ever drawn again.
        with _step(j, f"{j.entry.id}: DRIFT #79 came back -- the Choose screen's Buyer-and-payer belief opens "
                      "lower-case (closed by keel-web 066)", party="founder") as h:
            h.record_assert({"server": [r["server"] for r in lower_case]},
                            {"screen": [r["keel will test"] for r in lower_case]})
            raise AssertionError(f"DRIFT #79 came back: {json.dumps(lower_case)}")

    with _step(j, f"{vector.lower()}: each Answer sends its one text (Current solution's two boxes joined, keel-web "
                  "150) and each Choose picks by label, the served pickedIndex on the wire (keel-web 149; spec 116)",
               party="founder") as h:
        faults = []
        for key in keys:
            if not vs.is_list(key) or answers[key].unsure:
                continue
            for screen in j.framing[key]:
                if screen["screen"] == "answer":
                    faults += [{"dimension": key, **f}
                               for f in answer_boxes_faults(screen, key, answers[key].text)]
                elif screen["screen"] == "choose":
                    faults += [{"dimension": key, **f}
                               for f in choose_faults(screen, key, row=screen.get("row"), b2b=vs.is_b2b(j.entry))]
                    line = screen.get("asked_line") or {}
                    if key in vs_screens.ASKED_LINE_KEYS and line.get("kind") is None and not line.get("wire") \
                            and hasattr(j, "findings"):
                        # spec 154 FR-0: no line and no question on the wire within the ceiling -- the Save's asked job
                        # had not started before the Choose (keel-cloud dfdad66a starts Adoption friction's at the
                        # Choose's Save; keel-web 186 FR-3 names the Check's); the faces are held on the stored list
                        j.findings.append({"what": f"{key}: Choose drew no asked line and the wire served no question "
                                                   f"within {vs_screens.CHOOSE_ASKED_CAP_S:.0f} s of the pick -- the asked job "
                                                   "starts at the Choose's Save on this build (keel-cloud 245 FR-2 / keel-web 186 FR-3)",
                                           "served": line})
                    if line.get("after_reload") and hasattr(j, "findings"):
                        # spec 154 FR-0: the page drew the line only after a reload -- the Save's asked job had landed
                        # before the page's first poll (the stub answers at once); the wire served it all along
                        j.findings.append({"what": f"{key}: Choose drew no asked line within {vs_screens.CHOOSE_ASKED_CAP_S:.0f} s; "
                                                   "the wire served the question and a reload drew it (keel-web 186 FR-3)",
                                           "served": screen.get("asked_line")})
                elif screen["screen"] == "check":
                    # spec 154 FR-0 (keel-web 186 FR-1): no row of the Check carries the reword line any more
                    faults += [{"dimension": key, "what": "a reword line on the Check (keel-web 186 FR-1)",
                                "drawn": r.get("warn"), "want": None}
                               for r in (screen.get("after") or screen).get("rows") or [] if r.get("reword")]
        h.record_assert([], faults)
        assert not faults, json.dumps(faults, indent=2)

    with _step(j, f"{vector.lower()}: each screen says what it tests -- the Answer hints, the Choose titles, Purchase "
                  "friction's intro and bar, Compatibility's kept line, Commitment's bar, Frequency's range hint "
                  "(keel-web 153, keel-cloud 179; spec 117)", party="founder") as h:
        faults = []
        for key in keys:
            if vs.is_list(key) and answers[key].unsure:
                continue
            for screen in j.framing.get(key) or []:
                faults += [{"dimension": key, **f} for f in said_faults(screen, key, b2b=j.entry.b2b())]
        h.record_assert([], faults)
        assert not faults, json.dumps(faults, indent=2)

    # spec 118 (keel-cloud 180 FR-9, keel-web 155 FR-8): the hourly rate is gone -- `CalibrationView.hourlyRate`, the PUT
    # body's `hourlyRate` (a rate alone is 422) and the cost step's rate box; hours stay hours, priced nowhere, so the
    # walk sets no rate (`_hourly_rate` is kept for a stack before 180, never called)
    # the 097 F9 probe writes the entry's own Importance labels over Keel's draft through the API; on the back-test
    # (spec 062, `Journey.backtest`) what Keel drafted is the finding, so the probe is skipped (062 follow-up,
    # 2026-10-22: the 08-fresco and 10-palus judges saw the founder approve one list and strangers served another).
    # Spec 146 FR-1: the skip is the back-test's own flag, never the retries left -- a back-test that spent its three
    # (cycle 17, 17-expanse PROBLEM) ran the probe and its wire saves held the lock page
    if vector == "PROBLEM" and not answers["problem.importance"].unsure and not getattr(j, "backtest", False):
        _importance_needs_three(j)
    _asked_log_note(j, vector)
    stored = _wait_asked_faces(j, vector, answers)
    with _step(j, f"{vector.lower()}: every list is stored as the founder saved it -- code's positional codes, "
                  "the stranger's faces, the picked index, the phrase", party="stack") as h:
        mismatches = []
        for q in stored.get("questions") or []:
            key = q.get("dimension")
            if not vs.is_list(key) or answers[key].unsure:
                continue
            got = (q.get("answer") or {}).get("list") or {}
            items = [{k: i.get(k) for k in ("code", "label", "asked") if i.get(k) is not None}
                     for i in got.get("items") or []]
            have = {"items": items, "pickedIndex": got.get("pickedIndex"), "phrase": got.get("phrase")}
            # spec 143 FR-2 (keel-cloud 232): a changed row over the walk's word cap is a keel-cloud defect, filed
            review_defects(j, key, got, vs_screens.served_word_cap(q))
            if j.strict:
                want = vs.saved_list(j.entry, key)
                if have != want and not reviewed_as_saved(want, got, (getattr(j, "review_picks", None) or {}).get(key)):
                    mismatches.append({"dimension": key, "wire": have, "corpus": want})
            else:
                codes = [i.get("code") for i in items]
                want_codes = [vs.wire_code(key, n) for n in range(len(items))]
                if key == "commercial.commitment" and len(codes) == 2 and codes[1] == "smaller_step":
                    # spec 064 FR-7a (keel-cloud 118 FR-1): the conditional yes is stored as the list's second item
                    want_codes = [want_codes[0], "smaller_step"]
                if codes != want_codes:
                    mismatches.append({"dimension": key, "wire": have, "want": "code's positional codes"})
        h.record_assert([], mismatches)
        assert not mismatches, json.dumps(mismatches, indent=2)

    review = j.get(j.project(f"/review/{vector}")) or {}
    with _step(j, f"{vector.lower()}: the review is complete and reads the entry's belief sentences, "
                  "LEFT_OUT where the founder was unsure", party="stack") as h:
        rows = {r.get("dimension"): r for r in review.get("rows") or []}
        mismatches = []
        for key in vs.founder_keys(j.entry, vector) + (
                ["commercial.ability_to_pay"] if vector == "COMMERCIAL" else []):
            founder = j.entry.founder_calibration.get(key) or {}
            row = rows.get(key) or {}
            if founder.get("unsure"):                    # spec 161: Frequency is always asked (no window to fit)
                if not (row.get("leftOut") or row.get("unsure")):
                    mismatches.append({"dimension": key, "want": "left out", "row": row})
                continue
            # spec 113 FR-1: the record read through keel-cloud 173's one rule (`spec173Reads`), never rewritten
            want = corpus_mod.engine_belief(j.entry, key)
            served = belief_after_the_hold(j, key)
            if served is not None:
                # spec 147 FR-2 (keel-cloud 237 FR-1 / FR-2, keel-web 181 FR-2): the review put benefits aside or wrote
                # the moment, so the belief is the one served after the hold (the box on the Check as the review left
                # it), never the corpus's; the corpus's words a finding beside it
                if row.get("belief") != want and hasattr(j, "findings"):
                    j.findings.append({"what": f"{key}: the belief after Keel's review differs from the corpus's "
                                               "(keel-cloud 237); held to the one served after the hold",
                                       "served": {"wire": row.get("belief"), "after the hold": served, "corpus": want}})
                want = served
            if j.strict and row.get("belief") != want:
                mismatches.append({"dimension": key, "wire": row.get("belief"), "corpus": want})
        h.record_assert({"complete": True, "mismatches": []},
                        {"complete": review.get("complete"), "mismatches": mismatches,
                         "rows": review.get("rows")})
        assert review.get("complete") is True, review
        assert not mismatches, json.dumps(mismatches, indent=2)


def served_question(j: Journey, vector: str, key: str, label: str | None) -> str | None:
    """Spec 154 FR-0: the stranger's question the wire serves for the row `label` of `key`'s saved list (keel-cloud 245
    FR-4, `SavedItemDto.question`) -- the walk's one GET past the Choose line's ceiling; None where none is served."""
    try:
        view = j.get(j.project(f"/calibration/{vector}")) or {}
    except Exception:  # noqa: BLE001 - the GET's failure is the page's reading to keep
        return None
    for q in view.get("questions") or []:
        if q.get("dimension") != key:
            continue
        for item in ((q.get("answer") or {}).get("list") or {}).get("items") or []:
            if label is None or " ".join(str(item.get("label") or "").split()) == " ".join(str(label).split()):
                return item.get("question") or None
    return None


def _asked_log_note(j: Journey, vector: str) -> None:
    """Spec 154 FR-0 (keel-cloud 245 FR-2): the new log line *asked after the read-back: project=… dimension=…
    read_back=… asked=… rows=…* (or *… not started reason=…*) is read where the walk reads logs -- the stack's
    `cloud.log` on the local profile (`stack/cloud_log.py`): one line per asked list of this project on the solution
    stage, its `rows` the whole list (the first Save hands every row). A note, never a stop; nothing on the remote
    profile (no log to read)."""
    if vector != "SOLUTION" or getattr(j, "stack", None) is None:
        return
    lines = cloud_log.lines(j.stack, "asked_after_read_back", project_id=j.project_id)
    if lines is None:
        return
    with _step(j, "spec 154 FR-0 (keel-cloud 245 FR-2): the *asked after the read-back* lines keel-cloud wrote for this "
                  "project's asked lists -- every row handed to the asked job on the first Save", party="stack",
               kind="note") as h:
        by_dimension = {}
        for line in lines:
            by_dimension.setdefault(line.get("dimension"), []).append(
                {k: line.get(k) for k in ("read_back", "asked", "rows", "reason") if line.get(k) is not None})
        h.record_wire({"project": j.project_id}, {"lines": by_dimension, "count": len(lines)})
        j.changed.setdefault("asked_after_read_back", by_dimension)


def belief_after_the_hold(j: Journey, key: str) -> str | None:
    """Spec 147 FR-2 (keel-cloud 237, keel-web 181 FR-2): the belief the *Keel will test* box drew on a Check that stayed
    with the review's band -- the served belief over the rows the review left (and the moment it may have rewritten),
    read after the hold (`reviewed.test.belief`); None where the Check did not stay or drew no box."""
    check = next((s for s in (getattr(j, "framing", None) or {}).get(key) or [] if s.get("screen") == "check"), None)
    belief = (((check or {}).get("reviewed") or {}).get("test") or {}).get("belief")
    return " ".join(str(belief).split()) or None if belief else None


def _after_the_review(j: Journey, vector: str, question: dict, check: dict) -> dict:
    """Spec 144 FR-1 / FR-2 (keel-cloud 233 FR-1, FR-2; keel-web 180): what a reviewed list's Check Save did --
    recorded by dimension (`review_holds`) -- and the question Choose is walked on. On Compatibility (the one reviewed
    list that picks) where the Save named a review or the Check stayed with the band, the calibration is read again and
    the saved list as the review left it (`answer.list`: `typed`, `why`, `putAside`, `changed`) stands in for the draft,
    so the pick is by label as served (`_choose_label`) and the strict checks count a changed or put-aside row present
    (`keel_left_out`, `keel_added`). A Compatibility Check Save that carried a `pickedIndex` (a keel-web before 180) is a
    finding, never a stop."""
    key = question.get("dimension")
    hold = check.get("review_hold") or {}
    if isinstance(getattr(j, "review_holds", None), dict):
        j.review_holds[key] = hold
    if key == COMPATIBILITY_KEY and hold.get("picked_sent") and hasattr(j, "findings"):
        j.findings.append({"what": f"{key}: the Check's Save sent a pickedIndex -- keel-cloud 233 FR-2 saves the list "
                                   "before the pick (a keel-web before 180)", "served": {"dimension": key, **hold}})
    if hold.get("continue_put") and hasattr(j, "findings"):
        j.findings.append({"what": f"{key}: Continue after the review sent a PUT -- keel-web 180 FR-2 moves on with no "
                                   "Save on an untouched Check", "served": {"dimension": key, **hold}})
    if not (hold.get("review") or hold.get("outcome") == "stayed"):
        return question
    # spec 149 FR-3 / FR-4 (keel-cloud 243, keel-web 184): a Check that stayed with the band is held to the list as
    # served -- the pattern as drawn (`check_pattern_faults`) and the pairs, the reasons and the band
    # (`vs.in_place_faults`); a picked list is read again for Choose as before
    if key not in vs.PICKED and (hold.get("outcome") != "stayed" or not callable(getattr(j, "get", None))):
        return question
    view = _wait_calibration(j, vector)
    served = next((q for q in view.get("questions") or [] if q.get("dimension") == key), None) or {}
    saved = (served.get("answer") or {}).get("list")
    if hold.get("outcome") == "stayed" and isinstance(saved, dict):
        _hold_in_place(j, key, check, saved)
    if key not in vs.PICKED:
        return question
    # spec 147 FR-3 (keel-cloud 236 FR-2): a suggestion the review added at the Check (absent from the Answer's draft)
    # moves Choose onto the saved list too, even where nothing else changed (236 serves no band for it)
    suggested = vs.review_suggested(saved, question.get("draft"))
    if not isinstance(saved, dict) or not (vs.review_changed(saved) or vs.review_band(saved) or suggested):
        return question
    return {**question, "draft": saved, "answer_draft": question.get("draft"),
            "review_suggested": [row["label"] for row in suggested]}


#: Spec 149 FR-4: the lists whose first row is never put aside (Importance's own row, Relative advantage's lead benefit);
#: Compatibility's and Current solution's are read whole.
FIRST_FIXED = (IMPORTANCE_KEY, "solution.relative_advantage")


def handed_rows(check: dict) -> list[str]:
    """Spec 149 FR-4: the rows the founder saved on a Check, in order -- as the walk left them before the Save (the list
    read again after any rows it typed, `after`), with any row it cut to fit (`rows_cut_to_fit`) as cut."""
    rows = [r.get("text") for r in ((check or {}).get("after") or check or {}).get("rows") or [] if r.get("text")]
    for cut in (check or {}).get("rows_cut_to_fit") or []:
        if isinstance(cut, dict) and isinstance(cut.get("row"), int) and 0 <= cut["row"] < len(rows):
            rows[cut["row"]] = cut.get("now") or rows[cut["row"]]
    return [" ".join(str(r).split()) for r in rows]


def check_pattern_faults(reviewed: dict | None, saved: dict | None) -> list[dict]:
    """Spec 149 FR-3 (keel-web 184 FR-1 to FR-3, keel-cloud 243): the Check the review left, as drawn, against the list
    as served -- Keel's row in place of each put aside drawn *In place of "{its words}"* with Put back, a reworded row
    *Reworded from "{typed}"* with Put back, a suggestion with none, no row drawn with *Was* (179's), each numbered row's
    number shared with its record entry, and every row put aside in the record (*Replaced by* its Keel row, else its own
    Put back; *Keel's draft* where its words were Keel's). `[]` where it holds -- or where the page draws neither Keel's
    rows nor the record (a web before 184, read as 179 drew it). Each fault `{what, ...}`."""
    reviewed, saved = reviewed or {}, saved or {}
    rows = reviewed.get("rows") or []
    record = reviewed.get("keel_changed") or []
    if not record and not any(r.get("keel") for r in rows):
        return []
    faults: list[dict] = []
    drawn = {" ".join(str(r.get("text") or "").split()): r for r in rows}
    for item in vs.served_items(saved):
        row = drawn.get(" ".join(str(item.get("label") or "").split()))
        if vs.in_place_of(item):
            if row is None or row.get("keel") != "in-place" \
                    or not vs._same_words(row.get("in_place_of"), vs.in_place_of(item)) or not row.get("put_back"):
                faults.append({"what": "Keel's row in place is not drawn *In place of* its row with Put back",
                               "label": item.get("label"), "inPlaceOf": vs.in_place_of(item), "drawn": row})
        elif item.get("typed"):
            if row is None or row.get("keel") != "reworded" or not vs._same_words(row.get("was"), item.get("typed")) \
                    or not row.get("put_back"):
                faults.append({"what": "a reworded row is not drawn *Reworded from* its words with Put back",
                               "label": item.get("label"), "typed": item.get("typed"), "drawn": row})
    for row in rows:
        if row.get("keel") == "suggestion" and row.get("put_back"):
            faults.append({"what": "Keel's suggestion drawn with Put back", "row": row.get("text")})
        if row.get("changed") and not row.get("keel"):
            faults.append({"what": "a changed row drawn with *Was* (keel-web 179), not Keel's line", "row": row.get("text")})
        if row.get("n") is not None:
            entry = next((e for e in record if e.get("n") == row["n"]), None)
            if entry is None:
                faults.append({"what": "a numbered row with no record entry of its number", "row": row.get("text"),
                               "n": row["n"]})
            elif row.get("keel") == "in-place" and not (entry.get("kind") == "replaced"
                                                         and vs._same_words(entry.get("now"), row.get("text"))):
                faults.append({"what": "a row in place and its record entry are not one pair", "row": row.get("text"),
                               "entry": entry})
    for aside in vs.put_aside_of(saved):
        entry = next((e for e in record if any(vs._same_words(t, aside.get("typed")) for t in e.get("struck") or [])),
                     None)
        by = vs.replaced_by(aside, saved)
        if entry is None:
            faults.append({"what": "a row put aside is not in the record", "typed": aside.get("typed")})
            continue
        if by and (entry.get("kind") != "replaced" or not vs._same_words(entry.get("now"), by) or entry.get("put_back")):
            faults.append({"what": "a row put aside with Keel's row in its place is not recorded *Replaced by* it",
                           "typed": aside.get("typed"), "replacedBy": by, "entry": entry})
        if not by and (entry.get("kind") != "aside" or not entry.get("put_back")):
            faults.append({"what": "a row put aside with nothing in its place has no Put back of its own",
                           "typed": aside.get("typed"), "entry": entry})
        if bool(aside.get("keels")) != (entry.get("whose") == "keels"):
            faults.append({"what": "the record says the wrong owner of a row put aside", "typed": aside.get("typed"),
                           "keels": bool(aside.get("keels")), "entry": entry})
    return faults


def _hold_in_place(j: Journey, key: str, check: dict, saved: dict) -> None:
    """Spec 149 FR-3 / FR-4 (keel-cloud 243, keel-web 184; the staging shape of 2026-11-09): on a Check that stayed with
    the band, the list as served is held to the rows the founder saved (`vs.in_place_faults`: the right rows struck,
    each reason on its own row, a Keel row in each place, nothing lost, the band counting both) and the Check as drawn
    to it (`check_pattern_faults`). The strict walk (S-005's Importance Check, S-015's) asserts both in a named step; the
    back-test files each as a finding, never a stop. Never Put back."""
    reviewed = (check or {}).get("reviewed") or {}
    notes = [(r.get("text"), r.get("note")) for r in reviewed.get("rows") or [] if r.get("note")]
    handed = handed_rows(check)
    # no rows read before the Save (a Check the walk did not draw): nothing to hold the list against
    faults = [{"layer": "keel-cloud 243", **f} for f in vs.in_place_faults(handed, saved, first_fixed=key in FIRST_FIXED,
                                                                            notes=notes)] if handed else []
    faults += [{"layer": "keel-web 184", **f} for f in check_pattern_faults(reviewed, saved)]
    if getattr(j, "strict", False) and getattr(j, "recorder", None) is not None:
        with _step(j, f"{key}: the review's list holds -- the right rows struck, each reason on its own row, a Keel row "
                      "in each place, the band counting both, the Check drawn as 184 draws it (keel-cloud 243, "
                      "keel-web 184)") as h:
            h.record_assert([], faults)
            assert not faults, json.dumps(faults, indent=2)
        return
    for fault in faults:
        if hasattr(j, "findings"):
            j.findings.append({"what": f"{vs.NAMES.get(key, key)}: {fault['what']} ({fault['layer']})",
                               "served": {"dimension": key, **fault}})


def choose_after_review_faults(question: dict, choose: dict) -> list[dict]:
    """Spec 144 FR-2 (keel-web 180 FR-3, keel-cloud 233 FR-2): Compatibility's Choose on a list the review changed -- the
    options are the rows as served, no put-aside row among them, and the Save posts the rows as served (their labels) with
    the pick. `[]` on a list the review left alone; each miss `{what, drawn, want}`."""
    draft = question.get("draft") or {}
    if not vs.review_changed(draft):
        return []
    served = [i.get("label") for i in vs.served_items(draft)]
    aside = [r.get("typed") for r in vs.put_aside_of(draft)]
    faults = []
    options = [" ".join(str(o).split()) for o in choose.get("options") or []]
    drawn_aside = [o for o in options if any(vs._same_words(o, a) for a in aside)]
    if drawn_aside:
        faults.append({"what": "a put-aside row offered on Choose", "drawn": drawn_aside, "want": []})
    key = question.get("dimension")
    for write in choose.get("writes") or []:
        body = write.get("body") if isinstance(write.get("body"), dict) else {}
        for answer in body.get("answers") or []:
            if isinstance(answer, dict) and answer.get("dimension") == key:
                sent = [i.get("label") for i in (answer.get("list") or {}).get("items") or []]
                if sent != served:
                    faults.append({"what": "the Choose Save's rows are not the rows as served", "drawn": sent,
                                   "want": served})
    return faults


def _choose_after_the_review(j: Journey, question: dict, choose: dict) -> None:
    """Spec 144 FR-2: `choose_after_review_faults` filed as findings (never a stop: the pick and its index are held by
    `choose_faults` as before)."""
    for fault in choose_after_review_faults(question, choose):
        if hasattr(j, "findings"):
            j.findings.append({"what": f"{question.get('dimension')}: {fault['what']} (keel-web 180 FR-3, keel-cloud 233 "
                                       "FR-2)", "served": fault})


def reviewed_as_saved(want: dict, got: dict, fell: dict | None = None) -> bool:
    """Spec 143 FR-2 (keel-cloud 232 FR-3): a stored list the review changed is the founder's as saved where, read back to
    their words (`vs.founder_words`: a changed row's `typed`, a put-aside row's), it holds every row they saved, and
    the pick and the phrase stand. False on a list the review left alone (the strict comparison stands as it was).

    Spec 144 FR-2 (keel-cloud 233 FR-2): Compatibility's pick lands on the list as reviewed, so the pick stands by its
    words, not its index -- the picked row's `typed` (or its label, untouched) is the founder's picked label; where the
    review put the planned pick aside (`fell`, `Journey.review_picks`) the picked row is the one it fell to."""
    if not (vs.review_changed(got)):
        return False
    if fell:
        pick = _picked_row(got).get("label") == fell.get("picked")
    else:
        pick = _picked_words(got) == _picked_words(want)
    return sorted(vs.founder_words(got)) == sorted(i.get("label") for i in want.get("items") or []) \
        and pick and got.get("phrase") == want.get("phrase")


def _picked_row(listed: dict) -> dict:
    items, at = (listed or {}).get("items") or [], (listed or {}).get("pickedIndex")
    return items[at] if isinstance(at, int) and 0 <= at < len(items) and isinstance(items[at], dict) else {}


def _picked_words(listed: dict) -> str | None:
    """Spec 144 FR-2: the founder's words of a list's picked row -- its `typed` where the review changed it, else its
    label; None where nothing is picked."""
    row = _picked_row(listed)
    return row.get("typed") or row.get("label") if row else None


def review_defects(j: Journey, key: str, saved: dict, cap: int) -> list[dict]:
    """Spec 143 FR-2: each changed row over the walk's own word cap (`vs.changed_over_cap`) filed as a keel-cloud defect
    finding -- never a retype, never a stop."""
    over = vs.changed_over_cap(saved, cap)
    # spec 144 FR-2: Compatibility's rows are changed by keel-cloud 233, Importance's and Current solution's by 232;
    # spec 147: Relative advantage's by 237 (which never rewords a benefit: none is ever over the cap)
    spec = "233" if key == COMPATIBILITY_KEY else "237" if key == RA_KEY else "232"
    for row in over:
        if hasattr(j, "findings"):
            j.findings.append({"what": f"DEFECT (keel-cloud {spec}): the review changed the founder's row '{row['typed']}' "
                                       f"to '{row['label']}', {row['words']} words, over the {row['cap']}-word cap; "
                                       "left as served", "served": {"dimension": key, **row}})
    return over


def _hold_check_intro(j: Journey, question: dict, seen: dict) -> None:
    """Spec 119 (keel-web 158 T006, keel-cloud 187 FR-1): the Check intro's *under {n} words each* is the served cap
    (`saves.maxWords`: Compatibility's 16, every other list's 9). A page that says another number is a finding (a
    keel-web before 158 says 9 on Compatibility), never a stop: the counter and Save read the served cap either way."""
    said = vs_screens.check_intro_cap((seen or {}).get("intro"))
    cap = vs_screens.served_word_cap(question)
    if said is not None and said != cap and hasattr(j, "findings"):
        j.findings.append({"what": f"{question.get('dimension')}: the Check intro says under {said} words each; the "
                                   f"served cap is {cap} (keel-web 158 T006)", "intro": seen.get("intro")})


def _check_screen(j: Journey, question: dict, key: str) -> dict:
    """A list's Check screen, as the founder leaves it. Spec 135 (the coordinator's decision, 2026-11-04): on every walk
    -- the golden one and a back-test's -- the founder types there the other Importance difficulties the Answer's 25
    words could not name (`vs.importance_typed`; on a back-test each a finding, never a stop); on a back-test, Current
    solution's rungs the second box could not hold (spec 067 FR-2); else the list is saved as drawn."""
    try:
        return _check_screen_saved(j, question, key)
    except vs_screens.ReviewHoldStop as stop:
        # spec 144 FR-1: the hold past its cap is a keel-cloud defect to file; the walk stops here, by name
        if hasattr(j, "findings"):
            j.findings.append({"what": str(stop), "served": stop.hold})
        if isinstance(getattr(j, "review_holds", None), dict):
            j.review_holds[key] = stop.hold
        raise


def _check_screen_saved(j: Journey, question: dict, key: str) -> dict:
    typed = vs.importance_typed(j.entry) if key == "problem.importance" else []
    typed = _not_held_by_review(j, question, key, typed)
    if typed:
        seen = j.corridor.list_check(question, add=typed, one_more=len(vs.importance_named(j.entry)) == 1)
        if j.strict:
            _hold_importance_check(j, seen, typed)
        else:
            _importance_typed_finding(j, typed)
        return seen
    if key == "problem.current_solution_satisfaction" and not j.strict:
        return j.corridor.list_check(question, add_rungs=lambda drawn: _rungs_to_type(j, question, drawn))
    return j.corridor.list_check(question)


def served_lists(question: dict) -> list[dict | None]:
    """Spec 143 FR-2: the lists a Check may draw for a question -- the drafted list and the saved answer's (where the
    review changed rows, contract 62)."""
    return [question.get("draft"), (question.get("answer") or {}).get("list")]


def held_rows(question: dict, wants: list[str]) -> list[str]:
    """Spec 143 FR-2 (keel-cloud 232 FR-3): the founder's rows (`wants`) the review holds on a served list -- changed
    (a row's `typed`) or put aside -- in the founder's order."""
    held = {w for saved in served_lists(question) for w in vs.held_by_review(wants, saved)}
    return [w for w in wants if w in held]


def _not_held_by_review(j: Journey, question: dict, key: str, wants: list[str]) -> list[str]:
    """Spec 143 FR-2: the founder's rows still to type -- a row the review changed or put aside is present, so the walk
    never retypes it (and never presses Put back); each such row a finding naming what the review did."""
    held = held_rows(question, wants)
    if held and hasattr(j, "findings"):
        j.findings.append({"what": f"{vs.NAMES.get(key, key)}: the review holds {len(held)} of the founder's rows "
                                   "(changed or put aside, keel-cloud 232); left as served, never retyped",
                           "served": {"dimension": key, "held": held}})
    return [w for w in wants if w not in held]


def _importance_typed_finding(j: Journey, typed: list[str]) -> None:
    """Spec 135: on a back-test the Importance Answer names the others that fit its 25 words and the founder types the
    rest on the Check screen (*Reword, remove or add*), as Current solution's rungs (spec 067 FR-2) -- each typed row a
    finding (the founder's own words, typed late), never a stop."""
    named = list(vs.importance_named(j.entry))
    for label in typed:
        j.findings.append({"what": f"Importance: '{label}' typed on the Check screen (the Answer's "
                                   f"{vs.ANSWER_MAX_WORDS} words named {len(named)} of the founder's other difficulties)",
                           "served": {"named": named, "typed": label}})


def _rungs_to_type(j: Journey, question: dict, drawn: dict) -> dict:
    """Spec 067 FR-2 (keel-cloud 128 FR-16): on a back-test the founder's Answer types the rungs that fit its 25 words
    and Keel drafts the list from it, so on the Check screen the founder puts every one of the entry's rungs back, in
    the entry's order -- typed over a redrafted row (the rows are positional; Karsa 2026-10-23: three of five redrafted)
    or into a new row past the drawn ones (Pairio typed two of five and lost *Waited for the one person who knew*).
    Rungs past the screen's `saves.maxItems` stop the walk here, by name; every edit and every added rung is a finding
    (the founder's own words, typed late)."""
    rows = [r.get("text") for r in drawn.get("rows") or [] if not r.get("locked")]
    most = int(((question.get("saves") or {}).get("maxItems")) or 5)
    # spec 143 FR-2 (keel-cloud 232 FR-1): a rung the review changed is the founder's (its `typed`, on the wire or the
    # Check's *Was:* line) -- present, never typed over
    typed = {**{r.get("text"): r.get("was") for r in drawn.get("rows") or [] if r.get("was")},
             **vs.typed_by_label(*served_lists(question))}
    plan = vs.rungs_plan(j.entry, rows, most, typed)
    with _step(j, "Current solution's Check screen carries every one of the founder's rungs (spec 067 FR-2)",
               party="founder", kind="note") as h:
        h.record_assert({"drawn": rows, "edit": plan["edit"], "add": plan["add"], "cannot hold": []},
                        {"drawn": rows, "edit": plan["edit"], "add": plan["add"], "cannot hold": plan["cannot"],
                         "max_items": most})
        assert not plan["cannot"], (f"the Check screen holds {most} rows and the founder's rungs "
                                    f"{', '.join(repr(c) for c in plan['cannot'])} have no room (spec 067 FR-2)")
    if plan["edit"]:
        j.findings.append({"what": f"Current solution: Keel's draft reworded {len(plan['edit'])} of the founder's rungs; "
                                   "typed back over on the Check screen",
                           "served": {"drawn": rows, "edited": [{"row": i, "was": rows[i], "now": l}
                                                                for i, l in plan["edit"]]}})
    if plan["add"]:
        j.findings.append({"what": f"Current solution: Keel's draft left out {len(plan['add'])} of the founder's rungs; "
                                   "typed on the Check screen", "served": {"drawn": rows, "typed": plan["add"]}})
    return plan


def _capital(text: str) -> str:
    return text[:1].upper() + text[1:]


def _hold_importance_check(j: Journey, seen: dict, typed: list[str]) -> None:
    """keel-web 070 F9 / 071 on Importance's Check screen: the counter reads *yours + n* for what the Answer named; with
    one named the screen asks for one more in the founder's words and Save is disabled (071: the screen asks before
    the server's ONE_MORE_NEEDED); with two the ask is absent and Save on. The founder types the rest of their own
    list, the counter reads *yours + 4*, the ask is gone and Save is on. The *Keel will test* box's sentence counts the
    list as it stands: *... have two* / *three*, then *five things that are hard ...* (keel-web 070 fills `{list_size}`;
    keel-cloud 174's two sentences, spec 115 FR-1 -- *Of these two, ...* from keel-cloud 152, spec 086, and *out of N.*
    before; `importance_count`)."""
    named = len(vs.importance_named(j.entry))
    x = seen["importance"]
    one = named == 1
    with _step(j, f"Importance's Check screen with {named} other{'s' if named != 1 else ''} (keel-web 070 F9): "
                  f"*yours + {named}*" + (", the ask for one more, Save off until three (keel-web 071)"
                                          if one else ", no ask, Save on") +
               f"; the founder types {len(typed)} more and it reads *yours + {named + len(typed)}*",
               party="founder") as h:
        size = ["zero", "one", "two", "three", "four", "five"]
        want = {"counter": f"yours + {named}", "ask": ONE_MORE_ASK if one else "",
                "save_enabled": not one, "added": typed, "counter_after": f"yours + {named + len(typed)}",
                "ask_after": "", "save_enabled_after": True, "test": importance_count_words(size[1 + named]),
                "test_after": importance_count_words(size[1 + named + len(typed)])}
        if one:
            want["save_disabled_below_three"] = True
        have = {k: x.get(k) for k in want if k not in ("test", "test_after")}
        have["test"] = importance_count(seen["test"]["belief"])
        have["test_after"] = importance_count((seen.get("test_after") or {}).get("belief"))
        h.record_assert(want, have)
        assert have == want, json.dumps({"screen": have, "want": want}, indent=2)
        j.feedback["importance_typed"] = list(typed)


#: keel-cloud 174 FR-4 (spec 115 FR-1): Importance's belief counts the list in its first sentence -- *{People} have
#: {list_size} things that are hard {stretch}.* -- where 152's opened *Of these {list_size},*.
IMPORTANCE_COUNT = re.compile(r"\bhave (\w+) things that are hard\b")


def importance_count_words(size: str) -> str:
    """The words the Importance belief counts its list with since keel-cloud 174: *have {size} things that are hard*."""
    return f"have {size} things that are hard"


def importance_count(belief: str | None) -> str | None:
    """The count words of an Importance belief in 174's two sentences (`importance_count_words`), else the belief as it
    reads (152's *Of these three, ...* on a build before 174, so the hold names what it saw)."""
    m = IMPORTANCE_COUNT.search(belief or "")
    return importance_count_words(m.group(1)) if m else belief


#: keel-web 070 `listOneMore(1)`: the Check screen's ask below three in all.
ONE_MORE_ASK = "Name one more difficulty, in your own words. People pick two of these, so the list needs three."


def _keep_draft(j: Journey, question: dict, draft: str, answer: str | None) -> None:
    """Spec 046 (FM1, FM2): a list Keel drafted, as the wire served it on `GET calibration/{vector}` -- the slice's
    first draft, or the redraft from the founder's Answer -- with the Answer it was drafted from."""
    listed = question.get("draft") or {}
    key = question.get("dimension")
    fixed = vs.NOBODY_ELSE[0] if key == "commercial.buyer_payer_alignment" else None
    items = [{"label": i.get("label"), "asked": i.get("asked"), **({"fixed": True} if fixed and i.get("code") == fixed
                                                                    else {})}
             for i in listed.get("items") or []]
    j.feedback.setdefault("lists", []).append({"dimension": key, "draft": draft, "items": items,
                                               "phrase": listed.get("phrase"), "answer": answer})
    _replaced_rows(j, key, listed)


def _replaced_rows(j: Journey, key: str | None, listed: dict) -> list[dict]:
    """Spec 069 FR-2 (contract 37, keel-cloud 130 FR-1 / L21): a drafted item's optional `replaces` -- the founder's own
    words (a Compatibility condition their Answer typed) Keel's draft took the place of, a draft's only -- read off the
    Check screen's draft as `GET calibration/{vector}` served it and recorded (`j.changed["replaced"]`); a back-test
    names each as a finding. Never asserted, and never looked for on Save (the cloud drops it there)."""
    rows = [{"dimension": key, "label": i.get("label"), "replaces": i.get("replaces")}
            for i in (listed or {}).get("items") or [] if isinstance(i, dict) and i.get("replaces")]
    known = j.changed.setdefault("replaced", [])
    for row in rows:
        if row in known:
            continue
        known.append(row)
        if not j.strict:
            _found(j, f"{key}: Keel's draft puts {row['label']!r} in place of the founder's own {row['replaces']!r} "
                      "(keel-cloud 130 L21, contract 37 `replaces`)", row)
    return rows


def _importance_needs_three(j: Journey) -> None:
    """keel-cloud 097 F9 on the wire (spec 046 FR-003): strangers pick two, so Importance is saved with the own item
    and at least two others. The founder's saved list cut to the own item and one other is refused **422
    ONE_MORE_NEEDED** ("name one more difficulty") and writes nothing; cut to the own item and two it is saved (200)
    and its belief reads "... have three things that are hard ..." (keel-cloud 174's two sentences, spec 115 FR-1; "Of
    these three" from 152, spec 086, "out of three" before); the founder's own list is then saved again and reads as
    the corpus records it, read through 174's rule (`corpus.engine_belief`). The page
    is reloaded after, as `_hourly_rate` does, so its next write is at the new revision."""
    key = "problem.importance"
    saved = vs.saved_list(j.entry, key)
    labels = [{"label": i["label"]} for i in saved["items"]]

    def put(items: list[dict], ok: tuple) -> tuple[int, Any]:
        # spec 154 FR-0 (keel-cloud 200 / 245): each wire save starts an ASKED job for the rows owed a short name, applied
        # behind the Save -- so the next PUT waits for the open steps to land and reads the revision after, and a 409
        # concurrency that still slips in is read again once (keel-web's own one silent retry, DRIFT #88)
        _wait_steps_landed(j, "the Importance probe's previous wire save", timeout_s=60)
        for attempt in (1, 2):
            body = {"expectedRevision": j.revision(),
                    "answers": [{"dimension": key, "list": {"items": items, "pickedIndex": None}}]}
            status, answer = j.call("PUT", j.project("/calibration/PROBLEM"), body, ok=(*ok, 409))
            if status == 409 and attempt == 1 and isinstance(answer, dict) and answer.get("code") == "CONCURRENCY":
                _wait_steps_landed(j, "the Importance probe's wire save after a 409", timeout_s=60)
                continue
            assert status in ok, f"PUT calibration/PROBLEM answered {status}: {answer}"
            return status, answer
        raise AssertionError("unreachable")

    def belief(rows: Any) -> str:
        return next((r.get("belief") or "" for r in (rows or {}).get("rows") or [] if r.get("dimension") == key), "")

    with _step(j, "Importance needs three on the wire (keel-cloud 097 F9): the own item and one other is refused 422 "
                  "ONE_MORE_NEEDED and writes nothing; the own item and two others saves (200, \"... have three "
                  "things that are hard ...\"); the founder's own list saves again (\"... have five ...\")",
                  party="founder", kind="protocol") as h:
        before = j.revision()
        one, one_body = put(labels[:2], (422,))
        after_one = j.revision()
        two, two_body = put(labels[:3], (200,))
        back, back_body = put(labels, (200,))
        # spec 146 FR-2: each wire save queues a row read-back review (keel-cloud 232/235) and an ASKED job; the page's
        # own Save would hold for them (keel-web 180), the wire does not -- so the probe waits for the steps it opened
        # before the walk goes on to a lock page that gates on `Overview.openSteps`
        _wait_steps_landed(j, "the Importance probe's wire saves")
        j.page.reload(wait_until="load")
        probe = {"own+1": {"status": one, "code": _refusal(one_body),
                           "remedy": (one_body or {}).get("remedy") if isinstance(one_body, dict) else None,
                           "revision moved": after_one != before},
                 "own+2": {"status": two, "belief": belief(two_body)},
                 "own+4": {"status": back, "belief": belief(back_body)}}
        j.feedback.setdefault("importance_probe", probe)
        h.record_wire({"own+1": labels[:2], "own+2": labels[:3], "own+4": labels}, probe)
        assert (one, _refusal(one_body)) == (422, feedback_marks.ONE_MORE_NEEDED), one_body
        assert probe["own+1"]["remedy"] == "name one more difficulty", one_body
        assert not probe["own+1"]["revision moved"], probe
        assert importance_count(probe["own+2"]["belief"]) == importance_count_words("three"), probe
        want = corpus_mod.engine_belief(j.entry, key)
        assert not j.strict or probe["own+4"]["belief"] == want, (probe, want)


def _wait_asked_faces(j: Journey, vector: str, answers: dict, *, timeout_s: float = 90) -> dict:
    """Spec 154 FR-0 (keel-cloud 245 FR-2, at keel-cloud-docs `dfdad66a`): the calibration read once the asked jobs the
    stage's Saves started have landed. Adoption friction's starts at the Choose's Save (its Check's Save starts none), so
    the stage's last screen leaves it open behind the next address: the walk waits for no open step (`_wait_steps_landed`)
    and then for every asked list's rows to carry their faces, 90 s times the patience. Past that the calibration as last
    read is compared, and a face still missing is the stored-list fault, named by its dimension."""
    if vector == "SOLUTION":
        _wait_steps_landed(j, f"{vector.lower()}: the asked jobs the stage's Saves started", timeout_s=timeout_s)
    deadline = time.monotonic() + timeout_s * j.patience
    while True:
        stored = _wait_calibration(j, vector)
        owed = [q for q in stored.get("questions") or [] if q.get("dimension") in vs.ASKED_FACES
                and q["dimension"] in answers and not answers[q["dimension"]].unsure]
        bare = [q.get("dimension") for q in owed
                if any(not i.get("asked") for i in ((q.get("answer") or {}).get("list") or {}).get("items") or [])]
        if not bare or time.monotonic() >= deadline:
            return stored
        time.sleep(1.0)


def _wait_steps_landed(j: Journey, what: str, *, timeout_s: float = 90) -> dict:
    """Spec 146 FR-2: wait until the overview reads no open step (`Overview.openSteps`, contract 21 -- every job started
    on the project and not yet landed or failed, the reviews included), the way keel-web's corridor gates its primary
    button (keel-web 083). For a write made on the wire, past the page's own hold. 90 s times the journey's patience,
    then the overview as last read is the failure."""
    deadline = time.monotonic() + timeout_s * j.patience
    overview: dict = {}
    while time.monotonic() < deadline:
        overview = j.get(j.project("/overview")) or {}
        if int(overview.get("openSteps") or 0) == 0:
            return overview
        time.sleep(0.5)
    raise AssertionError(f"{what}: a step is still open after {timeout_s:.0f} s (Overview.openSteps): {overview}")


def _drawn_list(key: str, check: dict) -> dict:
    """What a Check screen drew, in the corpus's shape: the editable labels in order, Importance's locked
    own item first, Current solution's phrase, Commitment's step."""
    rows = check["rows"]
    labels = [r["text"] for r in rows if not r["locked"]]
    if key == "problem.importance":
        own = [r["text"] for r in rows if r["locked"] and r["tag"] == "yours"]
        labels = own + labels
    if key == "commercial.commitment":
        labels = [check["field"]] if check["field"] is not None else labels
    out = {"items": labels}
    if key == "problem.current_solution_satisfaction":
        out["phrase"] = check["field"]
    return out


def importance_belief_on_code_own_row(entry, sentence: str | None) -> str | None:
    """Spec 141 FR-8 (keel-cloud 223 FR-1; its owed list: *any pin quoting the registry's own row on the Check, the
    belief ... moves*): Importance's recorded belief read with code's own row (`vs.code_own_row`) in the corpus's own
    row's place, as it opens the sentence (*{Item} is one of the two ...*) or stands inside it; the sentence as it is
    where code writes no row or the record names another item."""
    own = vs.code_own_row(entry)
    if not sentence or not own:
        return sentence
    corpus = vs.founder_list(entry, "problem.importance")["items"][0]["label"].strip().rstrip(".")
    if corpus in sentence:
        return sentence.replace(corpus, own)
    lowered = corpus[:1].lower() + corpus[1:]
    return sentence.replace(lowered, own[:1].lower() + own[1:]) if lowered in sentence else sentence


def _corpus_list(entry, key: str) -> dict:
    """The entry's own list as a Check screen draws it: Buyer and payer's "Nobody else" is code's and
    drawn nowhere on Check (it is Choose's first radio); Importance is drawn as Keel redrafted it, the own item and what
    the Answer named (the founder types the rest there, keel-web 070 F9)."""
    saved = vs.founder_list(entry, key)
    labels = [i["label"] for i in saved["items"] if i.get("code") != vs.NOBODY_ELSE[0]]
    if key == "problem.importance":
        labels = labels[:1 + len(vs.importance_named(entry))]
        # spec 141 FR-8 (keel-cloud 223 FR-1): the own row the Check draws is code's, from the study's clause
        own = vs.code_own_row(entry)
        if own and labels:
            labels = [own, *labels[1:]]
    out = {"items": labels}
    if key == "problem.current_solution_satisfaction":
        # spec 093 FR-1 (keel-cloud 161): Keel drafts the act bare, so the Check screen draws the phrase bare
        out["phrase"] = vs.bare_phrase(saved.get("phrase"))
    return out


def _old_cost_on_the_wire(j: Journey, question: dict, answer) -> None:
    """Spec 064 FR-2 (judgement call): keel-web 094 draws the commercial chain's cost step on a fresh project, where a
    cost needs a unit and a way that are the chain's -- so a corpus cost stated before the chain (AMOUNT or HOURS, no
    unit: every golden entry's, read as revision 12) cannot be typed there. It is written on the wire as the entry
    states it (`PUT calibration/COMMERCIAL`), and the page reloaded: keel-web then draws spec 074's controls for it
    (094 judgement call 1), which the founder answers exactly as before -- and keel-cloud keeps spec 077's cost total
    and spec 073's ladder for the strangers. A chain answer is typed on the chain's screens instead (no write here)."""
    body = answer.as_wire()
    if chain_mod.cost_in_chain(body.get("cost")) or not j.corridor.chain_screen("cost_estimate"):
        return
    with _step(j, "the corpus's cost is r12's (no unit): keel-web 094 draws the chain's step on a fresh project, so the "
                  "cost is written on the wire as the entry states it and the page reloaded onto spec 074's controls",
               party="founder", kind="protocol") as h:
        view = j.get(j.project("/calibration/COMMERCIAL")) or {}
        put = {"expectedRevision": view.get("revision"), "answers": [body]}
        status, saved = j.call("PUT", j.project("/calibration/COMMERCIAL"), put)
        j.page.reload(wait_until="load")
        drawn = j.corridor.chain_screen("cost_estimate")
        h.record_wire(put, {"status": status, "saved": saved, "chain screen after": drawn})
        assert not drawn, "keel-web still draws the chain's cost step over a stored cost from before the chain"


def _hold_the_chain_screen(j: Journey, key: str, seen: dict, *, drawn_rate: dict | None = None) -> None:
    """Spec 064 FR-2 (keel-web 094): the chain's cost step reads its equation back -- the founder's unit and period
    after the boxes (*· per site · a month*) -- and the price step its locked words, held to the cost's unit and
    period (never typed, never sent). `drawn_rate` (spec 096 FR-2): the view's `hourlyRate` before the screen's own
    save, which the rate box was drawn from."""
    cost = j.entry.cost() or {}
    price = vs.founder_price(j.entry) or {}
    with _step(j, f"{key}: the chain's screen reads back the founder's unit and period (keel-web 094), one measure on "
                  "the line and no unit where the user pays (keel-web 173)", party="founder") as h:
        drawn = seen.get("per") if key == "commercial.existing_sacrifice" else seen.get("locked")
        want, banned = chain_words_owed(key, cost, price, vs.is_b2b(j.entry), vs.occasion(j.entry))
        h.record_assert({"drawn has": want, "drawn never has": banned}, seen)
        missing = [w for w in want if w and w not in (drawn or "")]
        said = [w for w in banned if w and w in (drawn or "")]
        assert not missing and not said, {"drawn": drawn, "missing": missing, "never": said}
    if key == "commercial.existing_sacrifice" and seen.get("filled") is not None:
        _hold_the_cost_fill(j, cost, seen["filled"], drawn_rate)
    if key == "commercial.existing_sacrifice" and seen.get("order") == "mode-first":
        _hold_the_mode_first(j, seen)


def chain_words_owed(key: str, cost: dict, price: dict | None, b2b: bool, occasion: str | None = None) \
        -> tuple[list[str], list[str]]:
    """Spec 064 FR-2 (keel-web 094) as spec 137 FR-3 moves it (keel-web 173 FR-2c / FR-3, keel-cloud 213 FR-1b /
    FR-2b): what the chain screen's words after the boxes must say, and must never -- the cost's equation (`chain-per`)
    *per {unit}* and the period, but on a rate said as a percent of a named base the period alone (*per {unit}* banned
    there no more since spec 141 FR-7, keel-cloud 227);
    the price's locked words (`chain-locked`) the unit and the period, but no unit where the user pays (`locked.unit`
    null) and none beside a share of a named base. `(owed, banned)`."""
    period_words = chain_mod.CHAIN_PERIOD_WORDS.get(cost.get("period"), "")
    unit = str(cost.get("unit") or "").strip()
    per_unit = f"per {unit}" if unit else ""
    if key == "commercial.existing_sacrifice":
        if chain_mod.percent_of_base(cost, chain_mod.base_of(cost, occasion)):
            # spec 141 FR-7 (keel-cloud 227 FR-3): *per {unit}* beside a percent of a named base is banned no more --
            # keel-web 178 draws it (`chain.equation_per_drawn`), a web before it not (`equation_per_drawn_173`)
            return [period_words], []
        return [per_unit, period_words], []
    share_of_base = isinstance(price, dict) and price.get("shape") == "SHARE" and not chain_mod.recovered(price) \
        and chain_mod.base_of(cost, occasion) is not None
    if not b2b or share_of_base:
        return [period_words], [per_unit]
    return [per_unit, period_words], []


def commitment_check_faults(seen: dict | None, question: dict | None, name: str | None) -> list[dict]:
    """Spec 137 FR-3 (keel-web 173 FR-1, keel-cloud 213 FR-8, contract 59): Commitment's Check screen as the walk read it
    -- the four answers drawn (`commitment-answers`, each `commitment-answer`) are the served `answers` in served order,
    their first *Yes, I'd {step}* and last two the registry's (`spoken.commitment_answers`); the note drawn
    (`commitment-note`) is the served `note`, owed exactly where the step moves money and names no place it goes
    (`spoken.commitment_note`: Palus' *Say where the money goes (into Palus).*). An older cloud serves neither and the
    page draws neither. Every miss is one fault `{what, drawn, want}`."""
    if not seen or not question:
        return []
    faults: list[dict] = []

    def fault(what: str, drawn, want) -> None:
        if drawn != want:
            faults.append({"what": what, "drawn": drawn, "want": want})

    block = seen.get("commitment") or {}
    served = question.get("answers")
    fault("the four answers drawn are the served ones", block.get("answers") or None, served or None)
    fault("the note drawn is the served one", block.get("note"), question.get("note"))
    rows = [r.get("text") for r in seen.get("rows") or [] if not r.get("locked")]
    step = seen.get("field") or (rows[0] if rows else None)
    if served:
        composed = spoken_mod.commitment_answers([step] if step else [])
        fault("the answers' first and last two are code's", [served[0], *served[2:]] if len(served) == 4 else served,
              [composed[0], *composed[2:]] if composed else None)
        fault("the note is owed exactly where the step moves money nowhere", question.get("note"),
              spoken_mod.commitment_note(step, name))
    return faults


def cost_line_owed(b2b: bool, context: dict, persona: dict | None = None) -> tuple[str, re.Pattern]:
    """Spec 090 FR-1 (keel-web 134 T003, `lib/costLine.ts`): the cost box's line as the page composes it on a fresh
    draft -- who pays (the buyer's organisation on a B2B study, else the context's people) and the core of the loss
    (*each <occasion>*, the occasion the *of* box arrives with) -- and the shape it must have for the parts the wire
    serves: *How would you put the cost of ... to ...?* where both are, the shorter forms where not."""
    payer, core = vs_screens.cost_line_parts(b2b, context, chain_fill(persona or {}, context, b2b)["base"])
    if payer and core:
        shape = r"How would you put the cost of .+ to .+\?"
    elif core:
        shape = r"How would you put the cost of .+\?"
    elif payer:
        shape = r"How would you put what it costs .+\?"
    else:
        shape = re.escape(vs_screens.CHAIN_COST_HOW)
    return vs_screens.cost_how_line(payer, core), re.compile(shape)


def _hold_the_mode_first(j: Journey, seen: dict) -> None:
    """Spec 090 FR-1 (keel-web 134 FR-1): the cost box asks the mode first and alone -- neither *Per* nor a period chip
    on the page before a mode is picked -- under the page's own line (`chain-cost-line`), which names the cost, who
    pays it and the core of the loss in the shape the served parts allow, and never the circumstance."""
    context = j.get(j.project("/context")) or {}
    owed, shape = cost_line_owed(vs.is_b2b(j.entry), context, j.get(j.project("/persona")) or {})
    circumstance = str(((context.get("fields") or {}).get("circumstance")) or "").strip()
    with _step(j, "the cost step asks the mode first, alone, under the line that names the cost, who pays it and the "
                  "core of the loss -- never the circumstance (keel-web 134)", party="founder") as h:
        line = str(seen.get("line") or "")
        h.record_assert({"before_mode": {"unit": 0, "periods": 0}, "line": owed, "shape": shape.pattern},
                        {"before_mode": seen.get("before_mode"), "line": line, "circumstance": circumstance})
        assert seen.get("before_mode") == {"unit": 0, "periods": 0}, seen.get("before_mode")
        assert shape.fullmatch(line), {"line": line, "shape": shape.pattern}
        assert not circumstance or circumstance.lower() not in line.lower(), {"line": line,
                                                                              "circumstance": circumstance}
        if j.strict:
            assert line == owed, {"line": line, "owed": owed}


def cost_fill_rate_owed(drawn_rate: dict | None) -> dict | None:
    """Spec 096 FR-2: what the cost step's rate box owes as drawn -- the view's `hourlyRate` as it was **before** the
    screen's own save (Keel's default for the market and the role, `HourlyRates.defaultFor`, while `defaulted`): its
    amount, and the default note iff `defaulted`. None where the view priced no hours (no rate is owed)."""
    if not isinstance(drawn_rate, dict) or drawn_rate.get("amount") is None:
        return None
    return {"rate": str(drawn_rate["amount"]),
            "rate_note": vs_screens.HOURLY_RATE_DEFAULTED if drawn_rate.get("defaulted") else None}


def cost_fill_rate_faults(filled: dict, drawn_rate: dict | None) -> list[dict]:
    """Spec 096 FR-2 (keel-web 123 FR-2): the rate box as the chain screen read it before typing (`filled`, from
    `Corridor._chain_cost`) held to the view before the save (`drawn_rate`) -- the amount drawn, the note drawn iff
    `defaulted`, and the order (the rate under the hours row, above what the time goes on). `[]` where it holds or where
    no rate is owed."""
    owed = cost_fill_rate_owed(drawn_rate)
    if owed is None:
        return []
    faults: list[dict] = []
    drawn = filled.get("rate")
    if drawn in (None, ""):
        faults.append({"rate": "not drawn", "owed": owed["rate"]})
    else:
        try:
            same = float(drawn) == float(owed["rate"])
        except (TypeError, ValueError):
            same = False
        if not same:
            faults.append({"rate": drawn, "owed": owed["rate"]})
    if filled.get("rate_note") != owed["rate_note"]:
        faults.append({"rate_note": filled.get("rate_note"), "owed": owed["rate_note"],
                       "defaulted": bool(drawn_rate.get("defaulted"))})
    low, at, base = (list(filled.get("order") or []) + [None] * 3)[:3]
    if None not in (low, at) and not low <= at:
        faults.append({"the rate sits above the hours": filled.get("order")})
    if None not in (at, base) and not at <= base:
        faults.append({"the rate sits under what the time goes on": filled.get("order")})
    return faults


def saved_rate_faults(saved_rate: dict | None, entry_rate) -> list[dict]:
    """Spec 096 FR-2: after the cost step's own save, the view's `hourlyRate` is the entry's own rate (the one the chain
    screen typed into `chain-rate`) with `defaulted: false`. `[]` where it holds or where the entry states no rate."""
    if entry_rate is None:
        return []
    saved = saved_rate if isinstance(saved_rate, dict) else {}
    faults: list[dict] = []
    amount = saved.get("amount")
    try:
        same = amount is not None and float(amount) == float(entry_rate)
    except (TypeError, ValueError):
        same = False
    if not same:
        faults.append({"amount": amount, "entry": entry_rate})
    if saved.get("defaulted") is not False:
        faults.append({"defaulted": saved.get("defaulted"), "owed": False})
    return faults


def _hold_the_cost_fill(j: Journey, cost: dict, filled: dict, drawn_rate: dict | None = None) -> None:
    """Spec 075 FR-2 (keel-web 123 FR-1, FR-2): the chain cost step's boxes arrive filled -- *Per* with the role word,
    *of* (on a way with the box) with the occasion -- each with its muted helper line; on *Time it takes* at a study the
    view prices hours for (`hourlyRate`), the rate drawn under the hours row with Keel's figure and its default note.

    Spec 082 FR-2: `filled` is read as keel-web draws it (`Corridor._chain_cost`) -- *Per* and its helper before
    anything is typed; *of*, its helper and on hours the rate and its note after the period pill, once the equation is
    on the page (keel-web 123 FR-1 draws the *of* box inside the equation: a mode, a unit and a period). The pins are
    unchanged.

    Spec 096 FR-2: the rate is held to the view **as it was before the screen's own save** (`drawn_rate`, the leg's
    read before the walk; `cost_fill_rate_faults`) -- the screen types the entry's rate into `chain-rate` and saves, so
    the view read here, after, carries the entry's rate. That is a second, separate step (`saved_rate_faults`): the
    view's `hourlyRate` is the entry's own with `defaulted: false`."""
    view = j.get(j.project("/calibration/COMMERCIAL")) or {}
    want = chain_fill(j.get(j.project("/persona")) or {}, j.get(j.project("/context")) or {}, vs.is_b2b(j.entry))
    mode = str(cost.get("mode") or "").upper()
    rate_owed = cost_fill_rate_owed(drawn_rate) if mode == "HOURS" else None
    with _step(j, "the cost step: Per arrives filled from the project with its helper line before anything is typed; "
                  "of with its helper line, and on hours the rate under the hours row as the view had it before the "
                  "screen's save, its default note while it is Keel's (spec 096), once the period is picked and "
                  "the equation is drawn (keel-web 123)", party="founder") as h:
        owed = {"unit": want["unit"], "unit_help": vs_screens.CHAIN_UNIT_HELP}
        if mode in ("HOURS", "RATE"):
            owed["base"] = want["base"] or ""
            # spec 132 FR-10 (keel-web 168 FR-6): the rate's line names the base as the box holds it
            owed["base_help"] = vs_screens.CHAIN_HOURS_BASE_HELP if mode == "HOURS" else \
                vs_screens.chain_base_help(filled.get("base") or want["base"])
        if rate_owed is not None:
            owed.update(rate_owed)
        h.record_assert(owed, {**filled, "hourlyRate before the save": drawn_rate})
        assert filled.get("unit_help") == vs_screens.CHAIN_UNIT_HELP, filled
        if mode in ("HOURS", "RATE"):
            assert filled.get("base_help") == owed["base_help"], filled
        if j.strict:
            assert (filled.get("unit") or None) == want["unit"], (filled, want)
            if mode in ("HOURS", "RATE"):
                assert (filled.get("base") or "") == (want["base"] or ""), (filled, want)
        if mode == "HOURS":
            faults = cost_fill_rate_faults(filled, drawn_rate)
            assert not faults, {"faults": faults, "filled": filled, "hourlyRate before the save": drawn_rate}
    if mode == "HOURS" and cost.get("rate") is not None and filled.get("rate") is not None:
        # the screen typed the entry's rate where the box was drawn (`Corridor._chain_cost`), and its Continue saved it
        with _step(j, "the cost step's save: the view's hourly rate is the entry's own, no longer Keel's default "
                      "(spec 096)", party="stack") as h:
            saved = view.get("hourlyRate")
            h.record_assert({"amount": cost.get("rate"), "defaulted": False}, saved)
            faults = saved_rate_faults(saved, cost.get("rate"))
            assert not faults, {"faults": faults, "hourlyRate after the save": saved}


#: keel-web 123 FR-1 (`occasionBase`): an occasion that is a window's unit, or *time*, fills no *of* box.
WINDOW_UNIT_WORDS = {"night", "nights", "day", "days", "working day", "working days", "week", "weeks", "month", "months",
                     "time", "times"}


def chain_fill(persona: dict, context: dict, b2b: bool) -> dict:
    """Spec 075 (keel-web 123 FR-1, keel-cloud's own defaults): what the chain cost's *Per* and *of* arrive filled with
    -- the confirmed context's occasion in *of* (`occasion.noun`, else the founder's own `fields.occasion`; none where
    it is blank, a window's unit or *time*). Spec 141 FR-8 (keel-web 178 FR-4, keel-cloud 227 FR-3: the unit is the one
    typed, never a role word): *Per* arrives empty -- `unit` None; the role word it carried is `chain_fill_177`'s."""
    base = None
    if (context or {}).get("state") == "CONFIRMED":
        noun = str(((context.get("occasion") or {}).get("noun")) or "").strip() or \
            str(((context.get("fields") or {}).get("occasion")) or "").strip()
        if noun and " ".join(noun.lower().split()) not in WINDOW_UNIT_WORDS:
            base = noun
    return {"unit": None, "base": base}


def chain_fill_177(persona: dict, context: dict, b2b: bool) -> dict:
    """keel-web 123 to 177: *Per* arrived filled with the role word (the decider's role on a B2B study, else the
    problem's actor) -- read only where a test names the web before 178."""
    unit = str((((persona or {}).get("decider") or {}).get("role") if b2b else (persona or {}).get("problemActor"))
               or "").strip() or None
    return {**chain_fill(persona, context, b2b), "unit": unit}


def hours_cost_box(cost: dict, rate, money: str, *, symbol: str = "$") -> str:
    """keel-cloud 140 FR-1 (`CostEstimate.costBoxSaid`), restated: an hours estimate's cost box -- *40 to 80 hours a
    month at $80 an hour, $3,200 to $6,400 a month*; a single value *60 hours a month at $80 an hour, $4,800 a month*."""
    def number(v) -> str:
        f = float(v)
        return f"{int(f):,}" if f.is_integer() else f"{f:,}"
    low, high = cost.get("low"), cost.get("high")
    hours = number(low) if high is None or float(high) == float(low) else f"{number(low)} to {number(high)}"
    period = chain_mod.CHAIN_PERIOD_WORDS.get(cost.get("period"), cost.get("period") or "")
    return f"{hours} hours {period} at {symbol}{number(rate)} an hour, {money}"


def _hold_the_price_sent(j: Journey, seen: dict) -> None:
    """Spec 137 FR-3 (keel-web 173 FR-2, contract 59): on up front then a plan the walk typed the plan's two boxes and,
    where the entry's plan is optional, ticked *Optional plan*; the press's PUT carries the plan's `low`, `high` and
    `optional` as the entry states them (`vs.founder_price`; 21-codyco 1000 and 1500, 13-aircaps optional)."""
    price = vs.founder_price(j.entry)
    if not seen.get("chain") or not price or price.get("shape") != "UPFRONT_THEN" or price.get("thenNothing"):
        return
    with _step(j, "the Price step: the plan's low and high and the optional plan typed in their boxes, and PUT as the "
                  "founder stated them (keel-web 173, contract 59)", party="founder") as h:
        faults = vs_screens.price_sent_faults(price, seen.get("sent_price"))
        boxes = seen.get("plan_boxes") or {}
        if boxes.get("high") is None:
            faults.append({"what": "no second plan box drawn (chain-plan-high)", "boxes": boxes})
        if price.get("optional") and not boxes.get("optional"):
            faults.append({"what": "Optional plan not ticked", "boxes": boxes})
        h.record_assert({"price": price, "faults": []}, {"sent": seen.get("sent_price"), "boxes": boxes,
                                                         "faults": faults})
        assert not faults, json.dumps(faults, indent=2)


def _hold_the_free_pill(j: Journey, seen: dict) -> None:
    """Spec 139 FR-3 (keel-web 175 FR-5): where the user pays, the price step draws neither *Free to them*
    (`chain-shape-FREE`) nor its hint (`chain-free-hint`) -- absent, not greyed; a saved FREE is drawn
    (`vs_screens.free_drawn_faults`)."""
    b2b = vs.is_b2b(j.entry)
    if b2b or not seen.get("chain"):
        return
    with _step(j, "the Price step where the user pays draws no *Free to them* and no hint (keel-web 175)",
               party="founder") as h:
        faults = vs_screens.free_drawn_faults(seen, b2b, vs.founder_price(j.entry))
        h.record_assert({"free_drawn": False, "free_hint_drawn": False},
                        {"free_drawn": seen.get("free_drawn"), "free_hint_drawn": seen.get("free_hint_drawn")})
        assert not faults, json.dumps(faults, indent=2)


def _read_purchase_steps(j: Journey) -> None:
    """Spec 175 FR-5 (keel-cloud 288 FR-16, contract 99): where the walk reaches Purchase friction, the steps Keel
    proposes are read off `GET calibration/COMMERCIAL/purchase-steps` (four to six, each at most six words) and kept on
    the record; a cloud before 288 (404) or a reply out of shape is a finding, never a stop. The founder's pick and guess
    are saved by today's PUT, unchanged."""
    status, body = j.call("GET", j.project(vs.PURCHASE_STEPS_PATH), ok=(200, 404, 409, 422, 503))
    j.screens.setdefault("COMMERCIAL", {})["purchase_steps"] = {"status": status, "body": body}
    if status == 404:
        j.findings.append({"what": "no `purchase-steps` on this cloud (before keel-cloud 288)", "status": status})
        return
    faults = vs.purchase_steps_faults(body) if status < 400 else [{"status": status, "body": body}]
    if faults:
        j.findings.append({"what": "the purchase steps Keel proposes are not keel-cloud 288's shape (four to six, each "
                                   "at most six words)", "faults": faults})


def _hold_commitment_check(j: Journey, question: dict, seen: dict) -> None:
    """Spec 137 FR-3 (keel-web 173 FR-1, keel-cloud 213 FR-8): the four answers and the note on Commitment's Check
    screen (`commitment_check_faults`)."""
    with _step(j, "commercial.commitment: the Check screen draws the four answers strangers get and the note where the "
                  "money goes, as served (keel-web 173, contract 59)", party="founder") as h:
        faults = commitment_check_faults(seen, question, j.idea_name)
        h.record_assert({"answers": question.get("answers"), "note": question.get("note"), "faults": []},
                        {"drawn": seen.get("commitment"), "faults": faults})
        assert not faults, json.dumps(faults, indent=2)


def price_question_faults(view: dict | None, idea_name: str | None, offer_name: str | None) -> list:
    """Spec 141 FR-3 (keel-cloud 220 FR-1): the Price question the founder's COMMERCIAL calibration serves names the idea
    by its name where the study holds one (`vs.price_question`), else the offer; `[]` where none is served (a free
    price, a study without the money) or it is the one owed."""
    served = next((q for q in (view or {}).get("questions") or [] if q.get("dimension") == "commercial.price"), None)
    asked = (served or {}).get("question")
    if not asked:
        return []
    want = vs.price_question(idea_name, offer_name)
    return [] if " ".join(str(asked).split()) == want else [{"price question": asked, "want": want}]


def _hold_the_price_boxes(j: Journey, seen: dict) -> None:
    """Spec 075 FR-2 (keel-cloud 140, 141): the Price step's cost box draws the served `costEstimate.said` in keel-web's
    frame (*You estimate the problem costs them {said}.*) -- on an estimate in hours, 140's words: the hours, the rate,
    then the money -- and, where the chain draws it, the Ability to pay box is the served `abilityToPay.sentence`, Keel's
    reading (*Keel reads ...*), never the founder's *You said*."""
    view = j.get(j.project("/calibration/COMMERCIAL")) or {}
    estimate = view.get("costEstimate") or {}
    said = estimate.get("said")
    cost = j.entry.cost() or {}
    with _step(j, "the Price step: the cost box says the served estimate -- on hours, the hours and the rate before the "
                  "money (keel-cloud 140) -- and Ability to pay's box is Keel's reading (keel-cloud 141)",
               party="founder") as h:
        want = vs_screens.PRICE_COST_BOX.format(said=said) if said else None
        ability = (view.get("abilityToPay") or {}).get("sentence")
        h.record_assert({"costbox": want, "ability": ability},
                        {"costbox": seen.get("costbox"), "ability": seen.get("ability"), "costEstimate": estimate,
                         "hourlyRate": view.get("hourlyRate")})
        assert (seen.get("costbox") or None) == want, {"drawn": seen.get("costbox"), "want": want}
        if said and str(cost.get("mode") or "").upper() == "HOURS" and j.strict:
            rate = (view.get("hourlyRate") or {}).get("amount")
            money = said.rsplit(", ", 1)[-1]
            assert said == hours_cost_box(cost, rate, money), {"said": said, "want": hours_cost_box(cost, rate, money)}
        if seen.get("ability"):
            assert seen["ability"] == ability, {"drawn": seen["ability"], "served": ability}
            assert not seen["ability"].startswith("You said"), seen["ability"]
        # spec 141 FR-3 (keel-cloud 220): the question names the idea where the study holds a name
        faults = price_question_faults(view, j.idea_name or getattr(j.entry, "idea_name", None),
                                       (j.entry.interpretations or {}).get("offer_name"))
        assert not faults, faults


def _hourly_rate(j: Journey) -> None:
    """A B2B entry records the hourly rate its brief prices hours at. keel-web draws the rate only
    under an HOURS cost estimate, and every corpus estimate is an AMOUNT, so where keel-cloud's
    market default is not the entry's the rate is set on the wire -- and the step says which it was."""
    view = j.get(j.project("/calibration/COMMERCIAL")) or {}
    rate = (view.get("hourlyRate") or {}).get("amount")
    with _step(j, "the hourly rate is the entry's own", party="stack", kind="protocol") as h:
        if rate is not None and float(rate) == float(j.founder.hourly_rate):
            h.record_wire({"hourlyRate": j.founder.hourly_rate}, {"default": rate, "set": False})
            return
        body = {"expectedRevision": view.get("revision"), "hourlyRate": j.founder.hourly_rate}
        _, saved = j.call("PUT", j.project("/calibration/COMMERCIAL"), body)
        # The write moved the project's revision under the page the founder is on (step 5), which would post
        # its lock at the revision it read: the page is reloaded, the way a founder coming back has it.
        j.page.reload(wait_until="load")
        h.record_wire(body, {"default": rate, "set": True, "saved": saved, "reloaded": j.page.url})


#: Spec 148 FR-2 (keel-cloud 212, 216, 238): the gate's E7 and E9 refusals by their words -- `(rule, words, refusal,
#: keel-cloud spec)`, the first that matches; each a `RESULT_INVALID` past the repair turn (thrown, never served).
GATE_REFUSALS = (
    ("E7", "is what every one of them does in the segment", "the segment", "238 FR-1"),
    ("E7", "carries none of went_wrong's own words", "the hurt's kind dropped", "238 FR-3"),
    ("E7", "a word the founder never gave", "a word the founder never gave", "238 FR-3"),
    ("E7", "is the routine (", "the routine", "212 FR-2"),
    ("E7", "beside event", "routine or went_wrong missing", "212 FR-2"),
    ("E9", "names none of what went wrong", "the no-sayer names no word of the hurt", "238 FR-2"),
    ("E9", "differs from the rest by the routine", "the no-sayer set apart by the routine", "216 FR-1"),
    ("E9", "someone outside the segment", "the no-sayer outside the segment", "216 FR-1"),
    ("E9", "write no_sayer beside event", "the no-sayer missing", "216 FR-1"),
    ("E9", "", "what might have been", "206 FR-1"),
)
_GATE_REFUSED = re.compile(r"(?:(?P<status>[A-Z_]+):\s*)?(?:(?P<path>result\.[\w\[\].]+):\s*)?(?P<rule>E7|E9): "
                           r"(?P<why>.+)", re.DOTALL)


def gate_refusal(said: str | None, vector: str | None = None) -> dict | None:
    """Spec 148 FR-2 (keel-cloud 238 FR-1 to FR-3, FR-5): a refused job's words (`status: path: why`, as `_retried` reads
    the interaction) read as the gate's E7 / E9 refusal -- `{rule, refusal, spec, vector, path, said}` -- or None where
    it is none (another rule, or no `RESULT_INVALID`). E8 (a state, a verdict, blame) is never here: a word rule, served
    with its note past the repair turn (keel-cloud 231, 238 FR-4), read as a lock note (`backtest.LOCK_NOTES`). The
    project step's seed refusal (238 FR-3, `wordTheFounderGave`) carries the same `result.questions[0].event` path and
    reads the same."""
    text = str(said or "").strip()
    m = _GATE_REFUSED.search(text)
    if m is None or (m.group("status") and m.group("status") != "RESULT_INVALID") \
            or (m.group("status") is None and "RESULT_INVALID" not in text):
        return None
    why = m.group("why")
    for rule, words, refusal, spec in GATE_REFUSALS:
        if rule == m.group("rule") and words in why:
            return {"rule": rule, "refusal": refusal, "spec": f"keel-cloud {spec}", "vector": vector,
                    "path": m.group("path"), "said": f"{rule}: {why}"[:600]}
    return None


def _wait_calibration(j: Journey, vector: str, *, timeout_s: float = 90) -> dict:
    deadline = time.monotonic() + timeout_s * j.patience
    view: dict = {}
    while time.monotonic() < deadline:
        view = j.get(j.project(f"/calibration/{vector}")) or {}
        if view.get("state") == "READY":
            return view
        if view.get("state") == "FAILED":
            why = j.get(f"/v2/inference-interactions/{view.get('interactionId')}") or {}
            said = f"{why.get('status')}: {why.get('diagnostic') or why.get('refusal')}"
            # spec 148 FR-2 (keel-cloud 238): the gate's E7 / E9 past the repair turn, by rule -- each kept
            refused = gate_refusal(said, vector)
            if refused is not None and isinstance(getattr(j, "gate_refusals", None), list):
                j.gate_refusals.append({**refused, "stopped": False})
            if _retried(j, f"{vector} calibration", said, j.project(f"/calibration/{vector}/retry")):
                deadline = time.monotonic() + timeout_s * j.patience
                continue
            if refused is not None:
                if isinstance(getattr(j, "gate_refusals", None), list) and j.gate_refusals:
                    j.gate_refusals[-1]["stopped"] = True
                # a named stop: the rule and the refusal, then the words as served
                raise AssertionError(f"{vector}'s calibration questions FAILED -- stopped by {refused['rule']} "
                                     f"({refused['refusal']}, {refused['spec']}) past the repair turn: {said}")
            raise AssertionError(f"{vector}'s calibration questions FAILED: {said}")
        time.sleep(0.5)
    raise AssertionError(f"{vector}'s calibration questions never became READY: {view}")


def _retried(j: Journey, what: str, said: str, retry_path: str) -> bool:
    """Spec 062: a failed model job retried as the founder's screen retries it, while the journey has retries left
    (`Journey.retries`, 0 but on the back-test); the failure is a finding, recorded with the screen as it stood."""
    if getattr(j, "retries", 0) <= 0:
        return False
    j.retries -= 1
    camera = getattr(j, "camera", None)
    reason = str(said).split(":", 1)[0].strip() or "FAILED"
    if camera is not None:
        # spec 119 FR-8: the page as it stood when the job was refused is evidence, never a scored founder screen -- on
        # 10-palus SOLUTION it was the idea step still waiting (the kicker and the what box's hint, no text), captured
        # twice as `failed-solution-calibration` and scored R1 = 0, R2 = 0 by the founder-reader. Named by the served
        # reason (`RESULT_INVALID`, ...), kept apart (`Camera.failure_shots`, the bundle's `failure_screens`)
        evidence = getattr(camera, "evidence", None)
        if callable(evidence):
            evidence(f"{what.replace(' ', '-').lower()}-{reason}", said)
    with _step(j, f"{what}: Keel's AI's result was refused ({said}), and the founder retries it (spec 062: a "
                  "finding, recorded)", party="founder", kind="note") as h:
        status, body = j.call("POST", retry_path, {}, ok=(200, 201, 202, 204, 409, 422))
        finding = {"what": what, "refused": said, "reason": reason, "retry": {"path": retry_path, "status": status}}
        # spec 148 FR-2 (keel-cloud 238): the gate's E7 / E9 named by rule and refusal beside the reason
        refused = gate_refusal(said)
        if refused is not None:
            finding.update({k: refused[k] for k in ("rule", "refusal", "spec")})
        j.findings.append(finding)
        h.record_wire({"POST": retry_path, "because": said}, {"status": status, "body": body})
        # the screen is reloaded on the retried job, the way a founder pressing Try again sees it start over
        j.page.reload(wait_until="load")
    return status in (200, 201, 202, 204)


def leg_persona(j: Journey) -> None:
    """Who decides to pay, on the persona step: the same person on a B2C entry, the entry's
    decision-maker role on a B2B one -- which is what gives a B2B study its second respondent type
    and its commercial link."""
    drawn = j.corridor.persona(j.founder.decider) or {}
    # spec 175 FR-5 (keel-web 284 FR-9): a page with one box sends the title alone; the cloud derives *the {title}*
    title_alone = bool(drawn.get("title_alone")) if isinstance(drawn, dict) else False
    with _step(j, "the persona yields one respondent type, or two on a B2B entry") as h:
        view = j.get(j.project("/persona")) or {}
        types = view.get("respondentTypes") or []
        # spec 071 (keel-cloud 133): B2B money alone asks nobody with the problem -- the decision-maker's type alone
        want = (1 if vs.primary_link(j.entry) else 0) + (1 if vs.is_b2b(j.entry) else 0)
        h.record_assert(want, types)
        assert len(types) == want, types
        if vs.is_b2b(j.entry):
            assert sum(1 for t in types if t.get("commercialLink")) == 1, types
            assert (view.get("decider") or {}).get("role") == vs.decider_role_served(j.founder.decider,
                                                                                 title_alone=title_alone), view
            # spec 064 FR-6 (keel-cloud 123 FR-10): the title sent is the one served
            assert view.get("deciderTitle") == vs.decider_sent(j.founder.decider, title_alone=title_alone).get(
                "title", j.founder.decider.get("title")), view
            # spec 133 FR-3 (keel-cloud 211 FR-8): the decider's *who answers* option is the whole title as typed (the
            # role where none), never its last word (*Director*); Buyer and payer is not saved yet, so no co-decider
            label = next(t.get("label") for t in types if t.get("commercialLink"))
            want_label = vs.who_answers(j.founder.decider.get("title"), j.founder.decider.get("role"))
            h.record_assert(want_label, label)
            assert label == want_label, {"who answers": label, "want": want_label}


# ---------------------------------------------------------------------------------- leg 4: lock

def leg_lock(j: Journey) -> None:
    """Step 5's two screens since keel-web 113 FR-2 hid *A word from you* (spec 073 FR-2: *The pilot* 1 of 2, L1 *Who
    asks the questions* 2 of 2 -- on the own door one line and *Lock and approve*; the problem study's who asks alone,
    no counter; the word's address answers with the first screen), then the lock:
    **one** RESPONDENT_QUESTIONS job (keel-cloud 091, contract 14: part 1 on the
    primary link, the gate's clause; parts 2 and 3 -- on B2B part 3 the decision-maker's link's -- composed by code in
    the lock's own commit), READY before anyone is invited, and the lock storing every saved list with its picked
    index (design §6, D7)."""
    # spec 072 FR-1 (runs/DRIFT.md #95, closed by keel-cloud 134): the plan reads complete over the scope before the press
    plan_complete(j)
    # spec 071 (keel-web 109 FR-3, keel-cloud 133 FR-4): the problem study asks no pilot question -- no pilot screen
    pilot = j.scope != "PROBLEM"
    # spec 114 FR-1 (keel-web 146 FR-2): the pilot is a Yes / No pick; the quoted first step where the money is in scope
    step = stored_first_step(j) if pilot else None
    yes = vs.founder_pilot(j.entry)
    drawn = j.corridor.word_pilot_and_lock(pilot=pilot, pilot_yes=yes, step=step is not None)
    if drawn.get("disabled"):
        _drift_95_guard(j, drawn)
    if (drawn.get("status") or 200) >= 400:
        drawn = {**drawn, **_answer_the_refused_lock(j, drawn)}
    j.receipt = drawn.get("receipt") or {}
    j.screens["L1"] = drawn.get("l1") or {}
    j.changed["before_counters"] = drawn.get("counters")       # spec 071: step 5's counters (not a page drawn)
    _hold_no_word(j, drawn)
    if pilot:
        _hold_the_pilot_pick(j, drawn, yes=yes, step=step)
    if getattr(j, "keels_door", False):
        _keels_door_l1(j, drawn)
    else:
        _own_door_l1(j, drawn)
    _lock_lands(j)


# ----------------------------------------------------------------- spec 114 FR-1: the pilot screen is a pick

def _note_what_it_is(j, idea: dict) -> None:
    """Spec 130 (keel-cloud 197 FR-3): the idea card's plain words (`IdeaView.whatItIs`, Keel's short name accepted, or
    the founder's own) held to 197's rule -- never empty, at most eight words, the kind of thing rather than the outcome
    (`vs.what_it_is_faults` against the mechanism's output) -- each fault a finding, never a stop (the cloud refuses or
    repairs the draft itself; a card served before 197 may say five words of outcome)."""
    output = idea.get("output") or (getattr(j.entry, "solution_mechanism", None) or {}).get("output")
    faults = vs.what_it_is_faults(idea.get("whatItIs"), output)
    if faults and hasattr(j, "findings"):
        j.findings.append({"what": "the idea card's what it is (keel-cloud 197 FR-3)", "faults": faults,
                           "served": {k: idea.get(k) for k in ("what", "whatItIs", "shortName", "line")}})


def commitment_step(view: dict | None) -> str | None:
    """keel-web 146 `commitmentStep` (`lib/founderLists.ts`): the founder's Commitment step as the COMMERCIAL calibration
    stores it -- `commercial.commitment`'s `answer.list.items[pickedIndex ?? 0].label`, trimmed -- or None where it is
    left out (*I'm not sure*), unsaved or empty. (The web falls back to the locked plan's lists, which are null before the
    lock, where the pilot screen is.)"""
    question = next((q for q in (view or {}).get("questions") or [] if q.get("dimension") == "commercial.commitment"),
                    None)
    answer = (question or {}).get("answer") or {}
    if answer.get("unsure"):
        return None
    saved = answer.get("list") or {}
    items = saved.get("items") or []
    index = saved.get("pickedIndex") or 0
    label = " ".join(str((items[index] or {}).get("label") or "").split()) if 0 <= index < len(items) else ""
    return label or None


def stored_first_step(j: Journey) -> str | None:
    """The step the pilot screen quotes (keel-web 146 FR-2): where the money is in scope, the stored Commitment step;
    None on a study without the money (SOLUTION: the page makes no calibration read)."""
    if "COMMERCIAL" not in vs.scope_vectors(j.entry):
        return None
    return commitment_step(j.get(j.project("/calibration/COMMERCIAL")))


def pilot_pick_faults(pilot: dict | None, *, yes: bool, step: str | None) -> list[dict]:
    """Spec 114 FR-1 (keel-web 146 FR-2): the pilot screen as it opened and as it was picked, against what 146 draws --
    the radiogroup with two radio cards, *Yes, ask them* and *No pilot*, neither checked on open; Continue *Continue*
    and disabled; no text box, no checkbox; the quoted *Your first step: {step}* where a step is stored, none where not;
    after the pick the picked card checked alone and Continue *Continue · Yes* / *Continue · No*, pressed with that label;
    and the founder's word written on *No* only -- one `PUT /word` with `pilotEnabled: false`, answered 2xx; *Yes* on a
    new project writes nothing (the stored default is true). Every miss is one fault `{what, drawn, want}`."""
    if not pilot:
        return [{"what": "no pilot screen was read", "drawn": pilot, "want": "the pilot pick"}]
    faults: list[dict] = []

    def fault(what: str, drawn, want) -> None:
        if drawn != want:
            faults.append({"what": what, "drawn": drawn, "want": want})

    opened = pilot.get("opened") or {}
    fault("the cards' group", (pilot.get("group") or {}).get("role"), "radiogroup")
    fault("the cards on open", [(c.get("testid"), c.get("role"), c.get("text"), c.get("checked"))
                                for c in opened.get("cards") or []],
          [(t, "radio", words, "false") for t, words in vs_screens.PILOT_CARDS.items()])
    fault("Continue on open", opened.get("continue"), {"text": vs_screens.BEFORE_CONTINUE, "disabled": True})
    fault("text boxes on the screen", pilot.get("textboxes"), 0)
    fault("checkboxes on the screen", pilot.get("checkboxes"), 0)
    fault("the quoted first step", pilot.get("step_line"),
          f"{vs_screens.PILOT_FIRST_STEP}{step}" if step else None)
    picked = "Yes" if yes else "No"
    fault("the pick", pilot.get("picked"), picked)
    after = pilot.get("after") or {}
    fault("the cards after the pick", [(c.get("testid"), c.get("checked")) for c in after.get("cards") or []],
          [(t, "true" if t == vs_screens.pilot_testid(yes) else "false") for t in vs_screens.PILOT_CARDS])
    label = vs_screens.pilot_continue(yes)
    fault("Continue after the pick", after.get("continue"), {"text": label, "disabled": False})
    fault("the label pressed", pilot.get("pressed"), label)
    writes = pilot.get("writes") or []
    if yes:
        fault("PUT /word on Yes", writes, [])
    else:
        fault("PUT /word on No", [((w.get("body") or {}).get("pilotEnabled") if isinstance(w.get("body"), dict)
                                   else w.get("body"), isinstance(w.get("status"), int) and 200 <= w["status"] < 300)
                                  for w in writes], [(False, True)])
    return faults


def _hold_the_pilot_pick(j: Journey, drawn: dict, *, yes: bool, step: str | None) -> None:
    """Spec 114 FR-1 (keel-web 146 FR-2): the walk picks on the pilot screen -- *Yes, ask them* (the corpus's
    `pilot_opt_in` people expect the pilot line at the end, spec 067 FR-6), *No pilot* where the founder opts out -- and
    the screen is held to 146 (`pilot_pick_faults`). The pick is the founder's answer on the `ready-pilot` screen of
    record (`j.changed["pilot"]`: `{step, picked}`, read by the back-test's `founder_answer`)."""
    pilot = (drawn.get("ready") or {}).get("pilot")
    j.changed["pilot"] = {"step": (pilot or {}).get("step"), "picked": (pilot or {}).get("picked"),
                          "pressed": (pilot or {}).get("pressed")}
    faults = pilot_pick_faults(pilot, yes=yes, step=step)
    with _step(j, f"the pilot screen opens with neither card picked and Continue held{', quoting the first step' if step else ''}; "
                  f"the founder picks *{vs_screens.PILOT_CARDS[vs_screens.pilot_testid(yes)]}* and presses "
                  f"*{vs_screens.pilot_continue(yes)}*; " + ("nothing is written (the stored opt-in is already yes)"
                                                           if yes else "the word is written with pilotEnabled false")
                  + " (keel-web 146 FR-2)", party="founder") as h:
        h.record_assert({"faults": []}, {"faults": faults, "pilot": pilot})
        assert not faults, faults


# ------------------------------------------------- spec 070 FR-1: a refused lock, answered on the idea card

#: Spec 096 FR-3 (keel-cloud 165): the cloud names the decision-maker's line *the idea card's decision-maker's how
#: line*, read as `howDecider`; *how* and *belief* as before.
_LOCK_LINE = re.compile(r"the idea card's (decision-maker's how|how|belief) line")
_LOCK_LINE_NAMES = {"decision-maker's how": "howDecider"}
_LOCK_WORD = re.compile(r"still says '(.+?)', which")


def lock_refusal(status: int | None, body) -> dict | None:
    """Spec 070 FR-1 (keel-cloud 131 FR-5, `Project.lock`): a refused lock read off its 422 -- `{code, rule, problem,
    fix, line, word}`, the fix the wire's `remedy` (or a `fix`), the line and the word named in the problem (*the idea
    card's how line still says 'PMS', which ...*); None for any other answer. Spec 096 FR-3 (keel-cloud 165): *the idea
    card's decision-maker's how line* is the line `howDecider`."""
    body = body if isinstance(body, dict) else {}
    if status != 422 or body.get("code") != "TEXT_REFUSED":
        return None
    problem = str(body.get("problem") or "")
    line, word = _LOCK_LINE.search(problem), _LOCK_WORD.search(problem)
    return {"code": body.get("code"), "rule": body.get("rule"), "problem": problem,
            "fix": body.get("fix") or body.get("remedy"),
            "line": _LOCK_LINE_NAMES.get(line.group(1), line.group(1)) if line else None,
            "word": word.group(1) if word else None}


#: Spec 070 FR-1: the lines the founder edits for a refusal that names one. Spec 096 FR-3 (keel-cloud 165 names each):
#: *how* edits `how` alone, the decision-maker's how line `howDecider` alone.
LOCK_EDITS = {"how": ("how",), "howDecider": ("howDecider",), "belief": ("belief",)}


def answer_refused_lock(refused: dict, *, entry, read_lines: Callable[[], dict], edit: Callable[[dict], dict],
                        relock: Callable[[], dict], audience_words=(), most: int = 4) -> dict:
    """Spec 070 FR-1: a refused lock answered the way a founder answers it -- the refusal's `problem` and `fix` read,
    the named line edited on the idea card (`instructions.corpus.plain_line`: the entry's own plain words, the fix's
    suggestion, the names in parentheses dropped, a design-note belief the entry's first benefit -- never a name, list
    or note the founder typed, spec 111 / keel-cloud 176), the lock pressed again; each refusal a `lock_refused`
    finding with the words before and after. Since keel-cloud 176 a back-test walk meets no refusal on 21-codyco's
    typed parenthesis or 16-pairio's typed list, so its `lock_refused` findings fall: the spec working, not a
    regression. Stops (`AssertionError`, the line and
    the words named) on a second refusal of a line already edited, on a refusal naming no line, or where no edit moves
    the word. Returns `{status, receipt, findings, passes}` once the lock lands."""
    from instructions import corpus as corpus_mod                   # noqa: PLC0415
    findings, edited, passes = [], set(), 0
    current = refused
    while True:
        line = current.get("line")
        if line not in LOCK_EDITS:
            raise AssertionError(f"the lock was refused naming no idea-card line: {current}")
        if line in edited:
            findings.append({"what": "lock_refused", **current, "edited": False,
                             "stopped": "a second refusal of a line already edited"})
            raise AssertionError(f"the lock refused the idea card's {line} line again after its edit: "
                                 f"{current.get('problem')!r} (fix: {current.get('fix')!r}); findings {findings}")
        lines = read_lines() or {}
        edits = {}
        for name in LOCK_EDITS[line]:
            before = lines.get(name)
            after = corpus_mod.plain_line(entry, name, before, current.get("word"), current.get("fix"),
                                          audience_words) if before else None
            if after:
                edits[name] = after
        row = {"what": "lock_refused", **current,
               "before": {k: lines.get(k) for k in LOCK_EDITS[line] if lines.get(k)}, "after": dict(edits),
               "edited": bool(edits)}
        findings.append(row)
        if not edits:
            raise AssertionError(f"the lock refused the idea card's {line} line on {current.get('word')!r} and no plain "
                                 f"edit moves it (no entry word, no suggestion in the fix): {current.get('problem')!r}")
        edit(edits)
        edited.add(line)
        passes += 1
        locked = relock() or {}
        status = locked.get("status")
        if status is not None and status < 400:
            return {"status": status, "receipt": locked.get("receipt") or {}, "findings": findings, "passes": passes,
                    "sent": locked.get("sent")}
        nxt = lock_refusal(status, locked.get("receipt"))
        if nxt is None:
            raise AssertionError(f"the lock answered {status} after the idea card's edit: {locked.get('receipt')}")
        if passes >= most:
            raise AssertionError(f"the lock was refused {passes + 1} times: {findings}")
        current = nxt


def _answer_the_refused_lock(j: Journey, drawn: dict) -> dict:
    """`leg_lock`'s half of FR-1: on a back-test the refusal is answered on the idea card (each refusal a finding,
    `j.changed["lock_refused"]`); a golden walk never meets one (no golden reveal trips M5) and fails on it, the body
    named."""
    refused = lock_refusal(drawn.get("status"), drawn.get("receipt"))
    with _step(j, "the lock is answered, not a stop: a refusal (keel-cloud 131 FR-5, TEXT_REFUSED on an M5 word the "
                  "repair turn did not move) is met by editing the idea card's line and locking again",
               party="founder") as h:
        if j.strict or refused is None:
            h.record_assert({"status": 200}, {"status": drawn.get("status"), "body": drawn.get("receipt")})
            raise AssertionError(f"the lock was refused {drawn.get('status')}: {drawn.get('receipt')}")
        idea = j.get(j.project("/idea")) or {}

        def read_lines() -> dict:
            now = j.get(j.project("/idea")) or {}
            return {k: now.get(k) for k in ("how", "howDecider", "belief")}

        edits_seen: list = []

        def edit(edits: dict) -> dict:
            seen = j.corridor.edit_idea_lines(j.project_id, edits)
            edits_seen.append(seen)
            return seen

        answered = answer_refused_lock(refused, entry=j.entry, read_lines=read_lines, edit=edit,
                                       relock=lambda: j.corridor.relock(j.project_id),
                                       audience_words=idea.get("audienceWords") or ())
        j.findings.extend(answered["findings"])
        j.changed.setdefault("lock_refused", []).extend(answered["findings"])
        h.record_assert({"status": "2xx after the edit"}, {"refusal": refused, "answered": answered,
                                                           "screens": edits_seen})
    return {"receipt": answered["receipt"], "status": answered["status"]}


def l1_title_owed(j: Journey) -> str:
    """Spec 090 FR-4 (keel-web 130 FR-2): L1's title names the context's people. Spec 118 FR-4c(f) (keel-web 156 FR-1,
    J-6): `actor_plural` is not on the wire, so the page says the served context's `actor` in the plural by its own
    grammar (`vs_screens.people_plural`, keel-web's `peoplePlural` ported) -- not the entry's `actor_plural`, which the
    context job writes on its own and which differs on 03-lullaby (*parents of babies under six months* against the page's
    *parents*; the matrix's s012, 2026-11-01); the segment's core only where the context names no actor."""
    context = j.get(j.project("/context")) or {}
    actor = str(((context.get("fields") or {}).get("actor")) or "").strip()
    if actor:
        return vs_screens.l1_title(vs_screens.people_plural(actor))
    return vs_screens.l1_title(vs_screens._sentence_lower(((context.get("segment") or {}).get("core"))))


def _keels_door_l1(j: Journey, drawn: dict) -> None:
    """Spec 062 (Keel's door, keel-web 069): L1 draws the faces' carousel with one preselected and *Lock and record
    {face}* (keel-web 130 FR-2; *Lock and record the interviewer* before it); the lock records that face (fake renders
    on the local stack). Held: the three counters and the title (spec 090 FR-4: *Who should ask {people} your
    questions?*, keel-web 130's); the rest recorded."""
    # spec 154 FR-1 (keel-web 187 FR-7, keel-cloud 247 FR-1): the lock picks no face on either door -- *Lock your
    # answers*, no carousel, *Lock and write the questions*, the body {expectedRevision} alone
    with _step(j, "step 5 is two screens since keel-web 113 hid the word -- *Offer a pilot?* 1 of 2 and the lock "
                  f"*{vs_screens.L1_TITLE_191}* 2 of 2 (alone in the problem study), which on Keel's door too picks no "
                  "face: the problem as typed, the plan's rows, the one sentence, *Save and write the questions* with "
                  "its price while unpaid, no Back, {expectedRevision} alone (keel-web 191 FR-1, keel-cloud 247 FR-1 / "
                  "251; spec 154)", party="founder") as h:
        l1 = drawn.get("l1") or {}
        sent = l1.get("sent") if isinstance(l1.get("sent"), dict) else {}
        h.record_assert({"counters": before_counters(j.scope), **_lock_191_want(),
                         "pilot_title": vs_screens.PILOT_TITLE if before_counters(j.scope) else None},
                        {**l1, "counters": drawn["counters"], "receipt": j.receipt,
                         "pilot_title": (drawn.get("ready") or {}).get("pilot_title")})
        assert drawn["counters"] == before_counters(j.scope), drawn
        _lock_191_faults(l1, own_ai=False)
        assert sorted(sent) == ["expectedRevision"], sent


def _plan_view(j: Journey) -> dict:
    plan = j.get(j.project("/plan")) or {}
    return {"complete": plan.get("complete"),
            "vectors": [{k: v.get(k) for k in ("vector", "complete")} for v in plan.get("vectors") or []],
            "persona": (j.get(j.project("/persona")) or {}).get("state")}


def plan_complete(j: Journey) -> None:
    """Spec 072 FR-1 (runs/DRIFT.md #95, closed by keel-cloud 134 FR-1, contract 39 `PlanView.complete`): once the
    scope's calibrations are answered `GET plan` reads `complete: true` -- the context, the calibrations of the scope's
    vectors alone and the persona only where the money is in scope (the lock's own rule) -- and lists the scope's
    vectors, each complete. Held on every study, ALL included (where it always held)."""
    with _step(j, f"{j.entry.id} ({j.scope}): the plan reads complete over the scope's vectors before *Lock and "
                  "approve* is pressed (contract 39; DRIFT #95 closed by keel-cloud 134)", party="founder") as h:
        seen = _plan_view(j)
        want = sorted(vs.scope_vectors(j.entry))
        h.record_assert({"complete": True, "vectors": [{"vector": v, "complete": True} for v in want]}, seen)
        assert seen["complete"] is True, ("GET plan reads complete: false -- DRIFT #95 came back", seen)
        assert sorted(v["vector"] for v in seen["vectors"]) == want, seen
        assert all(v["complete"] is True for v in seen["vectors"]), seen
    j.changed["plan_complete"] = seen


def _drift_95_guard(j: Journey, drawn: dict) -> None:
    """Spec 072 FR-1: runs/DRIFT.md #95 closed (keel-cloud 134) -- *Lock and approve* lights on every study once the plan
    reads complete, and is pressed on the page; nothing locks on the wire round it any more. A button that stays
    disabled for 15 s fails here, the plan as served named."""
    seen = {"button": drawn.get("button"), **_plan_view(j)}
    with _step(j, f"{j.entry.id} ({j.scope}): *Lock and approve* stayed disabled -- DRIFT #95 (closed by keel-cloud "
                  "134) came back; the lock is pressed on the page or not at all", party="founder") as h:
        h.record_assert({"button": "enabled", "complete": True}, seen)
        raise AssertionError(f"*Lock and approve* stayed disabled on a {j.scope} study (runs/DRIFT.md #95): {seen}")


def before_counters(scope: str = "ALL") -> list[str]:
    """Step 5's counters since keel-web 113 FR-2 hid the word (spec 073 FR-2): two screens (the pilot, who asks); none
    in the problem study, whose step is who asks alone (keel-web 109 FR-3: no pilot; 113: no *1 of 1*)."""
    if scope == "PROBLEM":
        return []
    return ["1 of 2", "2 of 2"]


def _hold_no_word(j: Journey, drawn: dict) -> None:
    """Spec 073 FR-2 (keel-web 113 FR-2): the last step starts on its first visible screen -- the pilot, or who asks in
    the problem study -- and the word's own address (`define/ready/word`) answers with that screen; *A word from you*
    is drawn nowhere."""
    ready = drawn.get("ready") or {}
    first = "/define/ready/interviewer" if j.scope == "PROBLEM" else "/define/ready/pilot"
    with _step(j, f"the last step starts on {first.rsplit('/', 1)[-1]} and the word's address redirects there; no *A word "
                  "from you* (keel-web 113 FR-2)", party="founder") as h:
        h.record_assert({"landed": f"…{first}", "word_redirect": f"…{first}", "word_drawn": 0}, ready)
        assert str(ready.get("landed") or "").endswith(first), ready
        assert str(ready.get("word_redirect") or "").endswith(first), ready
        assert ready.get("word_drawn") == 0, ready


def _lock_191_want(own_ai: bool = False) -> dict:
    """keel-web 191 FR-1: the lock screen as the walk holds it."""
    return {"title": vs_screens.L1_TITLE_191, "sub": "", "carousel": False, "problem": 1, "plan_rows": ">= 1",
            "sentence": vs_screens.LOCK_SENTENCE_191, "button": vs_screens.BEFORE_LOCK_191 + ("" if own_ai else " · …"),
            "price": "none" if own_ai else "shown", "back": 0, "sent": ["expectedRevision"]}


def _lock_191_faults(l1: dict, *, own_ai: bool) -> None:
    """keel-web 191 FR-1 (keel-cloud 251): *Save your answers*, no sub, no carousel, the problem box and the plan's rows,
    the one sentence, the button's words with the price on Keel's door while the project is unpaid (*· 1,000 credits*
    or *· your first project is free*) and none on its own AI, no Back on the lock screen."""
    assert l1.get("title") == vs_screens.L1_TITLE_191 and l1.get("carousel") is False, l1
    assert not l1.get("sub"), l1
    assert l1.get("problem") == 1 and int(l1.get("plan_rows") or 0) >= 1, l1
    assert l1.get("sentence") == vs_screens.LOCK_SENTENCE_191, l1
    assert (l1.get("button") or "").startswith(vs_screens.BEFORE_LOCK_191), l1
    assert l1.get("price") == ("none" if own_ai else "shown"), l1
    if own_ai:
        assert " ".join((l1.get("button") or "").split()) == vs_screens.BEFORE_LOCK_191 and not l1.get("price_words"), l1
    assert l1.get("back") == 0, l1


def _own_door_l1(j: Journey, drawn: dict) -> None:
    """Spec 090 FR-4 (keel-web 130 FR-2): on an account on its own AI, L1's title names the people, its line is 130's
    and the lock is *Lock and write the questions*."""
    # spec 154 FR-1 (keel-web 187 FR-7): the same one screen on an account on its own AI -- the door no longer changes
    # the lock's words (130's own-AI line is gone); the receipt carries no interviewer (contract 16, still)
    with _step(j, "step 5 is two screens since keel-web 113 hid the word -- *Offer a pilot?* 1 of 2 and the lock "
                  f"*{vs_screens.L1_TITLE_191}* 2 of 2 (alone, no counter, in the problem study): the problem as typed, "
                  "the plan's rows, the one sentence, *Save and write the questions* with no price on its own AI, no "
                  "Back, {expectedRevision} alone; the receipt carries no interviewer (keel-web 191 FR-1; spec 154)",
               party="founder") as h:
        l1 = drawn.get("l1") or {}
        sent = l1.get("sent") if isinstance(l1.get("sent"), dict) else {}
        counters = before_counters(j.scope)
        h.record_assert({"counters": counters, **_lock_191_want(own_ai=True), "receipt.interviewer": None},
                        {**l1, "counters": drawn["counters"], "receipt": j.receipt})
        assert drawn["counters"] == counters, drawn
        _lock_191_faults(l1, own_ai=True)
        assert sorted(sent) == ["expectedRevision"], sent
        assert "interviewer" not in j.receipt, j.receipt


def _lock_lands(j: Journey) -> None:
    deadline = time.monotonic() + 120 * j.patience
    state = None
    while time.monotonic() < deadline:
        state = (j.get(j.project("/overview")) or {}).get("questionsState")
        if state == "FAILED" and _retried(j, "the questionnaire", "questionsState FAILED after the lock",
                                          j.project("/questionnaire/retry")):
            deadline = time.monotonic() + 120 * j.patience
            continue
        if state in ("READY", "FAILED"):
            break
        time.sleep(0.5)
    if state == "FAILED":
        # runs/DRIFT.md #81, closed by keel-cloud 091 FR-B (FAILED is believed over a fresh project): spec 041 read
        # again once before believing a FAILED. Spec 042 keeps no re-read -- a FAILED now fails the journey, and the
        # step says #81 may have come back if the job itself landed.
        interactions = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
        landed = [i.get("status") for i in interactions if i.get("screen") == "RESPONDENT_QUESTIONS"]
        with _step(j, f"{j.entry.id}: the overview read the questions FAILED -- DRIFT #81 is closed by keel-cloud "
                      "091, so this is a failure, not a race to step round", party="stack") as h:
            h.record_assert({"questionsState": "READY"}, {"questionsState": state, "jobs": landed})
            raise AssertionError(f"questionsState FAILED after the lock (RESPONDENT_QUESTIONS jobs: {landed}); "
                                 "DRIFT #81 came back if every job is APPLIED")
    # spec 071 (keel-cloud 133 T010): none on money alone -- since keel-cloud 239 FR-1 (spec 148 FR-3) part 3's, where
    # its Existing sacrifice item wants the writer's clause
    owed = vs.respondent_jobs(j.entry)
    jobs = len(owed)
    which = "part 1, the gate's clause" if owed and owed[0][0] == 1 else \
        "part 3, the Existing sacrifice item's clause on a study with no part 1 (keel-cloud 239 FR-1)"
    with _step(j, f"the lock started {'ONE' if jobs else 'NO'} RESPONDENT_QUESTIONS job"
                  + (f" -- {which} -- and no other (keel-cloud 091, contract 14: "
                     "LockReceipt.questions.interactionIds is exactly 1)" if jobs else
                     " -- money alone serves no gate and its parts are code's (keel-cloud 133 T010); the receipt's "
                     "interactionIds is empty (contract 39, keel-cloud 134: minItems 0) and the study goes on")) as h:
        # spec 072 FR-4 (contract 39): `questions.interactionIds` is required and holds 0 or 1 ids -- empty on money
        # alone, where the lock starts no model job; nothing waits on a job the receipt does not name
        questions = j.receipt.get("questions")
        assert isinstance(questions, dict) and isinstance(questions.get("interactionIds"), list), j.receipt
        ids = list(questions["interactionIds"])
        interactions = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
        respondent = [i for i in interactions if i.get("screen") == "RESPONDENT_QUESTIONS"]
        h.record_assert({"interactionIds": jobs, "RESPONDENT_QUESTIONS jobs": jobs, "status": "APPLIED"},
                        {"receipt": j.receipt, "jobs": [{k: i.get(k) for k in ("interaction_id", "status", "job")}
                                                         for i in respondent]})
        assert len(ids) == jobs, j.receipt
        retried = any(f.get("what") == "the questionnaire" for f in getattr(j, "findings", None) or [])
        if retried and len(respondent) > 1:
            # spec 062 follow-up (2026-10-22): on the back-test a questionnaire Keel's AI failed was retried the way the
            # founder's screen retries it (`_lock_lands`), so the project holds the refused job and the retried one;
            # the receipt's is among them and the last one landed -- recorded above, the retry is a finding already
            assert ids[0] in [i.get("interaction_id") for i in respondent], (ids, respondent)
            assert any(i.get("status") == "APPLIED" for i in respondent), respondent
        else:
            assert [i.get("interaction_id") for i in respondent] == ids, (ids, respondent)
            assert not jobs or respondent[0].get("status") == "APPLIED", respondent[0]
    if "COMMERCIAL" in vs.scope_vectors(j.entry):
        sacrifice_note_finding(j)                 # spec 148 FR-3 (keel-cloud 239): the Check's note, named
    with _step(j, "the study is version 1, the three parts' questions are written, READY, and the lock "
                  "holds every saved list and its picked index (D7)") as h:
        plan = j.get(j.project("/plan")) or {}
        lists = plan.get("lists") or {}
        want = {key: vs.saved_list(j.entry, key) for v in vs.scope_vectors(j.entry) for key in vs.founder_keys(j.entry, v)
                if vs.is_list(key) and not j.entry.unsure(key)}
        have = {key: {"items": [{k: i.get(k) for k in ("code", "label", "asked") if i.get(k) is not None}
                                for i in (lists.get(key) or {}).get("items") or []],
                      "pickedIndex": (lists.get(key) or {}).get("pickedIndex"),
                      "phrase": (lists.get(key) or {}).get("phrase")} for key in want}
        h.record_assert({"locked": True, "version": 1, "questionsState": "READY",
                         "lists": want if j.strict else sorted(want)},
                        {"locked": plan.get("locked"), "version": plan.get("version"),
                         "questionsState": state, "lists": lists})
        assert plan.get("locked") is True and plan.get("version") == 1, plan
        assert state == "READY", (state, plan.get("questions"))
        assert set(want) <= set(lists), (sorted(want), sorted(lists))
        if j.strict:
            assert have == want, json.dumps({"lock": have, "corpus": want}, indent=2)


# -------------------------------------------------------------------------------- leg 5: invite

def leg_invite(j: Journey) -> None:
    """One link per corpus person, in corpus order, through keel-web 068's Interviews section (spec 043's second
    commit; the People page and its two popups are gone): Sent, W1 the walkthrough the first time this account
    arrives, then each kind's *Send the questions* / *Send more* -- Text, *People I know by name* (keel-web 130; *Someone
    I know* before), the person's name, *Make
    their link* -- for the specialist and, on a B2B entry, the decision-maker (one `POST invitations/batch` for both,
    068 call 11). The register is then held to the wire: newest link first, one row a person, Text, not opened.

    Spec 101 FR-2: the people are the study's (`vs.study_people`) -- on money alone on a B2B entry the decision-makers
    alone, the register serving their kind only (keel-cloud 133); the people left out are recorded as not on this study
    (`not_on_this_study`), and a person whose kind the register does not serve is a named fault, never a KeyError."""
    register = j.get(j.project("/invitations")) or {}
    labels = {k.get("respondentType"): k.get("label") for k in register.get("kinds") or []}
    sending = not_on_this_study(j, labels)
    persona = j.get(j.project("/persona")) or {}
    primary = next((t for t in persona.get("respondentTypes") or [] if not t.get("commercialLink")), {})
    sent = iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    if getattr(j, "camera", None) is not None:
        sent.camera = j.camera.founder
    me_before = j.get("/v2/me") or {}
    # spec 059: the guide journey holds keel-web 088's Interviews sheet up at its first open and judges it (G13)
    walked = interviews_sheet(j, sent) if j.teach is not None else sent.land(j.project_id)
    # spec 150 (keel-web 185 FR-1): Interviews is Sent alone -- one row in the side nav, current inside the section, no
    # sub-rows (068's group of three: Sent, Contacts, Keel-managed), and Sent's kicker says Interviews
    with _step(j, "Interviews (keel-web 068 FR-002 / FR-003; keel-web 185 FR-1): the side nav's one Interviews row, "
                  "current on Sent, no sub-rows, the kicker Interviews; the walkthrough played exactly when the account "
                  "had never seen it, and Got it stamped it", party="founder") as h:
        nav = sent.nav()
        kicker = sent.kicker()
        me_after = j.get("/v2/me") or {}
        h.record_assert({"row": iv_screens.NAV_INTERVIEWS, "subs": [], "current": [iv_screens.NAV_INTERVIEWS],
                         "kicker": iv_screens.SENT_KICKER, "walkthrough": me_before.get("walkthroughSeenAt") is None},
                        {"nav": nav, "kicker": kicker, "walkthrough": walked,
                         "seen before": me_before.get("walkthroughSeenAt"),
                         "seen after": me_after.get("walkthroughSeenAt")})
        assert nav["row"] == iv_screens.NAV_INTERVIEWS and (nav["href"] or "").endswith(
            f"/p/{j.project_id}/interviews/sent"), nav
        assert nav["subs"] == [] and nav["current"] == [iv_screens.NAV_INTERVIEWS], nav
        assert kicker == iv_screens.SENT_KICKER, kicker
        assert (walked is not None) == (me_before.get("walkthroughSeenAt") is None), (walked, me_before)
        if walked is not None:
            assert walked["title"] == iv_screens.WALKTHROUGH_TITLE and walked["patch"]["status"] == 200, walked
        assert me_after.get("walkthroughSeenAt"), me_after
    for person in sending:
        kind = link_kind(person)
        made = sent.send_someone(j.project_id, labels[kind], person.person)
        link = ((made["batch"] or {}).get("links") or [{}])[0]
        with _step(j, f"{person.person}: one link on the {kind} kind, handed back once and drawn as it came -- Someone I "
                      "know is the name alone, no about sent (keel-web 127 FR-1)", party="founder") as h:
            h.record_assert({"status": 201, "format": "TEXT", "drawn": link.get("url"), "personName": person.person,
                             "about boxes": 0, "people sent": [{"personName": person.person}]},
                            {"status": made["status"], "format": (made["batch"] or {}).get("format"),
                             "drawn": made["url"], "link": link, "formats": made["formats"],
                             "about boxes": made.get("about_boxes"), "sent": made.get("sent")})
            assert made["status"] == 201 and (made["batch"] or {}).get("format") == "TEXT", made
            assert name_alone_faults(made, person.person) == [], name_alone_faults(made, person.person)
            assert made["url"] == link.get("url") and link.get("personName") == person.person, made
            # keel-web 069: *Text only*; on their own AI the other two greyed *needs Keel's credits*
            assert made["formats"].get(iv_screens.TEXT_ONLY, {}).get("checked") is True, made["formats"]
            if not getattr(j, "keels_door", False):  # spec 062: on Keel's door the other two are offered, and not picked
                assert all(f["disabled"] and f["word"] == iv_screens.FORMAT_NEEDS_CREDITS
                           for name, f in made["formats"].items()
                           if name not in (iv_screens.TEXT_ONLY, "_on_card")), made["formats"]   # 187's line under the rows
        j.links[person.person] = made["url"]
        j.tokens[person.person] = made["url"].rstrip("/").rsplit("/", 1)[-1]
    with _step(j, "every corpus person has a link of their own; the Sent register draws one row a person, newest "
                  "link first, as the wire lists them", party="founder") as h:
        wire = (j.get(j.project("/invitations")) or {}).get("invitations") or []
        drawn = sent.register()
        h.record_assert({"links": len(j.people), "order": [p.person for p in j.people][::-1]},
                        {"links": len(set(j.tokens.values())), "wire": [r.get("personName") for r in wire],
                         "drawn": drawn})
        assert len(set(j.tokens.values())) == len(j.people), j.tokens
        assert [r.get("personName") for r in wire] == [p.person for p in j.people][::-1], wire
        assert [r.get("Who") for r in drawn] == [r.get("personName") for r in wire], drawn
        # keel-web 156: *Text* -> *Read and tap*; keel-web 253 (spec 159 FR-4): -> *Keel's voice*
        assert {r.get("Format") for r in drawn} == {iv_screens.TEXT_ONLY}, drawn
        assert all((r.get("Status") or "").startswith(iv_screens.REGISTER_STATUS["SENT"]) for r in drawn), drawn
    if j.teach is not None:
        # spec 059: Sent's order and the role counts (G15, G17), the links table (G16), Sent's pill (G14)
        sent_reading(j, "after the links", sent)
        links_reading(j, "after the links", sent)
        sent_pill(j)
    # keel-web 077 (spec 052 FR-7): before anyone finishes, the report is the too-few state (the pilot tile *None yet*).
    j.standings = j.get(j.project("/standings")) or {}
    if j.scope == "ALL":            # spec 071: a scoped study's Overview is `evals/scope_journey.py`'s to read
        report_sheet(j)
        _too_few(j, "before anyone answered")


def link_kind(person) -> str:
    """The register's kind a person is sent on: the decision-maker's (COMMERCIAL_B2B) or the person's own (PRIMARY)."""
    return vs.LINK_B2B if person.link == vs.LINK_B2B else vs.LINK_PRIMARY


def people_to_send(people: list, kinds) -> tuple[list, list]:
    """Spec 101 FR-2: `people` split by whether the register serves their kind (`kinds`: the register's `kinds[]`
    respondent types, or a `{type: label}`) -- (sent, unserved), each in the order given."""
    served = set(kinds)
    sent = [p for p in people if link_kind(p) in served]
    return sent, [p for p in people if link_kind(p) not in served]


def not_on_this_study(j: Journey, labels: dict) -> list:
    """Spec 101 FR-2: the people `leg_invite` sends. Where the study leaves the entry's people out on money alone (a B2B
    entry: the decision-maker's link only, keel-cloud 133) one step records them as not on this study, beside the
    register's kinds; a person of the study whose kind the register does not serve fails that step by name. The
    problem and solution studies (spec 082) record nothing new. Spec 106 FR-2: a study walked with a cap (`PEOPLE=`)
    records the people past it the same way, by name."""
    left, why = vs.not_on_study(j.entry)
    sending, unserved = people_to_send(j.people, labels)
    if not unserved and not (left and vs.scope_of(j.entry) in vs.DECIDERS_ONLY_SCOPES) and not vs.capped(j.entry):
        return sending
    with _step(j, f"{len(left)} of the entry's people not on this study ({why or 'the study sends everyone'}); the "
                  f"study's {len(j.people)} sent on the kinds the register serves", party="founder") as h:
        h.record_assert({"not on this study": left, "kinds": sorted({link_kind(p) for p in j.people}), "unserved": []},
                        {"not on this study": left, "register kinds": sorted(labels),
                         "unserved": [{"person": p.person, "kind": link_kind(p)} for p in unserved]})
        assert not unserved, (f"the register serves {sorted(labels)}; no kind for "
                              f"{[(p.person, link_kind(p)) for p in unserved]}")
    return sending


# ----------------------------------------------------------------------------- leg 6: interview

def leg_interview(j: Journey) -> None:
    """Each person on their own link, in their own browser context with no founder session, through
    keel-web 064's screens: the decision-maker's idea screen first, the gate and its one chip, every item
    as served -- its kicker, its stem, its options, its ONE escape drawn last (none on Commitment) --
    Importance's two picks, the fixed answers, "nothing" typed as 0. The screens are held to the wire on
    every journey; the body the page POSTs is held to the corpus person's own answers, by item and by
    option id. The founder has their AI read after each person, so the scripted readings land on the
    corpus's own people in order."""
    for i, person in enumerate(j.people):
        _answer_one(j, person, j.tokens[person.person])
        _read(j, person)
        if i == 3 and j.scope == "ALL":
            _too_few_answered(j, 4)
    _themes_on_return(j)


def _themes(j: Journey) -> list[dict]:
    interactions = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
    return [i for i in interactions if i.get("screen") == "THEMES"]


#: An interaction still to land (keel-cloud `InteractionStatus`): the THEMES job is not done while one is open.
OPEN_STATUSES = {"PENDING", "CLAIMED", "RUNNING", "QUEUED", "DRAFT", "NEEDS_INPUT"}


def _themes_on_return(j: Journey, *, timeout_s: float = 90) -> None:
    """keel-cloud 104 (FR-4, `ThemesOnReturn`): the insights go stale on each new response and are regrouped when the
    founder comes back -- the founder's own read of the project (`GET overview` on their session) starts at most one
    THEMES job a failing dimension with follow-up answers, and each lands (a lost race retried, as the brief's was).
    The step waits until no THEMES is open and every served insight with answers carries themes or the raw fallback,
    and records what it saw; what the Insights view must say is `report_insights`'s (spec 052)."""
    with _step(j, "the insights wait for the founder (keel-cloud 104): the founder opens the project (GET overview), "
                  "at most one THEMES job a failing dimension is started, and every one lands",
               party="founder") as h:
        before = _themes(j)
        j.get(j.project("/overview"))
        deadline = time.monotonic() + timeout_s * j.patience
        standings: dict = {}
        while True:
            after = _themes(j)
            standings = j.get(j.project("/standings")) or {}
            # keel-cloud 119 (FR-4): every insight GROUPED or RAW -- GROUPING is still being grouped
            settled = all(i.get("state") in ("GROUPED", "RAW") for i in standings.get("insights") or [])
            if (settled and not any(t.get("status") in OPEN_STATUSES for t in after)) or time.monotonic() > deadline:
                break
            time.sleep(1)
        failing = report_marks.failing_dimensions(standings)
        # spec 071: keel-cloud 118 (spec 064 F-13) groups a held line's dissent box too -- S-016's money lines all hold
        # and two carry dissent boxes, and one regrouped on the return -- so the bound is one a box the view serves
        due = sorted(set(failing) | {i.get("dimension") for i in standings.get("insights") or []})
        seen = {t.get("interaction_id") for t in before}
        opened = [t for t in after if t.get("interaction_id") not in seen and t.get("status") != "STATE_CONFLICT"]
        h.record_assert({"THEMES on this return": f"at most one a failing dimension or a box ({len(failing)} failing, "
                                                  f"{len(due)} due)", "open": 0},
                        {"before": [(t.get("status"), t.get("interaction_id")) for t in before],
                         "after": [(t.get("status"), t.get("interaction_id")) for t in after],
                         "insights": [{k: i.get(k) for k in ("dimension", "answered", "state", "raw")}
                                      | {"themes": len(i.get("themes") or [])}
                                      for i in standings.get("insights") or []]})
        assert not any(t.get("status") in OPEN_STATUSES for t in after), after
        assert len(opened) <= len(due), (opened, failing, due)
        bad = [t for t in after if t.get("status") in TERMINAL_BAD and t.get("status") != "STATE_CONFLICT"]
        if bad and getattr(j, "retries", 0):
            # spec 062: on the back-test an insight Keel's AI could not group is a finding, recorded, not the end
            j.findings.extend({"what": "THEMES", "refused": f"{t.get('status')}: {t.get('diagnostic')}"} for t in bad)
            bad = []
        assert not bad, bad


def _deciding_now(j: Journey) -> list[str]:
    """The called stages' deciding lines of the standings as they stand (keel-cloud 118 `FollowUpComposer.deciding`),
    read off the wire; none where no project is read (a stub)."""
    if not hasattr(j, "get") or not hasattr(j, "project"):
        return []
    return fake.deciding_lines(j.get(j.project("/standings")) or {})


def _failing_now(j: Journey) -> set:
    """Spec 118 (keel-cloud 183 FR-1, `FollowUpComposer.failing`): the lines failing in the standings as they stand --
    NOT_HOLDING_UP or PEOPLE_DISAGREE -- read off the wire; none where no project is read (a stub)."""
    if not hasattr(j, "get") or not hasattr(j, "project"):
        return set()
    out = set()
    for vector in (j.get(j.project("/standings")) or {}).get("vectors") or []:
        for d in vector.get("dimensions") or []:
            if d.get("status") in ("NOT_HOLDING_UP", "PEOPLE_DISAGREE"):
                out.add(d.get("dimension"))
    return out


def _whys_now(j: Journey) -> dict:
    """Spec 118 (keel-cloud 183 FR-1, `FollowUpComposer.whys`): the whys stored so far, per rung -- the follow-ups the
    people walked before typed (a skip, and a question owed and never shown, give none)."""
    out: dict = {}
    for record in (getattr(j, "follow_ups", None) or {}).values():
        for screen in (record or {}).get("screens") or []:
            if screen.get("did") == "typed" and screen.get("rung"):
                out[screen["rung"]] = out.get(screen["rung"], 0) + 1
    return out


def _served_line(j: Journey) -> int | None:
    """Spec 067 FR-4 (keel-cloud 117 FR-3, 128 FR-16): on a back-test, Current solution's line on the founder's saved
    list as the cloud stores it (`GET calibration/PROBLEM`, `answer.list.line`) -- the bar the ladder counts against
    with, Keel's own draft's, never the entry's codes (Pairio: *Found it, logged a line or two* sat below the served
    line and was counted against). Read once; None on a golden walk, where the line is D4's 2 and the entry's own."""
    if j.strict:
        return None
    if "current_line" not in j.screens:
        line = None
        try:
            view = j.get(j.project("/calibration/PROBLEM")) or {}
            for q in view.get("questions") or []:
                if q.get("dimension") == "problem.current_solution_satisfaction":
                    line = served_line(((q.get("answer") or {}).get("list")) or {})
        except Exception:  # noqa: BLE001 - a read that fails leaves the registry's line, named below
            line = None
        j.screens["current_line"] = line
        j.findings.append({"what": f"Current solution's served line is {line if line is not None else 'not read'}; "
                                   "the follow-up walk counts against with it (spec 067 FR-4)"})
    return j.screens.get("current_line")


def served_line(saved: dict | None) -> int | None:
    """Spec 141 FR-6 (keel-cloud 226 FR-3, contract 61): Current solution's line on a saved list -- `line` (how many
    outcomes sit above it), and `lineAfter` beside it (the index, 0 to 3, of the rung the founder's line follows: `line`
    - 1). Read from `line` where served, else from `lineAfter` (+ 1); None with neither. The walk never sends
    `lineAfter` (the line stays where the draft drew it), so the two agree; where they do not, `line` is read as before
    and `line_after_faults` names it."""
    saved = saved or {}
    line, after = saved.get("line"), saved.get("lineAfter")
    if isinstance(line, int):
        return line
    return after + 1 if isinstance(after, int) else None


def line_after_faults(saved: dict | None) -> list:
    """Spec 141 FR-6 (keel-cloud 226): `lineAfter` served beside `line` is `line` - 1 -- else a fault naming both."""
    saved = saved or {}
    line, after = saved.get("line"), saved.get("lineAfter")
    if isinstance(line, int) and isinstance(after, int) and after != line - 1:
        return [{"line": line, "lineAfter": after, "want lineAfter": line - 1}]
    return []


def _moved_line(j: Journey, person, own_rung: str | None, walked: dict, served_rung: str | None) -> dict | None:
    """Spec 068 FR-3 (keel-cloud 129 FR-12): what became of the line of one of the people a revision-16 back-test entry
    names under *Changed:* (their Commitment `yes_after_trying` is `yes_start` now) -- a finding, never a stop. A line
    the r15 walk owed on Commitment (the second yes) has Commitment's rung: not typed unless the served follow-up is
    Commitment's, which a `yes_start` is never owed; a line the r15 walk owed elsewhere is typed where it was, named."""
    if j.strict or person.person not in getattr(j.entry, "commitment_moved", ()):
        return None
    mine = next((p for p in j.entry.people() if p.person == person.person), None)
    if not getattr(mine, "follow_up", None):
        return None
    if own_rung == vs.COMMITMENT_KEY and not _typed(walked):
        # (a skip on another rung is already 067 FR-3's finding; this one names the revision and an unasked line too)
        return {"what": f"{person.person}: their line was written for the second yes on Commitment, whose pick is "
                        f"yes_start at revision 16 (keel-cloud 129 FR-12); "
                        + (f"the server asked {served_rung}, so " if served_rung else "no follow-up was asked, so ")
                        + "it was not typed, on any rung (spec 068 FR-3)", "served": {"rung": served_rung}}
    if _typed(walked) and served_rung and served_rung != vs.COMMITMENT_KEY:
        return {"what": f"{person.person}: Commitment moved to yes_start at revision 16; their line, owed first on "
                        f"{served_rung} by the r15 walk too, was typed there (spec 068 FR-3)",
                "served": {"rung": served_rung}}
    return None


def _typed(walked: dict) -> bool:
    """Whether the walk typed the person's line on a follow-up screen (`Interview._follow_up_screen`'s `did`)."""
    return any(f.get("did") == "typed" for f in walked.get("follow_ups") or [])


def _served_options(j: Journey, person, items: dict):
    """Spec 064 FR-7: a corpus *yes, after trying it first* the script put on *probably not* (no smaller step on the
    founder's list, so keel-cloud 118 serves no conditional yes) goes back to the conditional option where the
    interview serves one (`conditional: true`, a model-drafted smaller step on Keel's AI); every remap left standing is
    a finding, named with what was served."""
    import dataclasses                                                 # noqa: PLC0415
    if not getattr(person, "remapped", ()):
        return person
    item = items.get("commercial.commitment") or {}
    conditional = any(o.get("conditional") for o in item.get("options") or [])
    if conditional:
        picks = [dataclasses.replace(p, codes=[vs.CONDITIONAL_YES]) if p.dimension == "commercial.commitment"
                 and p.codes == [vs.NOT_SERVED_YES] else p for p in person.picks]
        return dataclasses.replace(person, picks=picks, remapped=())
    j.findings.append({"what": f"{person.person}: Commitment's corpus pick yes_after_trying has no served option "
                               "(keel-cloud 118: no smaller step on the founder's list); sent as probably_not",
                       "served": [o.get("label") for o in item.get("options") or []]})
    return person


def _answer_one(j: Journey, person, token: str) -> None:
    stranger = j.browser.new_context()
    try:
        interview = stranger.request.get(f"{j.cloud_base}/v2/i/{token}/interview",
                                         timeout=20_000).json()
        j.interviews[person.person] = interview
        items = {i.get("dimension"): i for part in interview.get("parts") or []
                 for i in part.get("items") or []}
        unwalked = vs.not_walked_off_the_gate(person, interview)
        if unwalked:
            # spec 102 FR-2 / FR-4 (keel-cloud 133 FR-4): money alone serves no gate -- a gate No in the file has no money
            # answers to send, and a person outside the segment on a link that serves no screener (spec 100: keel-cloud
            # 166 serves one wherever the people carry a condition) cannot be asked it; not walked, and named in one
            # finding, never passed over in silence
            j.findings.append({"what": unwalked, "person": person.person,
                               "served": {"kind": interview.get("kind"), "gate": interview.get("gate"),
                                          "condition": interview.get("condition")}})
            return
        # spec 100 (keel-cloud 166, keel-web 145): the screener wherever the link serves it -- the gate's chip, or the
        # money link's own `condition` (FULL, no gate), where an outside person is walked to the exit
        if not getattr(person, "in_segment", True) and not vs_screens.screener_of(interview) \
                and not j.strict:
            # spec 067 FR-6 (corpus revision 15): the entry answers the segment's chip NO, but the page serves no chip
            # (the model wrote no condition for the gate) -- the person is walked as the page can ask them, and named
            # spec 069 FR-1 (keel-cloud 130 FR-8): X12 draws a condition past the repair turn where the founder's
            # people are qualified -- named, so the finding says what the chip would have asked
            drawn = vs.drawn_condition(j.founder.context_fields.get("segment"))
            j.findings.append({"what": f"{person.person}: the entry answers the segment's condition NO, but the page "
                                       "served no segment chip; walked inside, on their recorded answers"
                                       + (f" (keel-cloud 130's X12 would draw '{drawn}' from the founder's people)"
                                          if drawn else ""),
                               "served": {"gate": interview.get("gate")}})
            person = vs.inside_inputs(j.entry, person.person)
        # spec 112's addendum (keel-cloud 172): Current solution's escape is the served item's -- the walk sends the code
        # served (keel-cloud refuses the other way out), and each re-expression is named; spec 115 FR-0 (keel-cloud 174):
        # Purchase friction's the same way
        person, sent_as = vs.served_escape_picks(person, items)
        # spec 130 (keel-cloud 199 FR-4): the fixed three where the founder's time was not sure, the band read back
        person, friction_as = vs.served_friction_picks(j.entry, person, items)
        for note in friction_as:
            j.findings.append({"what": note, "person": person.person,
                               "served": [o.get("optionId") for o in (items.get(vs.PURCHASE_FRICTION_KEY) or {})
                                          .get("options") or []]})
        # spec 179 FR-2 (keel-cloud 296 FR-2): the one fee's item takes one pick -- a recorded two-step pick read as
        # the fee it implies, named
        person, price_as = vs.served_price_pick(j.entry, person, items)
        for note in price_as:
            j.findings.append({"what": note, "person": person.person,
                               "served": [o.get("optionId") for o in (items.get("commercial.price") or {})
                                          .get("options") or []]})
        for note in sent_as:
            key = vs.PURCHASE_FRICTION_KEY if note.startswith(f"{person.person}: Purchase friction") \
                else vs.CURRENT_SOLUTION_KEY
            j.findings.append({"what": note, "person": person.person, "served": (items.get(key) or {}).get("escape")})
        kind = "COMMERCIAL_LINK" if person.link == vs.LINK_B2B else "FULL"
        with _step(j, f"{person.person}: the {kind} interview carries every item this person "
                      "answers, and every option they pick", party="participant") as h:
            missing = [p.dimension for p in person.picks if p.dimension not in items]
            unoffered = []
            for pick in person.picks:
                item = items.get(pick.dimension) or {}
                offered = {o.get("optionId") for o in item.get("options") or []}
                offered |= {o.get("optionId") for o in (item.get("plan") or {}).get("options") or []}
                unoffered += [(pick.dimension, code) for code in pick.codes
                              if vs.option_id(token, pick.dimension, code) not in offered]
                box = item.get("valueBox") or {}
                chips = {(item.get("escape") or {}).get("code"), (box.get("nothing") or {}).get("code")}
                chips |= {c.get("code") for c in box.get("chips") or []}
                if pick.chip and pick.chip not in chips:
                    unoffered.append((pick.dimension, pick.chip))
            h.record_assert({"kind": kind, "missing": [], "unoffered": []},
                            {"kind": interview.get("kind"), "missing": missing,
                             "unoffered": unoffered, "items": sorted(items)})
            assert interview.get("kind") == kind, interview.get("kind")
            assert not missing, missing
            if j.strict:
                assert not unoffered, unoffered
        person = _served_options(j, person, items)
        for note in getattr(person, "notes", ()) or ():
            # spec 089 FR-2: what the walk sends other than the file records (spec 090 FR-3: a recorded Frequency 0 sent
            # as 1, keel-cloud 158) -- named for this person, never silent
            j.findings.append({"what": note, "person": person.person})
        recall = ((items.get("commercial.existing_sacrifice") or {}).get("costTotal") or {}).get("recallPeriod")
        expected = person.response(token, recall)
        if unoffered:
            expected = _without_the_unoffered(j, person, expected, items, token)
        by_item = {a["itemId"]: a for a in expected.get("answers") or []}
        # spec 051 FR-5: one person a scenario speaks the story through the box (the text page's seam), one under a
        # refused microphone; everyone else's page runs with no seam at all -- and on the remote profile no page does
        speak = _speak_for(j, person)
        if speak:
            # spec 075 FR-5 (keel-web 126 FR-4): a take's permission sheet held until the walk grants it (*asking*)
            stranger.add_init_script(ivs.text_seam(refused=speak == "refused", held=speak in ("quiet", "done")))
        # spec 064 FR-7 (keel-cloud 118 FR-4): the deciding lines of the standings this person answers into are walked
        # first -- read off the served standings (`interviewer_fake.deciding_lines`), never recounted here. Spec 075
        # (keel-cloud 142, keel-web 124): every follow-up the page asks, in the order asked -- each right after the
        # item it hangs on, at most two, the end's only for a rung still owed, every one under *One more thing* --
        # and on each the line the person types for that rung (`vs.follow_up_line`), None a skip
        inside = getattr(person, "in_segment", True)
        # spec 076 FR-5 (keel-web 127 FR-3): a story chip ends the interview at the gate -- no item, no follow-up route.
        # Spec 102 FR-2 (keel-cloud 133 FR-4): off the gate (money alone) there is no No and no chip -- every inside
        # person walked meets the items and their follow-ups, as on the decision-maker's link
        walks_rungs = person.link == vs.LINK_B2B or bool(inside and (not getattr(person, "gate", True) or (
            person.recency and not getattr(person, "ends_on_chip", False))))
        deciding = _deciding_now(j) if walks_rungs else []
        # spec 075 (judgement call): one person a golden journey has their call after their rung's item held past the
        # beat, so the end's follow-up is met too
        late = [a["on"] for a in vs.follow_up_plan(j.entry, person.picks, person.link, interview, token,
                                                   first=deciding, line=_served_line(j))[:1]
                if a.get("on")] if walks_rungs and j.strict and person.person in vs.LATE_FOLLOW_UPS.get(
                    j.entry.id, ()) else []
        # spec 118 (keel-cloud 183): the failing line with the fewest whys so far goes first
        plan = vs.follow_up_plan(j.entry, person.picks, person.link, interview, token, first=deciding,
                                 line=_served_line(j), late=late, failing=_failing_now(j) if walks_rungs else (),
                                 whys=_whys_now(j)) if walks_rungs else []
        for asked in plan:
            asked["deciding"] = deciding
        # spec 067 FR-3 (keel-cloud 128 FR-14): a line the entry wrote for one rung is typed on that rung alone -- the
        # walk is handed the person's own rung, so the page types it only where the server asks that rung
        own_rung = getattr(person, "follow_up_dimension", None)

        def line_for(rung: str, _person=person) -> str | None:
            return vs.follow_up_line(j.entry, _person, {"dimension": rung})
        page = stranger.new_page()
        screens = vs_screens.Interview(page, j.recorder)
        if getattr(j, "camera", None) is not None:
            screens.camera = j.camera.respondent(person, page)
        screens.open(j.links[person.person])
        walked = screens.walk(person, interview, by_item, lines=line_for, speak=speak,
                              follow_up_rung=own_rung if own_rung and not j.strict else None, late=late)
        j.walked[person.person] = walked
        served = [f.get("rung") for f in walked.get("follow_ups") or []]
        served_rung = served[0] if served else None
        if served != [a["dimension"] for a in plan] and not j.strict:
            # a back-test (19-veles, Connor Walsh): the server's rungs are not the harness's ladder's -- the harness's own
            # ordering (the saved list's item 0 as the founder's own, the registry order) is the approximation, the
            # server's composer the rule; the walk went on with the served rungs, the person's own words typed where
            # they were written for, and the disagreement is named for the judge
            j.findings.append({"what": f"{person.person}: the harness owed follow-ups on "
                                       f"{[a['dimension'] for a in plan]} and the server asked {served} (the harness's "
                                       "rung order, not the server's); walked on the served rungs",
                               "served": {"harness": plan, "server": [
                                   {k: (f.get("route") or {}).get("body", {}).get(k) for k in ("dimension", "text", "spoken")}
                                   for f in walked.get("follow_ups") or []]}})
            plan = [{"dimension": f.get("rung"), "text": ((f.get("route") or {}).get("body") or {}).get("text"),
                     "spoken": ((f.get("route") or {}).get("body") or {}).get("spoken"), "also": None, "on": f.get("on"),
                     "deciding": deciding} for f in walked.get("follow_ups") or []]
        if own_rung and not j.strict and served and own_rung not in served:
            # spec 067 FR-3: the server asked other rungs than the one this person's line was written for -- skipped
            j.findings.append({"what": f"{person.person}: their follow-up line was written for {own_rung}; the server "
                                       f"asked {served}, so they skipped it (spec 067 FR-3)"})
        moved = _moved_line(j, person, own_rung, walked, served_rung)
        if moved:
            j.findings.append(moved)
        _hold_the_screens(j, person, interview, walked)
        _hold_the_consent(j, person, walked)
        _hold_the_thanks(j, person, interview, walked)
        if speak:
            expected = _hold_the_box(j, person, interview, walked, expected, speak)
        _hold_the_follow_up(j, person, interview, walked, plan, line_for, asked=walks_rungs)
        for u in walked.get("unanswered") or []:
            # the walk took the escape on an item the file left unanswered (13-aircaps, Naomi Adler on Ability to pay):
            # the wire carries that escape, so the expected body does too; the gap is already a finding
            if u.get("itemId") and u.get("code") and not any(a.get("itemId") == u["itemId"] for a in expected.get("answers") or []):
                expected = {**expected, "answers": list(expected.get("answers") or []) + [{"itemId": u["itemId"], "chip": u["code"]}]}
        for c in walked.get("closed_price") or []:
            # keel-web 106 FR-9 (keel-cloud 128 FR-21): a closed up-front-then price sends one option or one chip; the
            # file's plan pick, where it has one, is dropped and named (21-codyco, Hannes Moser)
            answers = list(expected.get("answers") or [])
            for n, a in enumerate(answers):
                if a.get("itemId") == c.get("itemId") and len(a.get("optionIds") or []) == 2:
                    answers[n] = {"itemId": a["itemId"], "optionIds": [a["optionIds"][0]]}
                    j.findings.append({"what": f"{person.person}: {c.get('dimension')} closed on \"I wouldn't pay for this\"; "
                                               "the file's plan pick was not sent (no plan screen, keel-web 106 FR-9)",
                                       "served": c})
            expected = {**expected, "answers": answers}
        with _step(j, f"{person.person}: the page sent exactly this person's answers",
                   party="participant") as h:
            sent = walked["body"] or {}
            h.record_assert(expected, sent)
            assert walked.get("status") in (200, 201), walked.get("status")
            assert _normal_body(sent) == _normal_body(expected), (sent, expected)
            h.capture_text("participant_page", "\n\n".join(walked["seen"]))
        if person.pilot_opt_in:
            if not ((interview.get("done") or {}).get("pilot") or {}).get("label") and not j.strict:
                # spec 067 FR-6 (corpus revision 15: 12-transload's two managers opt in): an opt-in the done screen
                # cannot take is named, never passed over in silence
                j.findings.append({"what": f"{person.person}: the entry opts in to the pilot, but the done screen "
                                           "served no pilot to tick", "served": {"done": interview.get("done")}})
            screens.opt_in_to_pilot(interview)
    finally:
        stranger.close()


#: Why the story's box is typed on the remote profile (amendment 2026-10-17): keel-web reads the speech seam
#: (`window.__keelSpeech`) only in its test build (`import.meta.env.MODE === "test"`), and staging serves the production
#: build -- so `text_seam` would be ignored there and the box would never leave *listening*.
REMOTE_TYPES = ("keel-web reads window.__keelSpeech only in its test build and staging serves the production build, "
                "so the story is typed and the box's T1 -> T4 / T6 (IM26's speak) is skipped on the remote profile")


def _speak_for(j: Journey, person) -> str | None:
    """Spec 051 FR-5's speaker (`vs.STORY_SPOKEN`: "quiet", "done" or "refused") for this person's story, or None:
    nobody else speaks, and on the remote profile nobody does -- the page gets no seam, the story is typed as everyone
    else's is, and `_hold_the_box` is not run (the step says why). Spec 102 FR-3: off the gate (money alone) there is no
    story box to speak into, so nobody speaks."""
    if not getattr(person, "gate", True):
        return None
    speak = vs.STORY_SPOKEN.get(j.entry.id, {}).get(person.person) if person.recency and person.story else None
    if speak and getattr(j.stack, "is_remote", False):
        with _step(j, f"{person.person}: the story's box is typed, not spoken ({speak}) -- {REMOTE_TYPES}",
                   party="participant", kind="note") as h:
            h.record_wire({"profile": getattr(j.stack, "profile", None), "speak": speak},
                          {"skipped": "IM26 speak: the seam, the take, T1 -> T4 / T6", "typed": True})
        return None
    return speak


#: keel-cloud 103 `InterviewComposer.CONSENT_TEXT` (D17, design §9): names travel with the words now. The served line,
#: held to keel-cloud's source by `tests/test_interviewer_marks.py`.
CONSENT_TEXT = ("Keel is storing what you say here and sharing it with the founder who invited you, with your name as "
                "they have it; they may quote your words in their report. There is no way to delete it once you send it.")
#: keel-web 069-075's door line, gone with keel-web 076 FR-5 (`CONSENT_PARTICIPANT_KEEL`).
CONSENT_GONE = "Nothing here asks for your name"


#: keel-cloud `InterviewComposer.done`: the thank-you's default words, the founder's first name after them.
THANKS_DEFAULT = re.compile(r"^Thank you -- your answers have gone to (.+)\.$")


def thanks_faults(interview: dict, walked: dict) -> list:
    """Spec 073 FR-2 (keel-web 113 FR-2): the respondent's last screen with no founder's word -- the served thanks the
    default words (*Thank you -- your answers have gone to {first}.*) and drawn as served, no word served and none
    drawn. A person the gate closed (a No to the occasion, or outside the people the founder described) meets the exit
    screen (*That's it.*), not the thank-you: nothing is owed there."""
    done = interview.get("done") or {}
    faults = []
    if walked.get("done_screen") is False:
        return faults
    if not THANKS_DEFAULT.match(str(done.get("thanks") or "")):
        faults.append({"served thanks": done.get("thanks"), "want": "Thank you -- your answers have gone to {first}."})
    if done.get("word"):
        faults.append({"served word": done.get("word")})
    if walked.get("done") != done.get("thanks"):
        faults.append({"drawn": walked.get("done"), "served": done.get("thanks")})
    if walked.get("word_drawn"):
        faults.append({"word drawn": walked.get("word_drawn")})
    return faults


def _hold_the_thanks(j: Journey, person, interview: dict, walked: dict) -> None:
    faults = thanks_faults(interview, walked)
    with _step(j, f"{person.person}: the last screen is the thank-you's default words, as served -- no founder's word "
                  "(keel-web 113 FR-2 hides *A word from you*)", party="participant",
               kind="assert" if j.strict else "note") as h:
        h.record_assert({"thanks": "Thank you -- your answers have gone to {first}.", "word": None, "faults": []},
                        {"served": (interview.get("done") or {}).get("thanks"), "drawn": walked.get("done"),
                         "word": (interview.get("done") or {}).get("word"), "faults": faults})
        if j.strict:
            assert not faults, faults
    if faults and not j.strict:
        _found(j, f"{person.person}: the thank-you (keel-web 113 FR-2)", faults)


def _hold_the_consent(j: Journey, person, walked: dict) -> None:
    """Spec 051 FR-9 (keel-cloud 103 FR-8, keel-web 076 FR-5), a plain assertion: the intro's consent block is the
    served line -- the name as the founder has it, quotable in their report -- and the old door line is gone."""
    with _step(j, f"{person.person}: the intro's consent says the name travels with the words and may be quoted "
                  "(keel-cloud 103, D17); Nothing here asks for your name is gone", party="participant") as h:
        drawn = (walked.get("consent") or {}).get("text") or ""
        served = (j.interviews.get(person.person) or {}).get("consentText")
        h.record_assert({"served": CONSENT_TEXT, "drawn": CONSENT_TEXT, "gone": CONSENT_GONE},
                        {"served": served, "drawn": drawn})
        assert served == CONSENT_TEXT and " ".join(drawn.split()) == CONSENT_TEXT, (served, drawn)
        assert "with your name as they have it" in drawn and "quote your words in their report" in drawn, drawn
        assert CONSENT_GONE not in " ".join(walked.get("seen") or []), "the old door line is still drawn"


def _hold_the_box(j: Journey, person, interview: dict, walked: dict, expected: dict, how: str) -> dict:
    """Spec 051 FR-5 (keel-web 076 FR-6..FR-8; design §6's frames), on the story's box: T1 idle -- the placeholder,
    the *Speak* pill, nothing asked of the microphone and nothing recorded; T2 listening on the tap -- the card, the
    waveform, the clock *m:ss · up to 1:00*, Cancel and Done, Continue off; T3 *Writing it down…* with *Microphone off*;
    T4 heard -- the fake transcriber's words **appended** to what was typed, the caret at the end, *Heard you.*, the pill
    *Add more*; `transcribe` with `maxSeconds` 60 against the gate's item; the take ended by the 4 s quiet or by Done.
    T6 (refused): the tap asks once, the pill goes, the footer says so, the story is typed. Spec 075 FR-5 (keel-web 126
    FR-4): between the tap and T2 the box is *asking* (the permission sheet held by the seam), and the microphone is
    kept through the take and let go on the done screen. Returns the body the page owes: the story as the box holds
    it."""
    x = walked.get("speak") or {}
    gate_item = (interview.get("gate") or {}).get("itemId")
    with _step(j, f"{person.person}: the story's box -- speak or type (keel-web 076, T1 -> T4" +
               (", T6: the microphone refused" if how == "refused" else f", the take ended by {how}") + ")",
               party="participant") as h:
        t1, before, after = x.get("t1") or {}, x.get("before_pill") or {}, x.get("after_pill") or {}
        record = {"person": person.person, "how": how, "t1": t1, "before_pill": before, "after_pill": after}
        h.record_assert({"t1": {"state": "idle", "pill": ivs.SPEAK_LABEL, "placeholder": ivs.SPEAK_OR_TYPE_PLACEHOLDER},
                         "before the pill": {"acquired": 0, "recordings": 0}}, x)
        assert t1.get("state") == "idle" and t1.get("pill") == ivs.SPEAK_LABEL, t1
        assert t1.get("placeholder") == ivs.SPEAK_OR_TYPE_PLACEHOLDER, t1
        assert before.get("acquired") == 0 and not before.get("starts"), before
        if how == "refused":
            t6 = x.get("t6") or {}
            record.update({"t6": t6, "pill_after": x.get("t6_pill"), "sent": None})
            assert t6.get("state") == "typing-only" and t6.get("footer") == ivs.SPEAK_MIC_OFF, t6
            assert x.get("t6_pill") == 0 and t6.get("placeholder") == ivs.SPEAK_TYPE_PLACEHOLDER, x
            assert after.get("acquired") == 1 and not after.get("starts"), after
            j.speak[person.person] = record
            return expected
        t2, t3, t4 = x.get("t2") or {}, x.get("t3") or {}, x.get("t4") or {}
        heard = [t for t in walked.get("transcribed") or [] if t.get("itemId") == gate_item]
        words = (heard[-1].get("text") or "").strip() if heard else ""
        want = f"{person.story.rstrip()} {words}" if words else person.story
        counts = x.get("counts") or {}
        ended_ms = None
        if how == "quiet":
            ended_ms = round((counts.get("stops") or [0])[-1] - x["quiet_at"]) if counts.get("stops") else None
        record.update({"t2": t2, "t3": t3, "t4": t4, "transcribed": heard, "appended": words, "want": want,
                       "continue_enabled_listening": x.get("continue_enabled_listening"), "counts": counts,
                       "quiet_to_stop_ms": ended_ms, "sent": (walked.get("body") or {}).get("story"),
                       # spec 075 FR-5 (keel-web 126 FR-4): the asking state, and the microphone kept, then let go
                       "asking": x.get("asking"), "asking_counts": x.get("asking_counts"),
                       "continue_enabled_asking": x.get("continue_enabled_asking"),
                       "continue_while_asking": x.get("continue_while_asking"),
                       "released_at_done": x.get("released_at_done")})
        h.record_assert({"t2": {"state": "listening", "card": True, "wave": True, "clock": f"m:ss · up to "
                                                                                       f"{ivs.STORY_CAP}"},
                         "t3": {"state": "writing", "writing": ivs.WRITING_DOWN, "footer": ivs.MIC_OFF},
                         "t4": {"state": "heard", "value": want, "caret": len(want), "footer": ivs.SPEAK_HEARD,
                                "pill": ivs.SPEAK_ADD_MORE},
                         "transcribe": {"itemId": gate_item, "maxSeconds": 60, "status": 200}}, record)
        # keel-web 126 FR-4: *asking* between the tap and the recorder running -- the line and Cancel, no waveform, no
        # clock, no Done, the microphone asked once and nothing recorded, Continue off
        asking, during = x.get("asking") or {}, x.get("asking_counts") or {}
        h.record_assert({"asking": {"state": "asking", "line": ivs.SPEAK_ASKING, "cancel": True, "wave": False,
                                    "clock": None, "acquired": 1, "recordings": 0, "continue": False},
                         "released": {"at T4": "as before the pill", "on the done screen": "more"}},
                        {"asking": asking, "during": during, "continue": x.get("continue_enabled_asking"),
                         "released": {"before the pill": before.get("released"), "at T4": counts.get("released"),
                                      "on the done screen": x.get("released_at_done")}})
        assert asking.get("state") == "asking" and asking.get("asking") == ivs.SPEAK_ASKING, asking
        assert asking.get("cancel") and not asking.get("wave") and not asking.get("clock") and not asking.get("done"), \
            asking
        assert during.get("acquired") == 1 and not during.get("starts"), during
        assert x.get("continue_enabled_asking") is False, x.get("continue_while_asking")
        assert t2.get("state") == "listening" and t2.get("card") and t2.get("wave"), t2
        assert t2.get("cancel") and t2.get("done"), t2
        assert (t2.get("clock") or "").endswith(f"· up to {ivs.STORY_CAP}"), t2
        # read across 600 ms: Continue goes off through the box's state a render after the card is drawn (D-02)
        record["continue_while_listening"] = x.get("continue_while_listening")
        assert x.get("continue_enabled_listening") is False, x.get("continue_while_listening")
        assert after.get("acquired") == 1 and len(after.get("starts") or []) == 1, after
        assert t3.get("state") == "writing" and t3.get("writing") == ivs.WRITING_DOWN, t3
        assert t3.get("footer") == ivs.MIC_OFF, t3
        assert len(heard) == 1 and heard[0].get("maxSeconds") == 60 and heard[0].get("status") == 200, heard
        assert words, heard
        assert t4.get("state") == "heard" and t4.get("value") == want, (t4, want)
        assert t4.get("caret") == len(want) == t4.get("caretEnd"), t4
        assert t4.get("footer") == ivs.SPEAK_HEARD and t4.get("pill") == ivs.SPEAK_ADD_MORE, t4
        if how == "quiet":
            # the recorded path's quiet on a free-text window: 4 s after the last sound (keel-web 082 D36) (the level is read ten times a second)
            assert ended_ms is not None and ivs.SILENCE_FREE_MS - 500 <= ended_ms <= ivs.SILENCE_FREE_MS + 500, ended_ms
        else:
            assert x.get("done_at") is not None and (counts.get("stops") or [0])[-1] >= x["done_at"], x
        # keel-web 126 FR-4: the take's end stopped the recorder and let nothing go (a dev build's StrictMode may stamp
        # one release at load, before the pill); the page let the microphone go on the done screen
        assert counts.get("released") == before.get("released"), {"before": before, "at T4": counts}
        assert (x.get("released_at_done") or 0) > (counts.get("released") or 0), \
            {"at T4": counts.get("released"), "on done": x.get("released_at_done")}
        j.speak[person.person] = record
    return {**expected, "story": want}


def follow_up_lines_owed(plan: list[dict], line_for) -> dict:
    """`{rung: line}` the person types on each follow-up of `plan`, in the order asked -- spec 118 FR-4d: a line already
    typed on an earlier follow-up of this interview is never typed again (None: *Skip this one*), as the page object
    does (`vs_screens.distinct_follow_up`)."""
    out: dict = {}
    for a in plan:
        out[a["dimension"]] = vs_screens.distinct_follow_up(line_for(a["dimension"]), list(out.values()))
    return out


def _hold_the_follow_up(j: Journey, person, interview: dict, walked: dict, plan: list[dict], line_for,
                        *, asked: bool) -> None:
    """Spec 051 FR-4 as spec 075 has it (keel-cloud 142, keel-web 124): *Next* on each item of a rung the link walks,
    and *Send my answers*, posted the answers so far to the follow-up route with `asked` (never after a gate No, never
    once two were asked); it answered 200 exactly where the harness's own walk (`vs.follow_up_plan`) asks a follow-up,
    on that rung, `asked` the rungs asked before it, its text the harness's own composition (judgement call 1), the
    spoken wording the registry's, no clip on a text link; each screen drew *One more thing* (keel-web 126 FR-5) right
    after the item it hangs on (the end's only for a rung still owed), that text, the note, the box -- *The only extra
    question.* only on the end's with none asked before it -- *Continue* off while empty and *Skip this one*; the
    response's `followUps` are the lines typed (TYPED, `skipped` false) in the order asked, a skip not sent -- and none
    when nothing is owed."""
    routes = walked.get("follow_up_routes") or []
    seen = walked.get("follow_ups") or []
    body_sent = walked.get("body") or {}
    sent = body_sent.get("followUps")
    lines = follow_up_lines_owed(plan, line_for)
    want = _want_follow_ups(plan, lines)
    rungs = [a["dimension"] for a in plan]
    with _step(j, f"{person.person}: the follow-ups -- " + (
            "; ".join(f"{a['dimension']} {'right after its item' if a.get('on') else 'at the end'}, "
                      + ("typed" if lines.get(a["dimension"]) else "skipped") for a in plan)
            if plan else "nothing owed, nothing asked"), party="participant") as h:
        record = {"person": person.person, "link": person.link, "plan": plan, "routes": routes, "screens": seen,
                  "sent": sent, "lines": lines, "asked": asked, "late": walked.get("late") or [],
                  # spec 051's one-follow-up keys, kept for the record's readers: the first asked
                  "owed": plan[0] if plan else None, "route": next((r for r in routes if r.get("status") == 200), {}),
                  "screen": seen[0] if seen else None}
        j.follow_ups[person.person] = record
        h.record_assert({"routes": "200 on each planned rung, 204 elsewhere" if asked else "not called",
                         "plan": [{k: a.get(k) for k in ("dimension", "text", "on")} for a in plan],
                         "screens": [{"kicker": ivs.FOLLOW_UP_KICKER, **FOLLOW_UP_SCREEN} for a in plan],
                         "followUps": want}, record)
        assert "followUp" not in body_sent, {"the deprecated followUp was sent": body_sent.get("followUp")}
        if not asked:
            assert not routes and not seen and sent is None, record
            return
        if getattr(j, "camera", None) is not None and [f.get("rung") for f in seen] != rungs:
            # spec 062 follow-up (2026-10-22): on the back-test Keel's own drafted lists are served, so the rungs the
            # product asks can differ from the harness's own walk (computed on the file's lists); what the product
            # asked is the finding, and the person's page answered it (typed their own line, or skipped)
            j.findings.append({"what": f"{person.person}: follow-ups asked on {[f.get('rung') for f in seen]} where the "
                                       f"harness owed {rungs or 'none'}",
                               "refused": json.dumps({"routes": [(r.get("status"), (r.get("body") or {}).get(
                                   "dimension")) for r in routes], "sent": sent})[:400]})
            return
        ok = [r for r in routes if r.get("status") == 200]
        # a call held past the beat (`late`) answered 200 too, and the page dropped it: the screen is the later call's
        last_ok = {(r.get("body") or {}).get("dimension"): r for r in ok}
        assert all(r.get("status") in (200, 204) for r in routes), routes
        assert [f.get("rung") for f in seen] == rungs and len(plan) <= ivs.MAX_FOLLOW_UPS \
            and list(dict.fromkeys((r.get("body") or {}).get("dimension") for r in ok)) == rungs, \
            {"asked": [f.get("rung") for f in seen], "plan": rungs, "routes": [r.get("status") for r in routes]}
        # keel-cloud 142 FR-1: each call names the rungs asked so far; none once two were asked
        for r in routes:
            before = [a for a in (r.get("sent") or {}).get("asked") or []]
            assert len(before) < ivs.MAX_FOLLOW_UPS, {"a call after two were asked": r.get("sent")}
        for r in ok:
            i = rungs.index((r.get("body") or {}).get("dimension"))
            assert ((r.get("sent") or {}).get("asked") or []) == rungs[:i], {"asked": (r.get("sent") or {}).get(
                "asked"), "want": rungs[:i]}
        for i, (a, f) in enumerate(zip(plan, seen)):
            r = last_ok[a["dimension"]]
            body = r.get("body") or {}
            assert body.get("dimension") == a["dimension"], body
            if getattr(j, "camera", None) is not None and body.get("spoken") != a["spoken"]:
                # spec 062 FR-4 on the back-test: the product's follow-up wording is the finding, not a stop -- since
                # keel-cloud 200 (spec 129) a named wording, said by the model's own hidden short name, is none
                if not vs.named_said(j.entry, interview, a["dimension"], body.get("spoken"), also=a.get("also")):
                    j.findings.append({"what": f"{person.person}: the {a['dimension']} follow-up's words are the "
                                               "product's, not the harness's composition",
                                       "served": {"route": body.get("text"), "spoken": body.get("spoken"),
                                                  "harness": a["text"]}})
            else:
                assert body.get("spoken") == a["spoken"], body
            assert body.get("itemId") and "clip" not in body, body                  # a text link plays nothing
            if j.strict:
                assert body.get("text") == a["text"], {"route": body.get("text"), "harness": a["text"]}
            spot = a.get("on") is not None
            assert f.get("on") == a.get("on"), {"asked after": f.get("on"), "want": a.get("on")}
            # keel-web 126 FR-5 (spec 075 FR-5): one kicker, on the spot and at the end
            assert f.get("kicker") == ivs.FOLLOW_UP_KICKER, f
            assert f.get("question") == body.get("text"), f
            assert f.get("note") == ivs.FOLLOW_UP_NOTE and f.get("skip") == ivs.FOLLOW_UP_SKIP, f
            # keel-web 124: the box's hint only where it is true -- the end's, with none asked before it
            assert f.get("only") is (not spot and i == 0), f
            assert f.get("continue_enabled_empty") is False, f
            assert (f.get("box") or {}).get("state") in ("idle", "typing-only"), f.get("box")
            assert f.get("did") == ("typed" if lines.get(a["dimension"]) else "skipped"), f
            if lines.get(a["dimension"]):
                assert f.get("continue_enabled_typed") is True, f
        assert sent == want, {"sent": sent, "want": want}


#: What the follow-up screen draws (keel-web 076 FR-3), for the step's record.
FOLLOW_UP_SCREEN = {"note": ivs.FOLLOW_UP_NOTE, "skip": ivs.FOLLOW_UP_SKIP}


def _want_follow_ups(plan: list[dict], lines: dict) -> list[dict] | None:
    """The response's `followUps` keel-web owes (124 FR-3): `{dimension, text, how, skipped: false}` for each follow-up
    typed, in the order asked; a skipped one is not sent; none (the key absent) when nothing was typed."""
    out = [{"dimension": a["dimension"], "text": lines[a["dimension"]], "how": "TYPED", "skipped": False}
           for a in plan if lines.get(a["dimension"])]
    return out or None


def condition_screen_faults(interview: dict, screens: list, *, inside: bool = True) -> list:
    """Spec 076 FR-4 (keel-cloud 145 FR-4b, keel-web 127 FR-2): on a decision-maker's link that serves `condition`, the
    first screen is the screener -- the served question as its heading, Yes / No, no kicker, no Back, *Continue* off
    until answered and on after -- and the idea comes right after it (inside), or nothing does (outside: the exit). A
    link with no `condition` opens on the idea, as before. Spec 100 (keel-cloud 166, keel-web 145): the money study's
    person link (FULL, no gate) the same, its reveal after the screener -- what follows it inside is
    `vs_screens.first_screens`' next screen."""
    condition = interview.get("condition")
    first = screens[0] if screens else {}
    if not condition:
        return [{"a screener drawn on a link that serves none": first}] if first.get("screen") == "condition" else []
    faults = []
    want = {"screen": "condition", "question": condition.get("question"), "kicker": None,
            "options": [vs_screens.IV_CHIP_WORD["YES"], vs_screens.IV_CHIP_WORD["NO"]], "continue_before": False,
            "continue_after": True, "back": 0}
    have = {k: ([o.strip() for o in first.get(k) or []] if k == "options" else first.get(k)) for k in want}
    if have != want:
        faults.append({"screener": have, "want": want})
    after = [x.get("screen") for x in screens[1:2]]
    next_screen = vs_screens.first_screens(interview)[1:2] if inside else []
    if after != next_screen:
        faults.append({"after the screener": after, "want": next_screen[0] if next_screen else "nothing (the exit)"})
    return faults


def _hold_the_brand_plate(j: Journey, seen: dict) -> None:
    """Spec 125 FR-3 (keel-web 161 FR-1): the idea check shows the brand plate once the name is typed -- the mark the name
    as typed, the line the stranger's (`vs_screens.brand_plate_faults`) -- and none before (keel-web `2b84758`)."""
    plate = seen.get("plate") or {}
    with _step(j, "S2: the brand plate -- none before the name, then the mark and the stranger's line "
                  "(keel-web 161 FR-1)", party="founder") as h:
        faults = vs_screens.brand_plate_faults(plate, seen.get("typed"), plate.get("whatItIs"))
        h.record_assert({"faults": []}, {"plate": plate, "faults": faults})
        assert not faults, faults


#: Spec 148 FR-4 (keel-cloud 240 FR-1): the founder's hedge verbs a belief keeps after *would* (*we target 4.5 to 5
#: percent*: *would target*, never *would earn*) -- English's verbs of aim, in their forms; no trade's.
HEDGE_VERBS = {"target": ("target", "targets", "targeting", "targeted"), "aim": ("aim", "aims", "aiming", "aimed"),
               "expect": ("expect", "expects", "expecting", "expected"),
               "estimate": ("estimate", "estimates", "estimating", "estimated")}


def belief_hedge_dropped(belief: str | None, seed: str | None) -> dict | None:
    """Spec 148 FR-4 (keel-cloud 240 FR-1, the instruction's rule -- code there cannot read it, so the walk does): where
    the founder's solution seed says one of `HEDGE_VERBS`, the belief opens *would* + that verb; `{hedge, said}` where it
    opens on another (*would earn* for *we target*), else None."""
    if not belief or not seed or not str(belief).startswith(vs.BELIEF_FRAME):
        return None
    words = re.findall(r"[a-z']+", str(seed).lower())
    hedge = next((verb for verb, forms in HEDGE_VERBS.items() if any(w in forms for w in words)), None)
    said = (str(belief)[len(vs.BELIEF_FRAME):].split() or [""])[0].lower().strip(",.;:")
    if hedge is None or said in HEDGE_VERBS[hedge]:
        return None
    return {"hedge": hedge, "said": said}


#: Spec 148 FR-4: the findings the served reveal is read for.
M8_SERVED = "the idea's reveal says a thing twice -- name, what line, how, belief (keel-cloud 240 FR-4)"
HEDGE_SERVED = "the belief drops the founder's hedge -- would + the founder's verb (keel-cloud 240 FR-1)"


def reveal_heard_once(j: Journey, seen: dict) -> list[dict]:
    """Spec 148 FR-4 (keel-cloud 240): the reveal as the founder's idea check draws it -- the name typed, what it is, the
    how and the belief -- read once aloud: each thing said again (`vs.m8_breaches`, the cloud's M8 over the served lines)
    and a dropped hedge (`belief_hedge_dropped`) are findings, never a stop."""
    lines = (seen or {}).get("lines") or {}
    found: list[dict] = []
    if lines.get("how"):
        for path, why in vs.m8_breaches(seen.get("typed") or None, lines.get("whatItIs") or vs.short_name(j.entry),
                                        lines.get("how"), lines.get("belief")):
            found.append({"what": M8_SERVED, "path": path, "said": why.split(";", 1)[0]})
    hedge = belief_hedge_dropped(lines.get("belief"), getattr(j.founder, "solution_seed", None)
                                 if getattr(j, "founder", None) is not None else None)
    if hedge is not None:
        found.append({"what": HEDGE_SERVED, **hedge, "belief": lines.get("belief")})
    if isinstance(getattr(j, "findings", None), list):
        j.findings.extend(found)
    return found


#: Spec 150 FR-1: the decision-maker S-006 sends on Send more by name after the twenty -- no corpus person: the link is
#: made, made again with *New link* and never answered, so no standing moves (the contacts leg's found people until 150).
SENT_MORE_DECIDER = "Tobiah Lindqvist"


def leg_sent_more(j: Journey) -> dict:
    """Spec 150 FR-1 (keel-web 185: Interviews is Sent alone): S-006's links past the corpus's twenty are made on Sent, as
    every link is -- they were the contacts leg's found people, from a dataset, until 150. One more decision-maker by
    name on *Send more* (`send_someone`: Read and tap, *People I know by name*, the name alone); *New link* on that row,
    not answered (keel-cloud 093 D7, held by the contacts leg until 150): the old link answers 404, the new one opens,
    the same invitation, the register's *Link made* moved to the new link's; an answered row's relink refused 422
    ALREADY_ANSWERED on the wire (no screen offers it); then G16 the links table past ten (`links_reading`, 21 links).
    The link is never answered, so no standing held above moves."""
    sent = iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    labels = {k.get("respondentType"): k.get("label")
              for k in (j.get(j.project("/invitations")) or {}).get("kinds") or []}
    made = sent.send_someone(j.project_id, labels[vs.LINK_B2B], SENT_MORE_DECIDER)
    link = ((made.get("batch") or {}).get("links") or [{}])[0]
    with _step(j, f"{SENT_MORE_DECIDER}: one more decision-maker's link, made on Send more by name (keel-web 185: no "
                  "dataset way) -- 201, the name alone, the link drawn as it came", party="founder") as h:
        h.record_assert({"status": 201, "personName": SENT_MORE_DECIDER, "drawn": link.get("url")},
                        {"status": made.get("status"), "link": link, "drawn": made.get("url"),
                         "sent": made.get("sent")})
        assert made.get("status") == 201 and made.get("url") == link.get("url"), made
        assert link.get("personName") == SENT_MORE_DECIDER and link.get("invitationId"), link
        assert name_alone_faults(made, SENT_MORE_DECIDER) == [], name_alone_faults(made, SENT_MORE_DECIDER)
    invitations = (j.get(j.project("/invitations")) or {}).get("invitations") or []
    first_made = next((r.get("linkMadeAt") for r in invitations if r.get("invitationId") == link["invitationId"]), None)
    answered = next((r for r in invitations if r.get("status") == "ANSWERED"), {})
    with _step(j, f"New link for {SENT_MORE_DECIDER} on Sent (keel-cloud 093 D7): the old link answers 404, the new "
                  "one opens, the same invitation, Link made moved to the new link's; an answered link's relink is "
                  "refused ALREADY_ANSWERED on the wire", party="founder") as h:
        relink = sent.make_new_link(SENT_MORE_DECIDER)
        relinked = relink.get("relinked") or {}
        token = lambda url: (url or "").rstrip("/").rsplit("/", 1)[-1]  # noqa: E731
        stranger = j.browser.new_context()
        try:
            old_status = stranger.request.get(f"{j.cloud_base}/v2/i/{token(made['url'])}/interview",
                                              timeout=20_000).status
            new_status = stranger.request.get(f"{j.cloud_base}/v2/i/{token(relink.get('url'))}/interview",
                                              timeout=20_000).status
        finally:
            stranger.close()
        refused, refusal = j.call("POST", j.project(f"/invitations/{answered.get('invitationId')}/relink"),
                                  {"expectedRevision": j.revision()}, ok=(422,))
        moved = next((r for r in (j.get(j.project("/invitations")) or {}).get("invitations") or []
                      if r.get("invitationId") == link["invitationId"]), {})
        record = {"old_url": made["url"], "new_url": relink.get("url"), "old_status": old_status,
                  "new_status": new_status, "drawn_is_served": relink.get("url") == relinked.get("url"),
                  "same_invitation": relinked.get("invitationId") == link["invitationId"],
                  "first_linkMadeAt": first_made, "register_linkMadeAt": moved.get("linkMadeAt"),
                  "relinked_at": relinked.get("linkMadeAt"), "retried": relink.get("retried"),
                  "answered_refusal": {"invitation": answered.get("personName"), "status": refused, "body": refusal}}
        h.record_assert({"old": 404, "new": 200, "same invitation": True, "answered": "ALREADY_ANSWERED"}, record)
        assert relink.get("status") == 201 and record["drawn_is_served"], relink
        assert record["same_invitation"] and (old_status, new_status) == (404, 200), record
        assert moved.get("linkMadeAt") == relinked.get("linkMadeAt") != first_made, record
        assert answered and (refusal or {}).get("code") == "ALREADY_ANSWERED", record
    # spec 059 G16: the links table past ten -- the contacts leg's batch read it until spec 150 (keel-web 088 FR-4)
    links_reading(j, "after Send more", sent)
    return record


#: Spec 150 FR-3: the query each old address is opened with -- one a page of Contacts once read (`?view=names`), one C3's
#: hand-off to Send more (`?send=...&dataset=...`), one any -- each dropped on the way to Sent.
OLD_ADDRESS_QUERY = {"contacts": "?view=names", "contacts/{dataset}": "?send=COMMERCIAL_B2B&dataset=old",
                     "managed": "?from=nav", "keel-managed": "?from=nav"}


def old_address_faults(j: Journey, landed: dict) -> list:
    """Spec 150 FR-3: each old address landed on the project's own Sent -- the exact address, the query dropped, no
    hash -- and Sent drew there (its kinds, or W1 the walkthrough over Sent's own address)."""
    want = f"{(j.web_base or '').rstrip('/')}/p/{j.project_id}/interviews/sent"
    return [{sub: got} for sub, got in landed.items()
            if (got or {}).get("landed") != want or (got or {}).get("drew") not in ("sent", "walkthrough")]


def leg_old_addresses(j: Journey) -> dict:
    """Spec 150 FR-3 (keel-web 185 FR-1): a journey that opens an old sub-page's address -- `/interviews/contacts`, a
    dataset under it, `/interviews/managed`, `/interviews/keel-managed`, each with a query -- lands on
    `/interviews/sent`, the query dropped (`AppRoutes.tsx`'s `Navigate ... replace`), and Sent draws there. Each open
    passes keel-web 088's sheet by as every open of Sent does (on the guide journey G13 holds that none draws it again).
    There is no screen to press: the redirect is the router's, so the leg holds where the address landed."""
    sent = iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    landed: dict = {}
    with _step(j, "the old addresses (keel-web 185 FR-1): /interviews/contacts, a dataset under it, /interviews/managed "
                  "and /interviews/keel-managed each land on /interviews/sent, the query dropped, and Sent draws",
               party="founder") as h:
        for sub in iv_screens.REDIRECTED:
            landed[sub] = sent.redirected(j.project_id, sub.format(dataset="old-dataset"), OLD_ADDRESS_QUERY[sub])
            sent.pass_sheet()
        faults = old_address_faults(j, landed)
        h.record_assert({sub: f"/p/{j.project_id}/interviews/sent" for sub in landed}, landed)
        assert not faults, faults
    return landed


#: keel-web `ExitScreen`'s heading (`INTERVIEW_DONE_TITLE`): the gate's No, outside, and since 127 a story chip.
EXIT_TITLE = "That's it."
#: Spec 076 FR-4: the decision-maker who answers the screener outside -- no corpus person (the twenty are inside), walked
#: after the golden numbers are held, so no standing above moves but `outsideSegment`.
OUTSIDE_DECIDER = "Odile Marchetti"


def leg_outside_decider(j: Journey) -> dict:
    """Spec 076 FR-4 (keel-cloud 145 FR-4b, keel-web 127 FR-2): one more decision-maker's link, made on Sent (the name
    alone), whose screener is answered outside the people the founder described: the screener is the link's first screen
    (`condition_screen_faults`), *Continue* sends `{outsideSegment: true, answers: []}` alone (201) and lands on the
    exit, with no idea, no item and no pilot box; the standings count them apart (`outsideSegment` + 1) and no
    commercial line's `n` moves."""
    from harness import interviews_screens as ivs_mod                  # noqa: PLC0415
    if vs.decider_condition(j.entry) is None:
        # spec 123 FR-4 (keel-cloud 193 FR-4a): with no written `screeners.decider` the decision-maker's link asks no
        # condition, so there is no screener to answer outside -- the leg is recorded as not owed, never failed
        with _step(j, f"{OUTSIDE_DECIDER}: not walked -- the entry writes no decision-maker's condition, so their link "
                      "asks none (keel-cloud 193 FR-4a)", party="participant") as h:
            h.record_assert({"condition": None}, {"condition": None})
        return {"condition": None, "walked": False}
    before = j.get(j.project("/standings")) or {}
    commercial = lambda st: {d.get("dimension"): d.get("n") for v in st.get("vectors") or []  # noqa: E731
                             for d in v.get("dimensions") or [] if (d.get("dimension") or "").startswith("commercial.")}
    labels = {k.get("respondentType"): k.get("label") for k in (j.get(j.project("/invitations")) or {}).get("kinds") or []}
    sent = ivs_mod.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    made = sent.send_someone(j.project_id, labels[vs.LINK_B2B], OUTSIDE_DECIDER)
    token = (made.get("url") or "").rstrip("/").rsplit("/", 1)[-1]
    person = vs.PersonInputs(person=OUTSIDE_DECIDER, link=vs.LINK_B2B, recency=None, story=None, anchor_chip=None,
                             picks=[], pilot_opt_in=False, anchoring=None, in_segment=False)
    stranger = j.browser.new_context()
    try:
        interview = stranger.request.get(f"{j.cloud_base}/v2/i/{token}/interview", timeout=20_000).json()
        page = stranger.new_page()
        screens = vs_screens.Interview(page, j.recorder)
        screens.open(made["url"])
        walked = screens.walk(person, interview, {})
    finally:
        stranger.close()
    after = j.get(j.project("/standings")) or {}
    want_condition = vs.decider_condition(j.entry)
    record = {"made": {k: made.get(k) for k in ("url", "status", "sent", "about_boxes")}, "condition": interview.get(
        "condition"), "want": want_condition, "body": walked.get("body"), "status": walked.get("status"),
        "screens": walked.get("screens"), "done": walked.get("done"), "done_screen": walked.get("done_screen"),
        "pilot_box": walked.get("pilot_box"), "outsideSegment": [before.get("outsideSegment"),
                                                                 after.get("outsideSegment")],
        "commercial n": [commercial(before), commercial(after)]}
    with _step(j, f"{OUTSIDE_DECIDER}: the decision-maker's screener answered outside -- outsideSegment alone, the exit, "
                  "counted apart, no commercial line moved (keel-cloud 145 FR-4b, keel-web 127 FR-2)",
               party="participant") as h:
        h.record_assert({"condition": want_condition, "body": {"outsideSegment": True, "answers": []}, "status": 201,
                         "screens": ["condition"], "outsideSegment": "+1", "commercial n": "unchanged"}, record)
        assert name_alone_faults(made, OUTSIDE_DECIDER) == [], name_alone_faults(made, OUTSIDE_DECIDER)
        assert interview.get("kind") == "COMMERCIAL_LINK" and interview.get("condition"), interview.get("condition")
        if j.strict:
            assert interview["condition"] == want_condition, (interview["condition"], want_condition)
        assert condition_screen_faults(interview, walked.get("screens") or [], inside=False) == [], \
            condition_screen_faults(interview, walked.get("screens") or [], inside=False)
        assert [x.get("screen") for x in walked.get("screens") or []] == ["condition"], walked.get("screens")
        assert walked.get("status") == 201, walked.get("status")
        assert _normal_body(walked.get("body") or {}) == _normal_body({"outsideSegment": True, "answers": []}), \
            walked.get("body")
        # the exit (`ExitScreen`, *That's it.*), as a gate No's -- never the thank-you
        assert (walked.get("done") or "").strip() == EXIT_TITLE and walked.get("done_screen") is False \
            and not walked.get("pilot_box"), record
        assert int(after.get("outsideSegment") or 0) == int(before.get("outsideSegment") or 0) + 1, record
        assert commercial(after) == commercial(before), record
    j.standings = after
    return record


#: keel-cloud 123 FR-4 / 166 FR-3 (`BriefFacts.pilot`, `BriefPilot.perLink[].notCounted`): the Pilot tile's line for
#: the people outside who the study is for -- *Not counted: 1 outside who the study is for.* (keel-web draws no
#: `notCounted` on the tile today, so it is held on the wire).
NOT_COUNTED_OUTSIDE = re.compile(r"\b(\d+) outside who the study is for\b")


def outside_people(walked: dict) -> list[str]:
    """Spec 100: the people the walk sent outside who the study is for -- their page posted `outsideSegment: true`."""
    return [name for name, w in walked.items() if ((w or {}).get("body") or {}).get("outsideSegment") is True]


def outside_apart_faults(standings: dict, people_view: dict, outside: list[str], marks: dict | None = None) -> list:
    """Spec 100 FR-1 / FR-2 (keel-cloud 166 FR-3, keel-web 145; 096 FR-4's words): every person who answered the screener
    outside is counted apart -- `StandingsView.outsideSegment` is their number, `people.answered` leaves them out, their
    People row carries `outsideSegment: true` (nobody else's does), the Pilot tile's served `notCounted` names them
    (*N outside who the study is for*), and Sent's row draws keel-web's `OUTSIDE_SEGMENT_MARK` under their name where
    the page was read (`marks`: name -> the drawn mark or None)."""
    n = len(outside)
    faults: list = []
    if int(standings.get("outsideSegment") or 0) != n:
        faults.append({"outsideSegment": standings.get("outsideSegment"), "want": n})
    people = standings.get("people") or {}
    if people.get("invited") is not None and int(people.get("answered") or 0) > int(people["invited"]) - n:
        faults.append({"people": people, "want": f"answered at most invited less the {n} outside"})
    rows = {r.get("personName"): r for role in (people_view or {}).get("roles") or []
            for r in role.get("invitations") or []}
    for name, row in rows.items():
        if bool(row.get("outsideSegment")) != (name in outside):
            faults.append({"people row": name, "outsideSegment": row.get("outsideSegment"), "want": name in outside})
    missing = [name for name in outside if name not in rows]
    if missing:
        faults.append({"people rows missing": missing})
    lines = [p.get("notCounted") for p in (standings.get("pilot") or {}).get("perLink") or []
             if p.get("link") == vs.LINK_PRIMARY]
    said = [int(m.group(1)) for line in lines if line for m in [NOT_COUNTED_OUTSIDE.search(line)] if m]
    if n and said != [n]:
        faults.append({"pilot notCounted": lines, "want": f"{n} outside who the study is for"})
    if not n and said:
        faults.append({"pilot notCounted": lines, "want": "nobody outside"})
    for name, drawn in (marks or {}).items():
        want = iv_screens.OUTSIDE_SEGMENT_MARK if name in outside else None
        if drawn != want:
            faults.append({"Sent row": name, "drawn": drawn, "want": want})
    return faults


def hold_outside_apart(j: Journey) -> dict | None:
    """Spec 100 FR-1 / FR-2: once every link is answered, the people who answered a screener outside are counted apart
    (`outside_apart_faults`) -- on the wire, and on Sent's rows (the outside one and one inside). Strict: an assertion;
    a back-test: a finding, never a stop. None where nobody was walked outside."""
    outside = outside_people(j.walked)
    if not outside:
        return None
    standings = j.get(j.project("/standings")) or {}
    people_view = j.get(j.project("/people")) or {}
    marks: dict = {}
    if getattr(j, "page", None) is not None:
        inside = next((name for name, w in j.walked.items() if name not in outside
                       and 200 <= int((w or {}).get("status") or 0) < 300), None)
        sent = iv_screens.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
        sent.land(j.project_id)
        marks = {name: sent.outside_mark(name) for name in outside + ([inside] if inside else [])}
    faults = outside_apart_faults(standings, people_view, outside, marks)
    record = {"outside": outside, "outsideSegment": standings.get("outsideSegment"), "people": standings.get("people"),
              "notCounted": [p.get("notCounted") for p in (standings.get("pilot") or {}).get("perLink") or []],
              "marks": marks, "faults": faults}
    with _step(j, f"{', '.join(outside)}: outside who the study is for -- counted apart: outsideSegment {len(outside)}, "
                  "not answered, the People row and Sent's mark (keel-cloud 166 FR-3, keel-web 096 FR-4)",
               party="founder", kind="assert" if j.strict else "note") as h:
        h.record_assert({"outsideSegment": len(outside), "faults": []}, record)
        if j.strict:
            assert not faults, faults
    if faults and not j.strict:
        _found(j, f"{', '.join(outside)}: outside who the study is for, not counted apart (spec 100)", faults)
    return record


def hold_not_about_this(j: Journey) -> dict:
    """Spec 076 FR-6 (keel-cloud 145 FR-6, keel-web 127 FR-4): the answer the script groups NOT_ABOUT_THIS (S-005: Priya
    Natarajan's *Meow, you are a fool.* on Current solution) is off its Insights box -- `notAboutThis` 1, the page's
    *1 answer was not about this.* under the groups, the words in no theme and no quote -- and still served and drawn
    under the person: the stage page's row and the Pilot list."""
    from harness import interviewer_fake as fake                       # noqa: PLC0415
    junk = dict(vs.junk_follow_ups(j.entry, j.people))
    standings = j.get(j.project("/standings")) or j.standings
    insights = {i.get("dimension"): i for i in standings.get("insights") or []}
    boxes = {b.get("key"): b for b in (j.screens.get("insights") or {}).get("boxes") or []}
    who = next(iter(vs.JUNK_FOLLOW_UPS.get(j.entry.id) or {}), None)
    pilot = next((p for p in (j.screens.get("pilot") or {}).get("people") or [] if who and who in (p.get("summary")
                                                                                                    or "")), {})
    record = {}
    with _step(j, f"{who}: an answer not about the question is off the Insights box -- counted, the muted line drawn -- "
                  "and still under the person (keel-cloud 145 FR-6, keel-web 127 FR-4)", party="founder") as h:
        for rung, text in junk.items():
            insight = insights.get(rung) or {}
            row = next((d for v in standings.get("vectors") or [] for d in v.get("dimensions") or []
                        if d.get("dimension") == rung), {})
            mine = next((p for p in row.get("people") or [] if p.get("personName") == who), {})
            box = boxes.get(rung) or {}
            record[rung] = {"notAboutThis": insight.get("notAboutThis"), "state": insight.get("state"),
                            "line": box.get("not_about"), "quotes": [q.get("text") for q in insight.get("quotes") or []],
                            "themes": [t.get("label") for t in insight.get("themes") or []],
                            "under the person": mine.get("followUp"), "pilot": pilot.get("inside")}
        h.record_assert({rung: {"notAboutThis": 1, "line": fake.not_about_this_line(1), "under the person": text}
                         for rung, text in junk.items()}, record)
        assert junk, "no answer not about this was scripted on this journey"
        for rung, text in junk.items():
            x = record[rung]
            assert x["state"] == "GROUPED" and x["notAboutThis"] == 1, x
            assert report_marks.ov.norm(x["line"]) == fake.not_about_this_line(1), x
            assert text not in x["quotes"] and fake.NOT_ABOUT_THIS not in x["themes"], x
            assert x["under the person"] == text, x
            assert text in report_marks.ov.norm(x["pilot"]), x
    return record


def name_alone_faults(made: dict, person: str) -> list:
    """Spec 076 FR-3 (keel-web 127 FR-1): *Send more > Someone I know* is the name alone -- no second box drawn, and the
    batch sent `people: [{personName}]`, no `about`."""
    faults = []
    if made.get("about_boxes"):
        faults.append({"about boxes drawn": made.get("about_boxes")})
    people = (made.get("sent") or {}).get("people")
    if people != [{"personName": person}]:
        faults.append({"people sent": people, "want": [{"personName": person}]})
    return faults


#: keel-cloud 170 (spec 110 FR-2): the only `noLabel`s a gate is served -- the want's *I didn't*
#: (`OccasionStem.WANT_NO`), or none, when the page draws its own *No*. Spec 120's *I didn't get to* is retired.
GATE_WANT_NO = "I didn't"
GATE_RETIRED_NO = "I didn't get to"
GATE_SERVED_NO_LABELS = (None, GATE_WANT_NO)


def gate_no_label(served_gate: dict) -> str:
    """The No the gate's page draws: the served `noLabel` (the want's *I didn't*), else the page's own *No*."""
    return (served_gate or {}).get("noLabel") or vs_screens.IV_NO


def gate_no_faults(gate: dict | None, served_gate: dict) -> list[dict]:
    """Spec 110 FR-2 (keel-cloud 170, `OccasionStem.noLabel`): a gate drawn with a question is served no `noLabel` but
    the want's *I didn't* (the attempt's *I didn't get to* retired), and draws as its No the served label, else the
    page's own *No*. The gate's screen as `vectors_screens` read it (`options` the radios drawn); none when not drawn."""
    if gate is None or gate.get("question") is None:
        return []
    faults = []
    served_no = (served_gate or {}).get("noLabel")
    if served_no not in GATE_SERVED_NO_LABELS:
        faults.append({"gate noLabel": served_no, "served only": [x for x in GATE_SERVED_NO_LABELS if x],
                       "retired": served_no == GATE_RETIRED_NO})
    if gate_no_label(served_gate) not in [o.strip() for o in gate.get("options") or []]:
        faults.append({"gate No": gate.get("options"), "served noLabel": served_no, "want": gate_no_label(served_gate)})
    return faults


def value_box_word_faults(item: dict) -> list[dict]:
    """Spec 110 FR-3 (keel-cloud 170 FR-5, `CommercialChain.NOTHING_LABEL` / `DONT_KNOW_LABEL`): a served value box's
    chips read *None* (`NOTHING`), *I can't recall* (`DONT_KNOW`) and *I'd rather not say* (`RATHER_NOT_SAY`), and the
    item's escape *I can't recall* -- the codes unmoved, the words code's."""
    box = item.get("valueBox") or {}
    served = [box.get("nothing") or {}] + list(box.get("chips") or []) + (
        [item["escape"]] if (item.get("escape") or {}).get("code") in vs.VALUE_BOX_LABELS else [])
    wrong = [{"code": c.get("code"), "label": c.get("label"), "want": vs.VALUE_BOX_LABELS[c.get("code")]}
             for c in served if c.get("code") in vs.VALUE_BOX_LABELS and c.get("label") != vs.VALUE_BOX_LABELS[c["code"]]]
    return [{"dimension": item.get("dimension"), "value box words": wrong}] if wrong else []


def cost_item_faults(item: dict, owed: dict | None) -> dict:
    """Spec 110 FR-3: the served cost item against `vectors_script.cost_item` (keel-cloud 170's `costQuestion`,
    `strangerCostLabel`, `valueBoxAnswerLine`), field by field -- `{}` where they agree or nothing is owed (an entry off
    the chain)."""
    if not owed:
        return {}
    box, spoken = item.get("valueBox") or {}, item.get("spoken") or {}
    got = {"question": item.get("question"), "label": box.get("label"), "optionsLine": spoken.get("optionsLine"),
           "escapeLine": spoken.get("escapeLine")}
    return {k: {"served": v, "mirror": owed[k]} for k, v in got.items()
            if v is not None and v != owed[k]}


def cost_item_drift(j: Journey, item: dict) -> None:
    """A chain entry's served cost item that parts from the mirror is written into `findings` (a port to check against
    keel-cloud's `CostQuestionInTheirWordsTest`, or a frame keel-cloud moved), never a stop: the mirror is held to the
    seventeen worked cases and 170's lines in the unit tests, not to every entry's wording."""
    if item.get("dimension") != "commercial.existing_sacrifice" or not hasattr(j, "findings"):
        return
    try:
        owed = vs.cost_item(j.entry)
    except Exception as why:                                            # noqa: BLE001
        owed = None
        j.findings.append({"what": f"the cost item mirror could not read {getattr(j.entry, 'id', '?')}: {why}"})
    parted = cost_item_faults(item, owed)
    if parted:
        j.findings.append({"what": "DRIFT: the served cost item parts from the keel-cloud 170 mirror "
                                   "(vectors_script.cost_item, spec 110 FR-3)", "parted": parted})
    # spec 148 FR-3 (keel-cloud 239 FR-2): no served item says a banned verb -- a fault named, never a stop
    banned = vs.banned_word(item.get("question"))
    if banned is not None:
        j.findings.append({"what": SACRIFICE_BANNED, "said": banned, "served": item.get("question")})


#: Spec 148 FR-3 (keel-cloud 239 FR-2): the fault a served Existing sacrifice item with a banned verb is named by.
SACRIFICE_BANNED = ("FAULT: Existing sacrifice: the served item says a word it never says -- lose, lost, miss, go without "
                    "or fell through (keel-cloud 239 FR-2)")
#: Spec 148 FR-3 (keel-cloud 239 FR-2, FR-4): the finding the Existing sacrifice row's Check note is named by.
SACRIFICE_NOTE = "Existing sacrifice: the Check's note -- Keel could not name what they see go, or asks on the loss " \
                 "line's base (keel-cloud 239 FR-2, FR-4)"


def sacrifice_note_finding(j: Journey, view: dict | None = None) -> dict | None:
    """Spec 148 FR-3 (keel-cloud 239 FR-2, FR-4; `VectorsController.sacrificeNote`): the note the Existing sacrifice row
    of the founder's Check carries (`CalibrationQuestion.note`, the COMMERCIAL view read after the lock, when the part-3
    item is written) -- named in `findings` with the note as served, never a stop; None where none is served."""
    if view is None:
        try:
            view = j.get(j.project("/calibration/COMMERCIAL")) or {}
        except Exception:  # noqa: BLE001 - evidence, never the end of the walk
            return None
    question = next((q for q in (view or {}).get("questions") or []
                     if isinstance(q, dict) and q.get("dimension") == "commercial.existing_sacrifice"), None)
    note = (question or {}).get("note")
    if not isinstance(note, str) or not note.strip():
        return None
    finding = {"what": SACRIFICE_NOTE, "note": note,
               "as_typed": vs.AS_TYPED_NOTE in note, "base": note.startswith("People are asked about ")}
    if isinstance(getattr(j, "findings", None), list):
        j.findings.append(finding)
    return finding


def pointed_back_question(item: dict, walked: dict) -> str | None:
    """Spec 119 FR-2: the written question an `askedAfter` item draws for this person -- the one the walk met
    (`walked["pointed_back"]`, keyed by the dimension), else the `askedAfter` entry whose `optionIds` are the person's
    sent Price answer (`vs.asked_after` over the body the page posted); None on an item served no `askedAfter`."""
    if not isinstance((item or {}).get("askedAfter"), dict):
        return None
    for met in walked.get("pointed_back") or []:
        if met.get("dimension") == item.get("dimension") and met.get("question"):
            return met["question"]
    sent = {a.get("itemId"): a for a in ((walked.get("body") or {}).get("answers") or []) if isinstance(a, dict)}
    return vs.asked_after(item, sent)[1]


def _hold_the_screens(j: Journey, person, interview: dict, walked: dict) -> None:
    """keel-web 064, held to the wire on every journey: the decision-maker's link opens with the idea's
    three lines under the served kicker (D9); the gate's story chip is *I can't recall one particular
    {occasion}* alone; every item draws its served kicker and stem, its served options as rows, *Pick two.*
    on a pick-two Importance (a link served before keel-cloud 158; on `pick_one_then_one` the second ask's *And one
    more?* and *Nothing else* as served, spec 089 FR-3), and its ONE escape -- the served label, after the control and
    before the buttons, none on Commitment."""
    for r in walked.get("retried") or []:
        j.findings.append({"what": f"{person.name}: the page stayed on {r.get('dimension')} after Next; the answer was put "
                                   f"again and the walk went on (harness: a lost click or a page that did not take it)",
                           "retried": r})
    for u in walked.get("unanswered") or []:
        j.findings.append({"what": f"{person.person}: the file has no pick on {u.get('dimension')}, which the link "
                                   f"asks; the walk took the escape {u.get('took')!r} (entry gap)", "served": u})
    with _step(j, f"{person.person}: every screen draws what the wire served -- the kicker, the stem, the "
                  "options, one escape last", party="participant") as h:
        faults = []
        screens = walked["screens"]
        idea = interview.get("idea")
        if interview.get("kind") == "COMMERCIAL_LINK" or not interview.get("gate"):
            # spec 076 FR-4 (keel-cloud 145 FR-4b, keel-web 127 FR-2): the screener first where served, before the idea;
            # spec 100 (keel-cloud 166, keel-web 145): and on the money study's person link, before the reveal
            faults += condition_screen_faults(interview, screens, inside=getattr(person, "in_segment", True))
        if interview.get("kind") == "COMMERCIAL_LINK" and idea and getattr(person, "in_segment", True):
            first = next((s for s in screens if s.get("screen") == "idea"), {})
            if first.get("screen") != "idea" or first.get("kicker") != idea.get("kicker") \
                    or (idea.get("what") or "") not in (first.get("card") or ""):
                faults.append({"idea screen": first, "served": idea})
            # spec 071 (keel-cloud 133 FR-6, keel-web 109 FR-5): the decision-maker's idea screen draws the served
            # `Idea.problem` above the card, verbatim -- on every decision-maker's link, ALL included
            if (first.get("problem") or None) != (idea.get("problem") or None):
                faults.append({"idea problem": first.get("problem"), "served": idea.get("problem")})
        gate = next((s for s in screens if s.get("screen") == "gate"), None)
        served_gate = interview.get("gate") or {}
        if gate is not None and person.recency:
            # keel-cloud 123 FR-3 / keel-web 099: the occasion's chip, then *I'd rather not say* where served
            want = [vs_screens.gate_chip_word(interview.get("occasion"))] + (
                [vs_screens.GATE_RATHER_NOT_SAY] if "RATHER_NOT_SAY" in (served_gate.get("chips") or []) else [])
            if [c.strip() for c in gate["chips"]] != want:
                faults.append({"gate chips": gate["chips"], "want": want})
        # keel-web 106 / keel-cloud 129 FR-1 (spec 068 FR-4): the gate's No is the served `noLabel` where one is served
        # and the page draws it as the No. Since keel-cloud 170 (spec 110 FR-2; `OccasionStem.noLabel`) the attempt's
        # *I didn't get to* is retired: only the want's *I didn't* is ever served, and every other gate is served no
        # `noLabel` and the page draws its own *No* (`IV_NO`)
        faults += gate_no_faults(gate, served_gate)
        if gate is not None and served_gate.get("noLabel") and hasattr(j, "changed"):
            j.changed.setdefault("gate_no", {})[interview.get("kind") or "FULL"] = served_gate.get("noLabel")
        condition = served_gate.get("condition")
        if gate is not None and condition:
            # keel-cloud 120 / keel-web 096: the segment's chip before the gate, its question as served
            if (gate.get("chip") or {}).get("question") != condition.get("question"):
                faults.append({"segment chip": gate.get("chip"), "served": condition})
        if gate is not None and j.strict and interview.get("kind") == "FULL" and gate.get("question") is not None \
                and gate["question"] != served_gate.get("question"):
            faults.append({"gate": gate["question"], "served": served_gate.get("question")})
        by_dimension = {i.get("dimension"): i for p in interview.get("parts") or [] for i in p.get("items") or []}
        for drawn in (s for s in screens if s.get("screen") == "item"):
            item = by_dimension.get(drawn["dimension"]) or {}
            escape = item.get("escape")
            want = {"kicker": item.get("kicker"), "chips": [escape["label"]] if escape else []}
            box = item.get("valueBox")
            if box:
                # spec 110 FR-3 (keel-cloud 170 FR-5): the chips' words are *None* / *I can't recall* on the codes as
                # they were; the question, label and spoken lines held to the mirror are a finding where they part
                faults += value_box_word_faults(item)
                cost_item_drift(j, item)
                # spec 064 FR-3 (keel-cloud 115): the value box draws its None chip, then the chips recorded apart;
                # the registry's one escape (I can't recall since keel-cloud 170) is among them, never drawn twice
                want["chips"] = []
                for c in [box.get("nothing")] + list(box.get("chips") or []) + ([escape] if escape else []):
                    if c and c.get("label") and c["label"] not in want["chips"]:
                        want["chips"].append(c["label"])
            # keel-cloud 115 FR-4: an up-front-then price is one item drawn as two screens -- the up-front ladder, then
            # the plan's ("And after that, what would it be worth to you a month, per person?" with its own six rungs);
            # a drawn screen whose stem is the plan's is held to the plan's rows and question
            plan = item.get("plan") or {}
            on_plan = bool(plan) and drawn.get("question") == plan.get("question")
            if item.get("control") in ROW_CONTROLS:
                want["rows"] = [o.get("label") for o in (plan.get("options") if on_plan else item.get("options")) or []]
            if item.get("control") in PICK_ONE_HINTED:
                # keel-web 135 H-5: *Pick one.* over Importance's first ask and over the scale (*Pick two.* is gone)
                want["hint"] = vs_screens.IV_PICK_ONE
            second = item.get("secondAsk") or {}
            if item.get("control") == vs_screens.PICK_ONE_THEN_ONE and drawn.get("second_ask") is not None:
                # spec 089 FR-3 (keel-cloud 158 T010, keel-web 135 FR-2): after the first tap the second ask is written
                # as served (*And one more?*) and *Nothing else* stands where *None of these* stood
                asked = drawn["second_ask"]
                got = {"prompt": asked.get("prompt"), "chips": asked.get("chips")}
                wanted = {"prompt": second.get("question"),
                          "chips": [(second.get("escape") or {}).get("label")]}
                if got != wanted:
                    faults.append({"dimension": drawn["dimension"], "second ask": got, "wire": wanted})
            if not item.get("priceAnchor"):
                want["question"] = plan.get("question") if on_plan else item.get("question")
            written = pointed_back_question(item, walked)
            if written:
                # spec 119 FR-2 (keel-cloud 181 FR-2, keel-web 155 T020): an item served `askedAfter` (Ability to pay on
                # a chain price) carries the one SPOKEN sentence as its `question` (*Think of the price you just gave.
                # ...*) and the WRITTEN per-person one on `askedAfter.answers[].question` (*You said about {band}. ...*)
                # for the person's own Price answer -- the page draws the written one (17-expanse COMMERCIAL stopped on
                # Gregory Lindqvist holding the drawn question to the spoken sentence)
                want["question"] = written
            have = {k: drawn.get(k) for k in want}
            if have != want:
                faults.append({"dimension": drawn["dimension"], "screen": have, "wire": want})
            order = drawn.get("order") or []
            control = next((n for n, c in enumerate(order) if "iv-control" in str(c)), None)
            chips = next((n for n, c in enumerate(order) if "iv-chips" in str(c)), None)
            buttons = next((n for n, c in enumerate(order) if "iv-actions" in str(c)), None)
            if escape and not (control is not None and chips is not None and buttons is not None
                               and control < chips < buttons):
                faults.append({"dimension": drawn["dimension"], "escape not last": order})
            if drawn["dimension"] == "commercial.commitment" and escape is not None:
                faults.append({"dimension": drawn["dimension"], "escape": escape, "want": None})
        h.record_assert([], faults)
        assert not faults, json.dumps(faults, indent=2)
    _hold_the_idea_name(j, person, interview, walked)


#: The dimension whose stem carries the idea's name (keel-cloud 085 / 091 `BenefitFirst.question`).
RA_KEY = "solution.relative_advantage"


def idea_line_faults(name: str, served: list, drawn_screens: list, *, want: str | None = None) -> list:
    """Spec 119 FR-1 (keel-cloud 185 `IdeaLines.card`, 188): the strangers' idea line is the one the wire serves --
    `served.idea.what` / `served.reveal.what` -- *Imagine {name}, {what}.* (or *Imagine {name}.* where Keel has no plain
    words that are not the name), never composed here from a what-it-is the walk may not have read (10-palus and
    13-aircaps COMMERCIAL stopped on *want: Imagine Palus.* beside the served *Imagine Palus, a managed reserve
    portfolio.*). Held: each served line names the idea (*Imagine {name}* opens it, the name in it); where the
    founder's idea read served its own `line` (`want`), each served line is that line; every drawn reveal / idea card
    OPENS with the served line, and the idea card above the Relative advantage item is it. `served` is `[(kind,
    lines)]`; `drawn_screens` the walk's screens. `[]` where it all holds."""
    faults = []
    lines_served = {}
    for kind, lines in served:
        if not lines:
            continue
        what = " ".join(str(lines.get("what") or "").split())
        lines_served[kind] = what
        opens = f"Imagine {name.strip()}"
        if not what.startswith(opens) or what[len(opens):len(opens) + 1] not in (".", ","):
            faults.append({kind: what, "want": f"{opens}. or {opens}, {{what it is}}. (the line names the idea)"})
        elif want and what != want:
            faults.append({kind: what, "want": want, "why": "the founder's idea read served this line"})
    card = lines_served.get("idea") or lines_served.get("reveal") or want
    for drawn in drawn_screens:
        on = drawn.get("screen")
        if on in ("reveal", "idea"):
            line_of = lines_served.get(on) or card
            if line_of and not " ".join(str(drawn.get("card") or "").split()).startswith(line_of):
                faults.append({"screen": on, "card": drawn.get("card"), "want": f"opens with {line_of!r}"})
        if on == "item" and drawn.get("dimension") == RA_KEY and card \
                and " ".join(str(drawn.get("idea_card") or "").split()) != card:
            faults.append({"screen": "item", "idea card": drawn.get("idea_card"), "want": card})
    return faults


def _hold_the_idea_name(j: Journey, person, interview: dict, walked: dict) -> None:
    """keel-cloud 090 (D14) on every journey: the idea card strangers read and the Relative advantage question
    *Would {name} have made your last {occasion} go better for you, or not?* (keel-cloud 173, spec 113 FR-2; past 20
    words *Would it have made your last {occasion} ...*, the occasion never dropped), both composed by code around the
    idea's **current** name -- the one the wire stored after S2 (`IdeaView.shortName`): Keel's short name where the
    founder saved the draft untouched, the founder's own where they renamed it. Held on the wire (the served reveal /
    idea and the item's question) and on the screens (the reveal's or idea screen's card, and the idea card above the
    Relative advantage item).

    Spec 119 FR-1: the card is the served line (`idea_line_faults`), *Imagine {name}, {what}.* since keel-cloud 185 --
    held to name the idea and to be what every card opens with; on a scripted journey (`j.strict`) it is also the
    harness's own composition (`vs.idea_card` over `IdeaView.whatItIs`)."""
    name = j.idea_name
    composed = vs.idea_card(name, getattr(j, "idea_what_it_is", None))
    want = getattr(j, "idea_line", None) or (composed if j.strict else None)
    served = [("reveal", interview.get("reveal")), ("idea", interview.get("idea"))]
    items = {i.get("dimension"): i for p in interview.get("parts") or [] for i in p.get("items") or []}
    advantage = items.get(RA_KEY)
    if not any(lines for _, lines in served) and advantage is None:
        return                                       # a gate No: nothing about the idea was served
    with _step(j, f"{person.person}: the idea card and the Relative advantage question name the idea "
                  f"{name!r}, its current name (keel-cloud 090)", party="participant") as h:
        occasion = interview.get("occasion") or ""
        want_question = vs.benefit_question(occasion, name)
        faults = idea_line_faults(name, served, walked["screens"], want=want)
        if j.strict and want != composed:
            faults.append({"idea line read": want, "composed": composed})
        served_q = (advantage or {}).get("question") or ""
        if advantage is not None:
            # on the back-test the stem and the question are the model's (keel-cloud 120 opens the question with the
            # occasion stem); only the idea's current name is held there -- or *it*, where 237's cap ladder reaches it
            # spec 113 FR-2: the fault says which composition was served (237's, 198's, 173's, or 159's / 085's -- an
            # item stored before 173, which a project locked on this run never carries)
            # spec 147 FR-2 (keel-cloud 237): on a scripted journey the question after the anchor is the harness's
            # composition around the name and the frame (`advantage_question_want`); the anchor's words are never held
            # (the review may rewrite the hard case)
            asked_want = advantage_question_want(served_q, name, getattr(j, "idea_what_it_is", None),
                                                 job=vs._ctx(j.entry).get("job") if j.strict else None,
                                                 occasion=occasion, strict=j.strict)
            if asked_want is None:
                asked_want = vs.benefit_question(occasion, name) if j.strict else f"names {name!r}"
            _, asked = vs.benefit_split(served_q)
            held = asked == asked_want if j.strict else (name in asked or asked == asked_want)
            if not held:
                faults.append({"question": served_q, "frame": vs.benefit_frame_of(served_q), "want": asked_want})
            elif not j.strict and name not in asked:
                j.findings.append({"what": f"{RA_KEY}: the question says *it* where the idea's name {name!r} did not fit "
                                           "beside the job (keel-cloud 237 FR-3's cap ladder)",
                                   "served": {"question": served_q, "frame": vs.benefit_frame_of(served_q)}})
        if j.strict and occasion != vs.occasion(j.entry):
            faults.append({"occasion": occasion, "corpus": vs.occasion(j.entry)})
        h.record_assert({"card": want or f"Imagine {name}[, {{what it is}}].", "question": want_question, "faults": []},
                        {"served": dict(served), "question": (advantage or {}).get("question"), "faults": faults})
        assert not faults, json.dumps(faults, indent=2)


def advantage_question_want(question: str | None, name: str | None, what_it_is: str | None, *, job: str | None = None,
                            occasion: str | None = None, strict: bool = False) -> str | None:
    """Spec 147 FR-2 (keel-cloud 237 FR-3): the question after the anchor the harness wants for a served Relative
    advantage item -- the idea's name and the frame, never the anchor's words (the review may rewrite the hard case, and
    on the back-test the anchor is the model's). In the frame served (`vs.benefit_frame_of`):

    - `"237"` / `"198"` on a scripted journey (`strict`, `job` the context's): `spoken.advantage_question` -- the job's
      tail (`helped_tail`) unless the anchor is the at-stake one (`spoken.held_anchor`), which keeps *done that better*;
      the cap ladder over the name and `what_it_is`, once more with the old tail;
    - `"237"` / `"198"` on a back-test: the ladder over the tail as served (the job read off the question), so *Would it
      ...* is wanted exactly where the name does not fit beside the job;
    - any other frame: None (the caller holds 173's composition, or the name alone).
    """
    frame = vs.benefit_frame_of(question)
    if frame not in ("237", "198"):
        return None
    anchor, asked = vs.benefit_split(question)
    if strict:
        at_stake = bool(job) and anchor is not None and anchor == spoken_mod.held_anchor(occasion or None, job)
        return spoken_mod.advantage_question(name, what_it_is, job, at_stake)
    helped = vs.BENEFIT_HELPED.match(asked)
    tail = spoken_mod.HELPED + helped["job"] + spoken_mod.HELPED_END if helped else spoken_mod.DONE_BETTER
    for idea in spoken_mod.idea_ladder(name, what_it_is, tail):
        want = f"Would {idea} {tail}"
        if spoken_mod._spoken_words(want) <= spoken_mod.STEM_MAX_WORDS:
            return want
    return None


#: keel-web `interviewAnswers.ts`: how many options a control's answer carries (any other one or more). Spec 089 FR-3
#: (keel-cloud 158 T011): `pick_one_then_one` takes two, or one with *Nothing else* (`chip: NOTHING_ELSE` beside the one
#: id) -- one pick and NOTHING_ELSE is a whole answer (`NOTHING_ELSE_CARRIES`). Spec 090 FR-2 (H-8): `pick_two` gone.
PICKS_NEEDED = {"pick_one_then_one": 2}
NOTHING_ELSE_CARRIES = {"pick_one_then_one"}


def _without_the_unoffered(j: Journey, person, body: dict, items: dict, token: str) -> dict:
    """Spec 067 FR-1 (keel-cloud 128 FR-17, FR-20): a pick the page does not offer is a finding, never a swap -- the
    walk used to put such an answer on the item's first options (`_on_the_offered_options`, retired), so Lakisha and
    Priya were sent a difficulty they never chose. The unoffered option is dropped and named; the item's
    other picks are kept where the control can carry them, and an item left short of its control (Importance: two, or one with Nothing else)
    is left unanswered, which the walk answers with the item's escape and names (`Interview.unanswered`). Never reached
    on a scripted journey (`j.strict` asserts nothing is unoffered)."""
    by_id = {i.get("itemId"): i for i in items.values()}
    answers = []
    for answer in body.get("answers") or []:
        item = by_id.get(answer.get("itemId")) or {}
        offered = {o.get("optionId") for o in item.get("options") or []}
        offered |= {o.get("optionId") for o in (item.get("plan") or {}).get("options") or []}
        labels = {o.get("optionId"): o.get("label") for o in item.get("options") or []}
        kept, lost = dict(answer), []
        ids = answer.get("optionIds")
        if ids and not all(i in offered for i in ids):
            lost += [i for i in ids if i not in offered]
            kept["optionIds"] = [i for i in ids if i in offered]
        if not lost:
            answers.append(answer)
            continue
        dimension = item.get("dimension")
        pick = next((p for p in person.picks if p.dimension == dimension), None)
        codes = [c for c in (list(pick.codes) if pick else []) if vs.option_id(token, dimension, c) in lost or c in lost]
        short = len(kept.get("optionIds") or []) < PICKS_NEEDED.get(item.get("control"), 1)
        if short and item.get("control") in NOTHING_ELSE_CARRIES and len(kept.get("optionIds") or []) == 1:
            # one of the two kept: the first pick and *Nothing else* carry it (keel-cloud 158: stored as the one code)
            kept["chip"], short = vs.NOTHING_ELSE_CHIP, False
        j.findings.append({"what": f"{person.person}: {dimension} -- the entry's pick {', '.join(map(str, codes)) or lost} "
                                   "is not offered on the page; sent as written without it, never swapped "
                                   + ("(the item is left to its escape: the control cannot carry what remains)"
                                      if short else "(the first pick kept, then Nothing else)"
                                      if kept.get("chip") == vs.NOTHING_ELSE_CHIP else "(the other picks kept)"),
                           "served": [labels.get(o.get("optionId")) for o in item.get("options") or []]})
        if not short:
            answers.append(kept)
    return {**body, "answers": answers}


def _normal_body(body: dict) -> dict:
    """A response body with its order taken out -- answers by item, ids as sets -- and keel-web's
    one deprecated constant (`pilotOptIn: false`) dropped, so two bodies compare on what they say."""
    # spec 051: the follow-up is held on its own (`_hold_the_follow_up`), against the harness's walk
    out = {k: v for k, v in body.items() if k not in ("answers", "pilotOptIn", "followUp", "followUps")}
    answers = {}
    for answer in body.get("answers") or []:
        a = dict(answer)
        if "optionIds" in a:
            a["optionIds"] = sorted(a["optionIds"])
        if "costTotal" in a and a["costTotal"].get("value") is not None:
            a["costTotal"] = {**a["costTotal"], "value": round(float(a["costTotal"]["value"]), 4)}
        answers[a.pop("itemId")] = a
    out["answers"] = answers
    return out


def _read(j: Journey, person) -> None:
    """The person's answer is read when this person wrote a story the reader is shown; nobody else's answer queues a
    reading (a gate no, a chip, the decision-maker's link).

    **Since keel-cloud 095 (DRIFT #84 resolved for Keel's door)** a Keel's-door project reads every answer on arrival:
    the journey presses nothing, waits for the newest batch -- the arrival's, which it did not start -- and any after
    it to be DONE, and a `POST readings` of its own is refused 409 (`READING_IN_PROGRESS` while it runs,
    `NOTHING_TO_READ` once all is read). **On the founder's own AI with the agent connected before the answers**
    nothing reads on arrival (095 judgement call 14: the own door reads at its next connect or on the founder's own
    `POST readings`), so the founder's session asks for the reading on the wire -- the call People's button made --
    exactly as before (spec 044 call 151). Spec 101 FR-1: on money alone nobody is read -- no gate is served, so no
    story is typed (`vs.read_owed`)."""
    if not vs.read_owed(j.entry, person.person):
        return
    door = (j.get("/v2/me") or {}).get("aiPath")
    if door == "KEEL":
        _read_on_arrival(j, person)
        return
    with _step(j, f"{person.person}'s answer: on their own AI with the agent connected nothing reads on arrival "
                  "(keel-cloud 095 call 14), so the founder's session asks for the reading on the wire",
               party="founder", kind="note") as h:
        deadline = time.monotonic() + 45 * j.patience
        while True:
            status, started = j.call("POST", j.project("/readings"), {}, ok=(201, 409))
            if status == 201:
                break
            if time.monotonic() > deadline:
                raise AssertionError(f"{person.person}'s answer never reached a reading: {started}")
            time.sleep(1)
        h.record_wire({"POST": "readings"}, started)
        batch = _batches_done(j, person)
    with _step(j, f"{person.person}'s answer is read, and nothing failed") as h:
        h.record_assert({"status": "DONE", "failed": []}, batch)
        assert batch.get("status") == "DONE", batch
        assert not batch.get("failed"), batch


def _batches_done(j: Journey, person, *, before: set | None = None) -> dict:
    """The newest reading batch, once it -- and any started after it -- is no longer running."""
    deadline = time.monotonic() + 90 * j.patience
    while True:
        batches = j.get(j.project("/readings")) or []
        batch = batches[0] if isinstance(batches, list) and batches else {}
        fresh = batch.get("batchId") not in (before or set())
        if fresh and batch.get("status") not in (None, "RUNNING", "PENDING"):
            return batch
        if time.monotonic() > deadline:
            raise AssertionError(f"{person.person}'s reading never finished: {batch}")
        time.sleep(1)


def _read_on_arrival(j: Journey, person) -> None:
    """keel-cloud 095 FR-A, on Keel's door: the answer is read on its own; the founder presses nothing."""
    with _step(j, f"{person.person}'s answer is read on arrival (keel-cloud 095): the founder presses nothing, the "
                  "newest batch -- one the journey did not start -- and any after it end DONE, and a POST readings "
                  "of the founder's is refused 409 READING_IN_PROGRESS or NOTHING_TO_READ", party="stack") as h:
        batch = _batches_done(j, person)
        status, refused = j.call("POST", j.project("/readings"), {}, ok=(409,))
        h.record_assert({"status": "DONE", "failed": [], "POST readings": [409, "READING_IN_PROGRESS",
                                                                           "NOTHING_TO_READ"]},
                        {"batch": batch, "POST readings": [status, _refusal(refused)]})
        if getattr(j, "retries", 0) and (batch.get("status") != "DONE" or batch.get("failed")):
            # spec 062: on the back-test a reading Keel's AI could not land is a finding, recorded, not the end
            j.findings.append({"what": f"{person.person}'s reading", "batch": batch})
        else:
            assert batch.get("status") == "DONE" and not batch.get("failed"), batch
        assert _refusal(refused) in ("READING_IN_PROGRESS", "NOTHING_TO_READ"), refused


def _refusal(body) -> str | None:
    """A reading's refusal names itself in `rule` (keel-cloud `ReadingRefusal`), a vector refusal in `code`."""
    body = body if isinstance(body, dict) else {}
    return body.get("code") or body.get("rule")


# ----------------------------------------------------------------------------- leg 7: standings

def expected_status(entry, key: str) -> str:
    """The entry's own status for `key`, read through keel-cloud 269 (spec 161 FR-6, `corpus.expected_269`: Frequency on
    the five rows -- always asked, `frequency_fits` retired -- and Current solution not asked)."""
    read = corpus_mod.expected_269(entry.id, entry.expected, registry=getattr(entry, "registry", None)) or {}
    return str(((read.get("standings") or {}).get(key) or {}).get("status") or "").upper()


def _option_counts(raw: str) -> dict[str, int]:
    out = {}
    for part in str(raw).split(","):
        code, _, count = part.strip().partition("=")
        if code:
            out[code.strip()] = int(count)
    return out


def leg_standings(j: Journey) -> None:
    """`GET standings` against the entry, dimension by dimension -- status, drift, n and every count
    the entry records, each `optionCounts` code on the wire's own code -- and every vector's verdict and
    deciding dimension; then the board and the three stage pages, one row's per-person list among them."""
    _await_standings(j)
    dims = {d.get("dimension"): d for v in j.standings.get("vectors") or []
            for d in v.get("dimensions") or []}
    if not j.strict:
        with _step(j, "every vector stands, with a status from keel-cloud's own words on every "
                      "dimension (a live journey: nothing is held to the corpus)") as h:
            statuses = {k: d.get("status") for k, d in dims.items()}
            verdicts = {v.get("vector"): v.get("verdict") for v in j.standings.get("vectors") or []}
            h.record_assert({"vectors": list(VECTORS), "statuses": sorted(STATUS_WORD)},
                            {"verdicts": verdicts, "statuses": statuses})
            assert set(verdicts) == set(VECTORS), verdicts
            assert all(s in STATUS_WORD for s in list(statuses.values()) + list(verdicts.values())), (
                statuses, verdicts)
        _board(j)
        for vector in VECTORS:
            _vector_page(j, vector)
        return
    hold_standings(j)
    hold_the_chip_people(j)
    _board(j)
    for vector in VECTORS:
        _vector_page(j, vector)


#: keel-cloud 145 FR-5 (`VectorEvidence.endedOn`): the people rows' words where a story chip ended the interview.
ENDED_ON = {"CANT_RECALL": "Couldn't recall one particular {occasion}", "RATHER_NOT_SAY": "Would rather not say"}


def ended_on(chip: str, occasion: str | None) -> str:
    return ENDED_ON[chip].format(occasion=(occasion or "").strip())


def chip_people_faults(standings: dict, people: list, interviews: dict) -> tuple[list, dict]:
    """Spec 076 FR-5 (keel-cloud 145 FR-5): a person whose story chip ended the interview is a Yes on Prevalence, asked
    with no reading on part 1's other lines -- their row there reads *Couldn't recall one particular {occasion}* / *Would
    rather not say*, never for or against -- and never on a solution or money line. Returns (faults, what was read)."""
    faults, seen = [], {}
    rows = [(v.get("vector"), d) for v in standings.get("vectors") or [] for d in v.get("dimensions") or []]
    for person in people:
        if not getattr(person, "ends_on_chip", False):
            continue
        words = ended_on(person.anchor_chip, (interviews.get(person.person) or {}).get("occasion"))
        mine = {d.get("dimension"): next((p for p in d.get("people") or [] if p.get("personName") == person.person),
                                         None) for _, d in rows}
        seen[person.person] = {"words": words, "rows": {k: (v or {}).get("readAs") for k, v in mine.items() if v}}
        problem = [d.get("dimension") for vector, d in rows if vector == "PROBLEM"
                   and d.get("dimension") != "problem.prevalence" and d.get("status") != "LEFT_OUT"]
        for key in problem:
            if mine.get(key) is None or mine[key].get("readAs") != words:
                faults.append({person.person: key, "read": (mine.get(key) or {}).get("readAs"), "want": words})
        for vector, d in rows:
            if vector != "PROBLEM" and mine.get(d.get("dimension")) is not None:
                faults.append({person.person: d.get("dimension"), "listed past part 1": mine[d.get("dimension")]})
    return faults, seen


def hold_the_chip_people(j: Journey) -> None:
    """Spec 076 FR-5: every person whose story chip ended their interview, on the wire's people rows."""
    if not any(getattr(p, "ends_on_chip", False) for p in j.people):
        return
    faults, seen = chip_people_faults(j.standings, j.people, j.interviews)
    with _step(j, "a story chip ended the interview: the person's part-1 rows read Couldn't recall one particular "
                  "{occasion} / Would rather not say, and no solution or money line lists them (keel-cloud 145 FR-5)",
               party="stack", kind="assert" if j.strict else "note") as h:
        h.record_assert({"faults": []}, {"faults": faults, "read": seen})
        if j.strict:
            assert not faults, faults
    if faults and not j.strict:
        _found(j, "a story chip ended the interview (keel-cloud 145 FR-5)", faults)


def _await_standings(j: Journey) -> None:
    """The last answer settles a moment after its 2xx (keel-cloud 096: the brief on return): wait until the wire counts
    every invited person as answered before anything is read, so the eyebrow's count is the final one. Spec 100
    (keel-cloud 166 FR-3): a person outside who the study is for is counted apart (`outsideSegment`), never in
    `people.answered`, so the two together are the invited."""
    for _ in range(30):
        standings = j.get(j.project("/standings")) or {}
        people = standings.get("people") or {}
        if not people.get("invited") or people.get("answered") == people.get("invited") \
                or (people.get("answered") or 0) + int(standings.get("outsideSegment") or 0) == people.get("invited"):
            break
        time.sleep(2)
    j.standings = j.get(j.project("/standings")) or {}


def hold_standings(j: Journey) -> None:
    """The entry's own standings and vector verdicts on the wire (strict): status, drift, n and every count it records,
    each `optionCounts` code on the wire's own code; a vector's verdict and its deciding dimension's. Spec 071: S-015
    holds its problem study to the same numbers (`evals/scope_journey.py`)."""
    dims = {d.get("dimension"): d for v in j.standings.get("vectors") or []
            for d in v.get("dimensions") or []}
    expected = j.entry.expected.get("standings") or {}
    with _step(j, "every dimension stands where the entry says it does: status, drift and counts") as h:
        mismatches = []
        for key, want in expected.items():
            got = dims.get(key) or {}
            row: dict = {"dimension": key}
            status = expected_status(j.entry, key)
            if (got.get("status") or "") != status:
                row["status"] = {"wire": got.get("status"), "corpus": status}
            overridden = status != str(want.get("status") or "").upper()
            want_drift = "NONE" if overridden else str(want.get("drift") or "none").upper()
            if (got.get("drift") or "NONE") != want_drift:
                row["drift"] = {"wire": got.get("drift"), "corpus": want_drift}
            if not overridden and status != "LEFT_OUT":
                if "n" in want and int(got.get("n") or 0) != int(want["n"]):
                    row["n"] = {"wire": got.get("n"), "corpus": want["n"]}
                interval = got.get("interval") or {}
                for count in INTERVAL_KEYS:
                    if count in want and interval and int(interval.get(count) or 0) != int(want[count]):
                        row[count] = {"wire": interval.get(count), "corpus": want[count]}
                if "optionCounts" in want:
                    wire_counts = {o.get("code"): int(o.get("count") or 0)
                                   for o in (got.get("choice") or {}).get("optionCounts") or []}
                    for code, count in _option_counts(want["optionCounts"]).items():
                        wire_code = vs.on_the_wire(j.entry, key, code)
                        if wire_counts.get(wire_code, 0) != count:
                            row.setdefault("optionCounts", {})[code] = {
                                "wire": wire_counts.get(wire_code), "wire code": wire_code, "corpus": count}
            if len(row) > 1:
                mismatches.append(row)
        h.record_assert([], mismatches)
        _defer(j, "standings", mismatches)

    with _step(j, "every vector's verdict is the worst of its dimensions, the deciding one's, as the "
                  "entry says (D3: all thirteen decide)") as h:
        verdicts = {v.get("vector"): v for v in j.standings.get("vectors") or []}
        mismatches = []
        for vector, want in (j.entry.expected.get("vector_verdicts") or {}).items():
            got = verdicts.get(vector) or {}
            deciding = (dims.get(want.get("deciding")) or {}).get("status")
            if got.get("verdict") != want.get("verdict") or deciding != want.get("verdict"):
                mismatches.append({"vector": vector, "wire": got.get("verdict"),
                                   "deciding on the wire": deciding, "corpus": want})
        h.record_assert([], mismatches)
        _defer(j, "verdicts", mismatches)


def _defer(j: Journey, what: str, mismatches: list) -> None:
    """A golden number the build moved (spec 064): recorded on its step (the served beside the corpus's) and kept for
    the end of the journey (`Journey.deferred`), so the legs after it still run and name theirs."""
    if mismatches:
        j.deferred.append({"what": what, "mismatches": mismatches})


def _board(j: Journey) -> None:
    """The report's Overview (keel-web 077 FR-2), as the founder opens it after every answer was read: every part of it
    the wire's `StandingsView` drawn (`report_marks.overview_faults` -- the verdict and its line, the ship, the two
    tiles, per stage the pill, the lead lines and every row in the registry's order, the foot, the download live and
    nothing of the old deck). `report_overview` scores the same read again in `leg_report`."""
    board = j.screens["board"] = j.answers.board(j.project_id)
    overview_read(j, "board", board)
    # the page read the standings a moment ago; on the host door a late job (THEMES, a last reading) can settle between
    # the leg's earlier read and the page's, so the expectation is drawn from the standings as they are now
    j.standings = j.get(j.project("/standings")) or j.standings
    with _step(j, "the overview: the verdict, the two tiles and every stage's rows are the wire's cards, drawn "
                  "(keel-web 077)", party="founder") as h:
        want = report_marks.expected_overview(j.standings)
        faults = report_marks.overview_faults(j.standings, board)
        h.record_assert({"faults": [], "overview": want},
                        {"faults": faults, "hero": board["hero"], "tiles": board["tiles"],
                         "panels": {v: {k: p.get(k) for k in ("head", "lead")} for v, p in board["panels"].items()}})
        assert not faults, json.dumps(faults, indent=2, default=str)
    _hold_the_friction_row(j)
    watch_line_failed(j)


#: keel-web 077's too-few words the founder reads before the fifth answer (spec 052 FR-7; the Insights view's by
#: keel-web 079's rule).
TOO_FEW_WORDS = ("Keep interviewing", "Nothing to read into yet", "Not asked yet", "nobody has answered this yet")


def _too_few_answered(j: Journey, n: int) -> None:
    """Spec 052 FR-7, the half that holds only after someone answered: with fewer than five on every card the Insights
    view is *Nothing to read into yet* with the served count (keel-web 079 `insightsStateOf`: Keep interviewing, nobody
    answered or a card too few to call, no box), the Overview *Keep interviewing* with *{n} people have answered.* --
    every word the wire's drawing."""
    j.standings = j.get(j.project("/standings")) or {}
    board = j.screens["board-four"] = j.answers.board(j.project_id)
    overview_read(j, "board-four", board)
    insights = j.screens["insights-four"] = j.answers.insights(j.project_id)
    with _step(j, f"the report after {n} answers: Keep interviewing, and the Insights view Nothing to read into yet "
                  "(spec 052 FR-7)", party="founder") as h:
        faults = report_marks.overview_faults(j.standings, board) + report_marks.insight_faults(
            j.standings, insights, strict=j.strict, names=report_marks.names_of(j.standings))
        h.record_assert({"faults": [], "verdict": TOO_FEW_WORDS[0], "insights": TOO_FEW_WORDS[1]},
                        {"faults": faults, "verdict": board["hero"]["verdict"], "insights": insights.get("empty"),
                         "thin": report_marks.thin(j.standings)})
        assert not faults, json.dumps(faults, indent=2, default=str)
        assert board["hero"]["verdict"] == TOO_FEW_WORDS[0], board["hero"]
        # spec 064 FR-8a (keel-cloud 119 / keel-web 095): a typed follow-up draws its card even with too few answers
        # to call, so the empty state is required only when nobody has typed a word yet
        if insights.get("boxes"):
            assert all(b.get("concern") or b.get("head") for b in insights["boxes"]), insights["boxes"]
        else:
            assert TOO_FEW_WORDS[1] in (insights.get("empty") or ""), insights.get("empty")


def _too_few(j: Journey, when: str) -> None:
    """Spec 052 FR-7 (widening 044's *None yet* read): before the fifth answer the report is the too-few state --
    *Keep interviewing*, the price tile *Not asked yet*, *nobody has answered this yet* on every commercial row not left
    out (a left-out one reads its served line, keel-web 077 call 8), and the
    Insights view's empty state -- every word the wire's drawing (`overview_faults`, `insight_faults`). Before anyone
    answered the verdict is Keep interviewing and `pilot.finished` 0, so keel-web 079 draws *Nothing to read into yet*
    with *0 people have answered* there (design §4.2's rule; DRIFT #93 closed, call 4 back to it by the amendment of
    2026-10-17 (b)), as after the fourth answer (`_too_few_answered`; call 5)."""
    board = j.screens["board-too-few"] = j.answers.board(j.project_id)
    overview_read(j, "board-too-few", board)
    insights = j.screens["insights-too-few"] = j.answers.insights(j.project_id)
    with _step(j, f"the report {when}: Keep interviewing, Not asked yet on the price tile, nobody has answered this "
                  "yet on every commercial row, and the Insights view's empty state (spec 052 FR-7)",
               party="founder") as h:
        faults = report_marks.overview_faults(j.standings, board) + report_marks.insight_faults(
            j.standings, insights, strict=j.strict, names=report_marks.names_of(j.standings))
        rows = [r.get("text") for r in board["panels"]["COMMERCIAL"]["rows"]]
        h.record_assert({"faults": [], "words": list(TOO_FEW_WORDS)},
                        {"faults": faults, "verdict": board["hero"]["verdict"], "price": board["tiles"]["price"],
                         "commercial rows": rows, "insights": insights.get("empty")})
        assert not faults, json.dumps(faults, indent=2, default=str)
        assert board["hero"]["verdict"] == TOO_FEW_WORDS[0], board["hero"]
        assert insights.get("empty"), "no empty state before anyone answered"
        assert TOO_FEW_WORDS[1] in insights["empty"], insights["empty"]
        assert TOO_FEW_WORDS[2] in board["tiles"]["price"]["text"], board["tiles"]["price"]
        # keel-web 077 call 8: a left-out card reads its served line, not *nobody has answered this yet*
        asked = [r.get("text") for r in board["panels"]["COMMERCIAL"]["rows"] if r.get("status") != "LEFT_OUT"]
        assert asked and all(TOO_FEW_WORDS[3] in (r or "") for r in asked), rows


def _vector_page(j: Journey, vector: str) -> None:
    """One stage page: a row per dimension, each status the wire's in keel-web's word (amber where
    left out), the vector's headline the wire's own, on a B2B commercial page the banner naming the
    decision-maker -- and the deciding row opened, its per-person list the wire's people, each read as the
    wire reads them (design §7.1: the people list shows `readAs`)."""
    standing = next(v for v in j.standings.get("vectors") or [] if v.get("vector") == vector)
    rows = standing.get("dimensions") or []
    deciding = (standing.get("deciding") or {}).get("dimension") if isinstance(standing.get("deciding"), dict) \
        else standing.get("deciding")
    if deciding not in {d.get("dimension") for d in rows}:
        deciding = vs.stage_cite(j.entry, vector) if j.strict else None
    opened = next((d for d in rows if d.get("dimension") == deciding and d.get("people")), None) or \
        next((d for d in rows if d.get("people")), None)
    rungs = [d.get("dimension") for d in rows if any(p.get("followUp") for p in d.get("people") or [])]
    # spec 075 FR-2 (keel-cloud 141): Ability to pay's said line read where the row says one
    said_rows = [d.get("dimension") for d in rows if d.get("dimension") == ABILITY and d.get("founderSaid")]
    # spec 076 FR-2 (keel-cloud 145 FR-2): Buyer and payer's said line is the belief's clause after *You said*
    said_rows += [d.get("dimension") for d in rows if d.get("dimension") == BUYER and d.get("founderSaid")]
    page = j.screens[vector] = j.answers.vector_page(j.project_id, vector,
                                                     open_row=(opened or {}).get("dimension"),
                                                     follow_up_rows=rungs, said_rows=said_rows)
    with _step(j, f"the {vector.lower()} page: every dimension reads the wire's status in keel-web's "
                  "word, and one row's people are the wire's, each as it was read",
               party="founder") as h:
        mismatches = []
        for d in rows:
            key = d.get("dimension")
            row = page["rows"].get(key) or {}
            # keel-web 106 FR-3 (keel-cloud 128 FR-8, spec 068 FR-4): a bar line's amber reads *Did not hold* past the
            # bar (Purchase friction's held fear *Holding up*), never *People disagree*
            word = brief_facts_mod.bar_words(key, d)
            if not row.get("status", "").startswith(word):
                mismatches.append({"dimension": key, "screen": row.get("status"), "want": word})
            if d.get("status") == "LEFT_OUT" and not row.get("amber"):
                mismatches.append({"dimension": key, "screen": "not amber", "want": "amber"})
        people = [{"name": p.get("personName"), "readAs": p.get("readAs")} for p in (opened or {}).get("people") or []]
        h.record_assert({"headline": standing.get("headline"), "mismatches": [], "people": people},
                        {"headline": page["headline"], "mismatches": mismatches,
                         "rows": page["rows"], "people": page["people"], "opened": page["open_row"]})
        assert page["headline"] == standing.get("headline"), (page["headline"], standing.get("headline"))
        assert len(page["rows"]) == len(rows), page["rows"]
        assert not mismatches, json.dumps(mismatches, indent=2)
        assert page["people"] == people, (page["people"], people)
        assert page["keel_bars"] == 0, "a stage page draws Keel's bar (keel-web 067: page two alone)"
        if opened is not None:
            assert people, opened
        if vector == "COMMERCIAL" and vs.is_b2b(j.entry):
            # spec 064 FR-6 (keel-cloud 123 FR-10): the banner says the decider's title, the role where none was sent
            words = {str(j.founder.decider.get(k) or "").lower() for k in ("title", "role")} - {""}
            assert any(w in page["decider_banner"].lower() for w in words), (page["decider_banner"], words)
    stage_band(j, vector)
    if ABILITY in said_rows:
        _hold_the_ability_line(j, next(d for d in rows if d.get("dimension") == ABILITY), page)
    if BUYER in said_rows:
        _hold_the_buyer_line(j, next(d for d in rows if d.get("dimension") == BUYER), page)
    if rungs:
        with _step(j, f"the {vector.lower()} page: every person who answered the follow-up shows it under their name, "
                      "One more thing · {rung}: \"...\" (design §5.4, spec 052 FR-8; keel-web 126 FR-5)",
                 party="founder") as h:
            want = {d.get("dimension"): [{"name": p.get("personName"), "line": follow_up_line(d.get("name"),
                                                                                              p.get("followUp"))}
                                         for p in d.get("people") or [] if p.get("followUp")]
                    for d in rows if d.get("dimension") in rungs}
            have = {k: [x for x in v if x.get("line")] for k, v in (page.get("follow_ups") or {}).items()}
            h.record_assert(want, have)
            for key, lines in want.items():
                drawn = {x["name"]: report_marks.ov.norm(x["line"]) for x in have.get(key) or []}
                for line in lines:
                    assert drawn.get(line["name"]) == report_marks.ov.norm(line["line"]), (key, line, drawn)
                assert len(drawn) == len(lines), (key, drawn, lines)


ABILITY = "commercial.ability_to_pay"
#: keel-cloud 141 FR-1: the four readings Keel derives Ability to pay by, after *Keel reads* (FREE is the founder's own).
KEEL_READINGS = ("your price as paid out of the gain", "your price against what the problem costs them today",
                 "your price as paid only from what comes back", "your price against where the money would come from")


def budget_bars_faults(row: dict, drawn_bars: list, row_text: str, b2b: bool) -> list:
    """Spec 076 FR-1 (keel-cloud 145 FR-1, keel-web 127 FR-5): on Ability to pay read off the budget question -- its said
    line the counts sentence alone -- the served `choice.founderCodes` are the budget supports among the options and
    each of those options `founderNamed`; the page draws exactly those bars on and the rest muted; no *which you didn't
    name* on the row. [] where the row is read another way (nothing to hold here)."""
    if (row.get("founderSaid") or "") != vs_screens.COUNTS_SENTENCE[b2b]:
        return []
    choice = row.get("choice") or {}
    options = choice.get("optionCounts") or []
    supports = [o.get("code") for o in options if o.get("code") in vs_screens.BUDGET_SUPPORTS]
    faults = []
    if sorted(choice.get("founderCodes") or []) != sorted(supports):
        faults.append({"founderCodes": choice.get("founderCodes"), "want": supports})
    named = [o.get("code") for o in options if o.get("founderNamed")]
    if sorted(named) != sorted(supports):
        faults.append({"founderNamed": named, "want": supports})
    want_drawn = [{"label": o.get("label"), "muted": o.get("code") not in vs_screens.BUDGET_SUPPORTS} for o in options]
    if [{"label": b.get("label"), "muted": b.get("muted")} for b in drawn_bars or []] != want_drawn:
        faults.append({"bars drawn": drawn_bars, "want": want_drawn})
    if vs_screens.DIDNT_NAME in (row_text or ""):
        faults.append({"sub-line": vs_screens.DIDNT_NAME})
    return faults


def _hold_the_ability_line(j: Journey, row: dict, page: dict) -> None:
    """Spec 075 FR-2 (keel-cloud 141 FR-1, FR-2): Ability to pay's said line on the money page is the served
    `founderSaid`, and a reading Keel derived is said as Keel's -- *Keel reads your price ...* -- never *You said your
    price ...*. Spec 076 FR-1 (keel-cloud 145 FR-1): read off the budget question, the said line is the counts sentence
    alone (B2B or consumer), and its bars say which answers count (`budget_bars_faults`)."""
    said = row.get("founderSaid") or ""
    drawn = (page.get("said") or {}).get(ABILITY)
    counts = vs_screens.COUNTS_SENTENCE[vs.is_b2b(j.entry)]
    with _step(j, "the money page: Ability to pay's said line is Keel's reading, never You said -- and off the budget "
                  "question the counts sentence alone, its supports drawn on (keel-cloud 141, 145 FR-1)",
               party="founder") as h:
        faults = budget_bars_faults(row, (page.get("bars") or {}).get(ABILITY), (page.get("row_text") or {}).get(
            ABILITY), vs.is_b2b(j.entry))
        h.record_assert({"drawn": said, "budget": said == counts, "faults": []},
                        {"drawn": drawn, "founderSaid": said, "choice": row.get("choice"),
                         "bars": (page.get("bars") or {}).get(ABILITY), "faults": faults})
        assert report_marks.ov.norm(drawn) == report_marks.ov.norm(said), {"drawn": drawn, "served": said}
        assert not any(said.startswith("You said " + r) for r in KEEL_READINGS), said
        assert not said.startswith("Keel reads your price against where the money would come from."), said
        assert not faults, faults


BUYER = "commercial.buyer_payer_alignment"


def buyer_said(entry) -> str:
    """keel-cloud 145 FR-2 (`StandingsAssembler.said`): Buyer and payer's said line -- the belief's clause after *You
    said*, never the picked label alone: *You said the CEO has to agree.*; with *Nobody else* tested *You said nobody
    else has to agree.*"""
    tested = entry.tested(BUYER) or {}
    who = "nobody else" if tested.get("code") == vs.NOBODY_ELSE[0] else chain_mod.the_role(tested.get("label") or "")
    return f"You said {who} has to agree."


def _hold_the_buyer_line(j: Journey, row: dict, page: dict) -> None:
    """Spec 076 FR-2 (keel-cloud 145 FR-2): Buyer and payer's said line on the money page is the served `founderSaid`,
    drawn as served -- the belief's clause after *You said* with the role taking its *the* (*You said the CEO has to
    agree.*), never the picked label alone."""
    said = row.get("founderSaid") or ""
    drawn = (page.get("said") or {}).get(BUYER)
    with _step(j, "the money page: Buyer and payer's said line is the belief after You said (keel-cloud 145 FR-2)",
               party="founder") as h:
        h.record_assert({"drawn": buyer_said(j.entry)}, {"drawn": drawn, "founderSaid": said})
        assert report_marks.ov.norm(drawn) == report_marks.ov.norm(said), {"drawn": drawn, "served": said}
        assert said == buyer_said(j.entry), {"served": said, "want": buyer_said(j.entry)}


def follow_up_line(rung: str, text: str) -> str:
    """keel-web's per-person follow-up line on a stage page (design §5.4): *One more thing · {rung}: "{text}"*
    (`followUpLine`, keel-web 126 FR-5; *One last thing* before)."""
    return f"{report_marks.ONE_MORE_THING} · {rung}: \u201c{text}\u201d"


# -------------------------------------------------------------------------------- leg 8: the report

def expected_cards(j: Journey) -> list[dict]:
    """The entry's cards (keel-cloud 089 FR-001) as `instructions/brief_facts.py` reads them -- the reading
    spec 040's DRY compare proved equal to keel-cloud's own `BriefFactsCorpusTest` -- with the one
    dimension this journey had to leave out read as left out (D-1)."""
    standings = (j.entry.expected or {}).get("standings") or {}
    cards = []
    for dimension in j.registry.calibrated(j.entry.b2b()):
        standing = standings.get(dimension.key) or {}
        if expected_status(j.entry, dimension.key) == "LEFT_OUT":
            standing = {"status": "LEFT_OUT"}
        # spec 064 FR-4a (keel-cloud 116): Prevalence's line is the founder's clause the journey scripted, in the window
        cards.append(brief_facts_mod.card(_AsServed(j.entry), dimension, standing, clause=vs.event_past(j.entry)))
    return cards


class _AsServed:
    """The entry with its Adoption friction tested item as the scripted walk served it: spec 154 FR-0 (keel-cloud 245
    FR-2, K8 strict) -- the scripted ASKED stub writes every row's condition (`vs.adoption_condition`, the entry's own
    else the step's), so the conditional yes is served *Only if {condition}* and the card says it (keel-cloud 198 FR-9's
    `onlyIfWords`). Everything else is the entry's."""

    def __init__(self, entry):
        self._entry = entry

    def __getattr__(self, name):
        return getattr(self._entry, name)

    def tested(self, key: str):
        item = self._entry.tested(key)
        if key == vs.ADOPTION_KEY and item and not (item.get("condition") or item.get("only_if")):
            return {**item, "condition": vs.adoption_condition(item)}
        return item


def _card(card: dict) -> dict:
    return {k: card.get(k) for k in brief_facts_mod.CARD_FIELDS} | {
        "statusWords": str(card.get("statusWords") or "").split(" · ", 1)[0]}


def leg_report(j: Journey, *, timeout_s: float = 60) -> None:
    """The report over the same standings, **on the wire** (`GET standings`, keel-cloud 104, contract 19): on the
    scripted journeys every dimension's card is the entry's own (number, line, status), each stage's `broke` the
    entry's deciding dimension where the stage broke, each stage's `notAsked`, the pilot the entry's sign-ups over
    everyone who answered, and the price median the entry's own (`brief_facts.price_median_for`) -- at
    `StandingsView.priceMedian` and `facts.commercial.priceMedian` alike. Then keel-web 077's three views and the
    binding are read and the five report marks scored over them (`_score_report`). On a live journey nothing is held
    to the corpus and the Insights view is held for shape only (FR-9)."""
    standings = j.standings = j.get(j.project("/standings")) or {}
    facts = standings.get("facts") or {}
    with _step(j, "the standings carry the report's parts (contract 19): facts, pilot, priceMedian (present, maybe "
                  "null), pilotPeople, insights -- and no brief") as h:
        keys = sorted(standings)
        h.record_assert({"has": ["facts", "insights", "pilot", "pilotPeople", "priceMedian"], "no": ["brief"]}, keys)
        assert {"facts", "insights", "pilot", "pilotPeople", "priceMedian"} <= set(standings), keys
        assert "brief" not in standings, keys
    if j.strict and j.registry is not None:
        with _step(j, "the report's cards are the entry's own, one a dimension: number, line, status") as h:
            want_cards = [_card(c) for c in expected_cards(j)]
            have_cards = [_card(c) for c in facts.get("cards") or []]
            h.record_assert(want_cards, facts.get("cards"))
            _defer(j, "cards", [{"wire": w, "corpus": c} for w, c in zip(have_cards, want_cards) if w != c]
                   + ([{"wire": len(have_cards), "corpus": len(want_cards)}] if len(have_cards) != len(want_cards)
                      else []))
        with _step(j, "each stage broke where the entry's verdict is a called failure, on its deciding "
                      "dimension") as h:
            want_broke = {v: vs.broke_key(j.entry, v) for v in VECTORS}
            have_broke = {v: ((facts.get(v.lower()) or {}).get("broke") or {}).get("key") for v in VECTORS}
            h.record_assert(want_broke, have_broke)
            _defer(j, "broke", [] if have_broke == want_broke else [{"wire": have_broke, "corpus": want_broke}])
        with _step(j, "each stage's notAsked is the entry's, in keel-cloud 091's one house style (FR-F3)") as h:
            want_not = {v: expected_not_asked(j, v) for v in VECTORS}
            have_not = {v: [{k: n.get(k) for k in ("key", "name", "why")}
                            for n in (facts.get(v.lower()) or {}).get("notAsked") or []] for v in VECTORS}
            h.record_assert(want_not, have_not)
            assert have_not == want_not, json.dumps({"wire": have_not, "corpus": want_not}, indent=2)
        with _step(j, "the pilot: the entry's sign-ups over everyone who answered, per link -- in the facts and on "
                      "the standings") as h:
            want_pilot = brief_facts_mod.pilot_for(j.entry)
            h.record_assert(want_pilot, {"facts": facts.get("pilot"), "standings": standings.get("pilot")})
            _defer(j, "pilot", [] if facts.get("pilot") == want_pilot == standings.get("pilot") else [
                {"facts": facts.get("pilot"), "standings": standings.get("pilot"), "corpus": want_pilot}])
        with _step(j, "what they would pay: the entry's price median -- the highest edge half or more chose at or "
                      "above (keel-cloud 104 FR-1) -- at StandingsView.priceMedian and facts.commercial alike") as h:
            want = brief_facts_mod.price_median_for(j.entry)
            served = standings.get("priceMedian")
            have = {k: served.get(k) for k in brief_facts_mod.PRICE_MEDIAN_FIELDS} if isinstance(served, dict) \
                else served
            h.record_assert(want, {"standings": served, "facts": (facts.get("commercial") or {}).get("priceMedian")})
            assert have == want, (served, want)
            assert served == (facts.get("commercial") or {}).get("priceMedian"), (served, facts.get("commercial"))
    _score_report(j)


#: Spec 053 FR-3d (design D19: no founder page shows a pound): what may never appear on a page a corpus journey reads,
#: now that every corpus entry is a US entry in dollars (corpus revision 12). Moved here from S-007, whose own sweep
#: it was (the only US market until revision 12).
OTHER_CURRENCIES = ("£", "€", "GBP", "EUR")

#: The views `report_record` reads, which every corpus journey draws -- the sweep must have read each.
REPORT_VIEWS = ("board", "insights", "pilot", "printed")


def currency_leaks(screens: dict) -> dict:
    """`{page: [the other currencies its drawn text carries]}` over every page in `screens` that drew any."""
    pages = {name: (drawn.get("text") if isinstance(drawn, dict) else None) or ""
             for name, drawn in screens.items()}
    leaks = {name: [c for c in OTHER_CURRENCIES if c in text] for name, text in pages.items()}
    return {name: found for name, found in leaks.items() if found}


def leg_one_currency(j: Journey) -> None:
    """Spec 053 FR-3d (judgement call 3): an assertion in every corpus journey, not a mark. After the report, none of
    `OTHER_CURRENCIES` in any text `j.screens` drew -- the founder screens, the stage pages, the three views and the
    binding -- and the project's market is the entry's (`market` as the corpus records it: US, en-US, its region).
    A pound on a page after keel-web 078 is DRIFT #95 (spec 053 FR-6), never a tolerance here."""
    want = {"country": (j.entry.market or {}).get("country"), "region": (j.entry.market or {}).get("region"),
            "language": (j.entry.market or {}).get("language")}
    with _step(j, f"{j.entry.id}: the project's market is the entry's own -- {want['country']}, "
                  f"{want['language']}, region {want['region'] or 'none'}") as h:
        market = (j.get(j.project("/overview")) or {}).get("market") or {}
        if market.get("kind") == "OTHER":
            # keel-cloud 122 FR-4: a country the markets table has not met is served in English (21-codyco, DE)
            want = {**want, "language": "en"}
        have = {"country": market.get("country"), "region": market.get("region") or None,
                "language": market.get("language")}
        h.record_assert(want, have)
        assert have == want, (have, want)
    with _step(j, "no pound or euro reaches any page the founder reads, the report's three views and its binding "
                  "included (design D19)", party="founder") as h:
        leaks = currency_leaks(j.screens)
        own = ((j.get(j.project("/overview")) or {}).get("market") or {}).get("currencySymbol")
        if own and own != "$":
            # keel-cloud 122 FR-4: an *Another country* market is served in its own currency (21-codyco, euros); D19's
            # rule is that no OTHER currency reaches the founder, so the market's own symbol is not a leak
            leaks = {name: [s for s in symbols if s != own] for name, symbols in leaks.items()}
            leaks = {name: symbols for name, symbols in leaks.items() if symbols}
        read = sorted(name for name, drawn in j.screens.items()
                      if isinstance(drawn, dict) and (drawn.get("text") or "").strip())
        h.record_assert({"leaks": {}, "read": list(REPORT_VIEWS)}, {"leaks": leaks, "read": read})
        missing = [name for name in REPORT_VIEWS if name not in read]
        assert not missing, f"the sweep read no text on {missing}, so it swept nothing there"
        assert not leaks, leaks


def _invitations(j: Journey) -> dict:
    """`{invitationId: {name, email, source}}` off the register (the names the quotes and the pilot rows carry)."""
    rows = (j.get(j.project("/invitations")) or {}).get("invitations") or []
    return {(r.get("invitationId") or r.get("id")): {"name": r.get("personName"), "email": r.get("email"),
                                                      "source": r.get("source")}
            for r in rows if r.get("invitationId") or r.get("id")}


def report_record(j: Journey) -> dict:
    """The record `evals/report_marks.py` scores: the wire, the three views and the binding as drawn, the stage pages'
    text, the register's names, and the people the walks opted in (the corpus people who tick the box)."""
    invitations = _invitations(j)
    by_name = {v["name"]: k for k, v in invitations.items()}
    record = {
        "standings": j.standings, "strict": j.strict, "project": (j.standings or {}).get("name"),
        "date": report_marks.day_words((j.standings or {}).get("asOf")),
        "invitations": invitations,
        "opted_in": [by_name[p.person] for p in j.people if getattr(p, "pilot_opt_in", False) and p.person in by_name]
        if j.strict else None,
        "stage_pages": {v: (j.screens.get(v) or {}).get("text") or "" for v in VECTORS},
    }
    if record["opted_in"] is None:
        del record["opted_in"]
    record["overview"] = j.screens.get("board") or j.answers.board(j.project_id)
    record["insights"] = j.screens["insights"] = j.answers.insights(j.project_id)
    record["pilot"] = j.screens["pilot"] = j.answers.pilot(j.project_id)
    record["binding"] = j.screens["printed"] = j.answers.brief(j.project_id, printed=True)
    return record


def _score_report(j: Journey) -> dict:
    """The five report marks over the journey's record, written into the bundle (`report.json`,
    `report-marks.json`); the journey fails on any owed mark unmet."""
    from pathlib import Path                                  # noqa: PLC0415
    record = report_record(j)
    _hold_the_consumer_words(j, record.get("overview"), record.get("insights"))
    card = j.report_card = report_marks.scorecard(record)
    run_dir = Path(j.recorder.run_dir)
    (run_dir / "report.json").write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
    (run_dir / "report-marks.json").write_text(json.dumps(card, indent=2, default=str) + "\n", encoding="utf-8")
    require = report_marks.owed(record)
    with _step(j, f"report marks v{report_marks.REPORT_MARKS_VERSION} (spec 052): {card['met']} of {card['measured']} "
                  f"met ({', '.join(require) or 'none'} owed; {', '.join(card['unmeasured']) or 'none'} unmeasured)",
               party="stack") as h:
        owed = {c["mark"]: c for c in card["checks"] if c["mark"] in require}
        h.record_assert({m: True for m in require}, {m: {"ok": c["ok"], "detail": c["detail"]}
                                                     for m, c in owed.items()})
        unmet = [m for m, c in owed.items() if not (c["measured"] and c["ok"])]
        assert not unmet, {m: owed[m] for m in unmet}
    return card


def expected_not_asked(j: Journey, vector: str) -> list[dict]:
    """`BriefFacts.<stage>.notAsked` as `instructions/brief_facts.py` reads the entry (keel-cloud 089 FR-002, 091
    FR-F3's house style), with the dimension this journey had to leave out read as left out (D-1)."""
    out = []
    b2b = j.entry.b2b()
    for d in j.registry.slice(vector):
        if d.b2b_only and not b2b:
            out.append({"key": d.key, "name": d.name, "why": brief_facts_mod.NOT_ASKED_WHY[d.key]})
        elif expected_status(j.entry, d.key) == "LEFT_OUT":
            out.append({"key": d.key, "name": d.name, "why": brief_facts_mod.LEFT_OUT_LINE})
        elif d.b2b_link_only and not b2b:
            out.append({"key": d.key, "name": d.name, "why": brief_facts_mod.NOT_ASKED_WHY[d.key]})
    return out


# ------------------------------------------------------------------------------------- the whole

# --------------------------------------------------------------------------- the feedback marks

def feedback_record(j: Journey) -> dict:
    """Spec 046: the record `evals/feedback_marks.py` scores -- the lists Keel drafted (FM1) with the role words keel-cloud
    exported (`common.role_words`) and the founder's own words, Importance's drafts and saved list (FM2), and what the
    legs kept for FM4-FM6 (the idea, the AI flow, the typed fields; FM3's base query went with the contacts leg, spec
    150)."""
    record = {k: v for k, v in j.feedback.items() if k not in ("lists", "importance_probe", "importance_typed")}
    lists = list(j.feedback.get("lists") or [])
    if lists:
        common = getattr(j.registry, "common", None) or {}
        record["lists"] = lists
        record["role_words"] = list(common.get("role_words") or [])
        record["founder_text"] = {
            "context": dict(j.founder.context_fields),
            "problem_seed": j.founder.problem_seed, "solution_seed": j.founder.solution_seed,
            "persona_roles": [j.founder.context_fields.get("actor")] + (
                [j.founder.decider["role"]] if j.founder.decider.get("role") else [])}
    key = "problem.importance"
    drafts = {x["draft"]: x for x in lists if x.get("dimension") == key}
    answer = next((a for v in VECTORS for a in j.founder.calibration[v] if a.dimension == key), None)
    if "first" in drafts and answer is not None and not answer.unsure:
        stored = (j.get(j.project("/plan")) or {}).get("lists") or {}
        named = [part.strip() for part in (answer.text or "").split(";") if part.strip()]
        record["importance"] = {
            "own": vs.founder_list(j.entry, key)["items"][0]["label"],
            "named": named,
            "first_draft": [i["label"] for i in drafts["first"]["items"]],
            "redraft": [i["label"] for i in (drafts.get("answer") or {}).get("items") or []],
            "saved": [i.get("label") for i in (stored.get(key) or {}).get("items") or []],
            "typed": list(j.feedback.get("importance_typed") or []),
            "probe": j.feedback.get("importance_probe")}
    return record


def score_feedback(j: Journey) -> dict:
    """The feedback marks over the journey's record, written into the bundle (`feedback.json`, `feedback-marks.json`);
    the journey fails on any owed mark unmet -- owed being every mark whose subject the record carries."""
    from pathlib import Path                                  # noqa: PLC0415
    record = feedback_record(j)
    card = feedback_marks.scorecard(record)
    run_dir = Path(j.recorder.run_dir)
    (run_dir / "feedback.json").write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
    (run_dir / "feedback-marks.json").write_text(json.dumps(card, indent=2, default=str) + "\n", encoding="utf-8")
    require = feedback_marks.owed(record)
    with _step(j, f"feedback marks v{feedback_marks.FEEDBACK_MARKS_VERSION} (spec 046): {card['met']} of "
                  f"{card['measured']} met ({', '.join(require) or 'none'} owed; "
                  f"{', '.join(card['unmeasured']) or 'none'} unmeasured)", party="stack") as h:
        owed = {c["mark"]: c for c in card["checks"] if c["mark"] in require}
        h.record_assert({m: True for m in require}, {m: {"ok": c["ok"], "detail": c["detail"]}
                                                     for m, c in owed.items()})
        unmet = [m for m, c in owed.items() if not (c["measured"] and c["ok"])]
        assert not unmet, {m: owed[m] for m in unmet}
    return card


def guide_record(j: Journey) -> dict:
    """The guide marks' record (spec 054): what `leg_welcome` read, and every corridor frame the journey read after it
    (`Corridor.frame()["welcome"]`, the sheets over each -- G1's "never returns")."""
    record = {k: v for k, v in j.guide.items() if k != "snippets"}
    # spec 059: a journey that only passed keel-web 088's Interviews sheet by carries no G13 subject (only S-005 judges
    # it); the passes are kept beside the record, and every 059 mark it carries none of is unmeasured with the why
    passed = record.get("interviews")
    if passed is not None and not passed.get("judged"):
        record.pop("interviews")
        record["interviews_passed"] = passed.get("passed") or []
    keys = {m: key for m, key, _ in guide_marks.MARKS}
    absent = {m: guide_marks.SENT_ELSEWHERE_WHY for m in guide_marks.SENT_MARKS if keys[m] not in record}
    if absent:
        record["notes"] = {**absent, **(record.get("notes") or {})}
    frames = [(key, screen.get("frame") or {}) for key, seen in j.framing.items() for screen in seen
              if isinstance(screen, dict) and screen.get("frame")]
    if j.teach is not None:
        # G10: the pills on each question's first screen; G11: the openers over every corridor frame; G6: the report
        # sheet over every Overview read after the first open.
        firsts: dict = {}
        for key, frame in frames:
            firsts.setdefault(key, frame)
        record["explainers"] = {**j.guide["explainers"], "questions": {
            key: {"clip": guide_marks.EXPLAINERS[key], "present": j.teach.present(guide_marks.EXPLAINERS[key]),
                  "pills": frame.get("pills") or []}
            for key, frame in firsts.items() if key in guide_marks.EXPLAINERS}}
        record["openers"] = {**j.guide["openers"], "later": [frame.get("openers") or 0 for _, frame in frames]}
        record["report"] = {**j.guide["report"], "later": [r.get("report_sheet") or 0
                                                           for r in j.guide["overview"]["reads"]]}
    if "welcome" in record:
        record["welcome"] = dict(record["welcome"])
        record["welcome"]["later_frames"] = [(screen.get("frame") or {}).get("welcome")
                                             for seen in j.framing.values() for screen in seen
                                             if isinstance(screen, dict) and screen.get("frame")]
    return record


def _score_guide(j: Journey) -> dict:
    """The guide marks over the journey's record, written into the bundle (`guide.json`, `guide-marks.json`); the
    journey fails on any owed mark unmet -- owed being every mark whose subject the record carries (G4 / G5 only on
    S-005's local journey; elsewhere unmeasured, the record's `notes` saying why)."""
    from pathlib import Path                                  # noqa: PLC0415
    captions_read(j)
    record = guide_record(j)
    card = guide_marks.scorecard(record)
    run_dir = Path(j.recorder.run_dir)
    (run_dir / "guide.json").write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
    (run_dir / "guide-marks.json").write_text(json.dumps(card, indent=2, default=str) + "\n", encoding="utf-8")
    require = guide_marks.owed(record)
    with _step(j, f"guide marks v{guide_marks.GUIDE_MARKS_VERSION} (specs 054, 057, 059, 150): {card['met']} of "
                  f"{card['measured']} "
                  f"met ({', '.join(require) or 'none'} owed; {', '.join(card['unmeasured']) or 'none'} unmeasured; "
                  f"{', '.join(card['not_applicable']) or 'none'} not applicable)",
               party="stack") as h:
        owed = {c["mark"]: c for c in card["checks"] if c["mark"] in require}
        h.record_assert({m: True for m in require}, {"owed": {m: {"ok": c["ok"], "detail": c["detail"]}
                                                              for m, c in owed.items()},
                                                     "why unmeasured": card["why_unmeasured"]})
        unmet = [m for m, c in owed.items() if not (c["measured"] and c["ok"])]
        assert not unmet, {m: owed[m] for m in unmet}
    return card


def run(stack, founder_one, browser, run_dir, *, entry_id: str, slug: str,
        extra: Callable[[Journey], None] | None = None, entry_from: Callable | None = None,
        welcome_walk: bool = False, teaching: bool = False, backtest: Any = None,
        context_edit: bool = False) -> None:
    """The whole scenario. `entry_id` is the only argument that differs between S-005, S-006 and
    S-007. `extra` is the one seam: the thing only *its* entry can say, handed the `Journey`. `entry_from` is S-014's
    (spec 052 FR-7): the entry the journey walks, built from the canon one (`preludes.healthy_entry`) -- the canon's
    bytes are hashed and held unchanged as on every journey. `welcome_walk` is S-005's (spec 054 FR-3): on the local
    profile the welcome's twelve cues are walked through the seam and *Play the welcome again* pressed twice.
    `teaching` is S-005's too (spec 057): it measures G6-G12; every other journey passes keel-web 086's opener and
    report sheets by (`vs_screens.pass_teaching_sheet`, in the corridor and the report's page objects).
    `context_edit` is S-005's too (spec 073 FR-1): the confirmed context re-opened and *Edit* pressed, the fourth of
    keel-web 113's context states (`context_reopened`), after the problem's opener and before its chat.

    `backtest` is spec 062's (`evals/backtest.Backtest`, `make backtest`): the entry is read from the back-test
    directory and walked with `strict=False` (S-012's mode) by a founder who signs up through keel-web's /signup, so
    every job runs on Keel's AI on the local stack -- no runtime, no script. Its camera takes the founder's and one
    person a link's screens, the export runs at the last answer with no verdict gate, the guide and feedback marks
    (S-005/6/7's regressions) are not scored, and `backtest.md` / `backtest.json` are written whatever happens."""
    recorder = Recorder(run_dir)
    web_base = stack.web_base_url
    if backtest is None:
        cell_label = (f"{remote.cell_name()} · corpus {slug} · "
                      f"{time.strftime('%Y-%m-%d', time.gmtime())}")
        founder_one = remote.identity_to_sign_in_as(stack, cell_label, fallback=founder_one)
    try:
        corpus, entry = vs.entry_for(stack.keel_cloud, entry_id, backtest=backtest is not None)
    except (vs.VectorsScriptError, vs.corpus_reader.CorpusError) as refusal:
        import pytest                                       # noqa: PLC0415
        pytest.fail(f"{entry_id}: {refusal}", pytrace=False)
    if entry_from is not None:
        entry = entry_from(entry)
    # spec 071 FR-4: a back-test walked under `--scope` (keel-cloud 133) -- the entry as written is the whole study (ALL)
    scope = getattr(backtest, "scope", None) or "ALL"
    if scope != "ALL":
        entry = dataclasses.replace(entry, scope=scope)
    # spec 106 FR-2: a back-test walked with `PEOPLE=` (seven in a quality cycle) sends the first that many on the
    # person's own link (`vs.study_people`); the decision-makers whole
    people_cap = getattr(backtest, "people", None)
    if people_cap:
        entry = dataclasses.replace(entry, people_cap=int(people_cap))
    started = time.monotonic()
    passed = False
    context = browser.new_context()
    hashes_before = dict(corpus.hashes)
    script = vs.generate(entry) if backtest is None else None
    founder = vs.founder_inputs(entry)
    typed: list = []
    if getattr(backtest, "typos", False) is True:
        # spec 126 FR-2: on the quality walk alone (`TYPOS=1`) the founder types his four fields and two seeds as a person
        # does, with typos; a golden walk and a plain back-test type the entry as recorded
        from harness import typist                                         # noqa: PLC0415
        founder, typed = typist.type_founder(entry, founder)
        backtest.typed = typed
    people = vs.person_inputs(entry)
    inputs = vs.inputs_json(entry, founder, people)
    if typed:
        inputs["typos"] = typed
    write_generated(run_dir, script=script.to_json() if script is not None else None, inputs=inputs)
    journey = None
    # spec 149 FR-5: what ended a walk that did not pass -- the stop is named in `backtest.json` even where it was raised
    # outside any step (cycle 19's 08-fresco and 17-expanse PROBLEM: the calibration's refusal past the retries)
    ended_by: BaseException | None = None
    try:
        exported = contract_mod.export(stack.keel_cloud,
                                       run_dir / ("export" if backtest is None else backtest.contract_dir))
        keys_path = run_dir / "context-keys.json"
        keys_path.write_text(json.dumps(vs.context_keys_for(exported.context_keys), indent=2) + "\n",
                             encoding="utf-8")
        page = context.new_page()
        if getattr(stack, "is_remote", False):
            # Remote: the welcome's 11 MB mp4 delays the load event over the wire (a media element delays load until it
            # has current data); 30 s is not enough on a slow link, and nothing the founder sees waits on it.
            page.set_default_navigation_timeout(90_000)
        journey = open_journey(recorder, page, context, browser, stack, entry, founder, people,
                               script=script, registry=exported.registry, strict=backtest is None,
                               patience=1.0 if backtest is None else backtest.patience)
        journey.stack, journey.founder_identity = stack, founder_one
        journey.scope = scope
        if backtest is None:
            journey.hold_welcome = True
            user_code = _connect(stack, recorder, page, founder_one, web_base, run_dir, keys_path)
            own_ai_door(page, recorder, stack, journey.get, through_the_code_story=bool(user_code))
            lap = _no_lap
        else:
            # spec 062 FR-2: signed up through /signup as the back-test founder (outside `fake-for`): Keel's AI
            journey.founder_identity = backtest.sign_in(journey)
            journey.keels_door = True
            journey.camera = backtest.camera(journey)
            journey.corridor.camera = journey.camera.founder
            lap = backtest.lap

        leg_project(journey)
        lap("leg_project")
        if backtest is None:
            leg_welcome(journey, walk=welcome_walk)
        else:
            backtest.pass_welcome(journey)
        if teaching:
            teaching_start(journey)
        else:
            # spec 057: G6-G12 are S-005's (the founder journey); here the corridor and the report pass the sheets by
            journey.guide.setdefault("notes", {}).update({m: guide_marks.TEACHING_ELSEWHERE_WHY
                                                          for m in guide_marks.TEACHING_MARKS})
        lap("teaching")
        if scope != "ALL":
            # spec 071 FR-4: a study of one scope walks its own corridor and reading (`evals/scope_journey.walk`), then
            # the export as every back-test does; nothing of the whole study's report is read
            from evals import scope_journey                     # noqa: PLC0415 - it imports this module
            scope_journey.walk(journey, lap=lap)
            backtest.after(journey)
            lap("export")
        else:
            leg_context(journey)
            lap("leg_context")
            opener(journey, "PROBLEM")
            if context_edit:
                context_reopened(journey)
            leg_interpret_problem(journey)
            lap("leg_interpret_problem")
            leg_calibrate(journey, "PROBLEM")
            lap("leg_calibrate PROBLEM")
            opener(journey, "SOLUTION")
            leg_interpret_solution(journey)
            lap("leg_interpret_solution")
            leg_calibrate(journey, "SOLUTION")
            lap("leg_calibrate SOLUTION")
            opener(journey, "COMMERCIAL")
            leg_persona(journey)
            lap("leg_persona")
            leg_calibrate(journey, "COMMERCIAL")
            lap("leg_calibrate COMMERCIAL")
            openers_final(journey)
            leg_lock(journey)
            lap("leg_lock")
            leg_invite(journey)
            lap("leg_invite")
            leg_interview(journey)
            lap("leg_interview")
            leg_standings(journey)
            lap("leg_standings")
            leg_report(journey)
            leg_one_currency(journey)
            lap("leg_report and leg_one_currency")
            if extra is not None:
                extra(journey)
            if journey.deferred:
                with recorder.step(f"spec 064: {len(journey.deferred)} golden reading(s) the build moved -- each named on its "
                                   "step, the served beside the corpus's", party="stack", kind="assert") as h:
                    h.record_assert([], journey.deferred)
                    raise AssertionError(json.dumps(journey.deferred, indent=2, default=str)[:20000])
            if backtest is None:
                score_feedback(journey)
                _score_guide(journey)
            else:
                # spec 062 FR-3: the export at the last answer, names kept, no verdict gate (060 FR-3 is golden-only)
                backtest.after(journey)
                lap("export")

        with recorder.step("the corpus hashes exactly as it did when the run began",
                           party="stack", kind="assert") as h:
            try:
                corpus.verify_unchanged()
            except Exception as moved:  # noqa: BLE001
                # spec 062 follow-up (2026-10-22): on the back-test an entry edited under a run (an author at work
                # while the money is spent) is a finding, not the end -- the walk and its transcript are untouched
                if backtest is None:
                    raise
                journey.findings.append({"what": "a back-test entry changed under the run", "refused": str(moved)[:400]})
            h.record_assert(hashes_before, dict(corpus.hashes))
        passed = True
    except BaseException as stop:
        ended_by = stop
        raise
    finally:
        if backtest is not None:
            # spec 062 FR-4: the transcript, from the recorder's captures and the wire, before the session closes
            backtest.finish(journey, passed=passed, failed_step=recorder.failed_step, ended_by=ended_by)
        context.close()
        finalize_run(run_dir, slug=slug, facts=corpus_facts.vectors_facts_for(entry),
                     passed=passed, failed_step=recorder.failed_step,
                     duration_s=time.monotonic() - started)
        print(f"\nrun bundle: {run_dir}")


def _no_lap(_name: str) -> None:
    """`run()`'s lap on every journey but the back-test's, which records each leg's wall time (spec 062 FR-4.5)."""


def _connect(stack, recorder, page, founder_one, web_base, run_dir, keys_path) -> str | None:
    """The runtime on this entry's script, then the founder signed in through the door the runtime's
    code opens (unchanged from the classic journeys: the runtime starts BEFORE the founder signs
    in, because keel-cloud decides the account's AI from the door it was created through)."""
    auth = Auth(page, recorder, web_base)
    if stack_runtime.status(stack).get("running"):
        stop_runtime(stack, recorder)
    if stack.is_remote:
        with recorder.step("the runtime home is put back the way `make up` leaves it",
                           party="stack", kind="protocol") as h:
            stack_runtime.reset(stack)
            h.record_wire({"home": str(stack_runtime.home_dir(stack))},
                          {"after": stack_runtime.status(stack)})
    result = start_runtime_via_skill(stack, recorder, env_extra={
        "KEEL_SCRIPT": str(run_dir / "script.json"),
        "KEEL_CONTEXT_KEYS": str(keys_path)})
    user_code = result.get("user_code")
    if result.get("outcome") == "authorization_started" and user_code:
        auth.sign_in_with_code(founder_one, user_code)
        connect = Connect(page, recorder)
        connect.open(result["verification_uri"])
        connect.approve()
        connect.wait_for_connected(timeout_s=30)
        connect.go_to_projects()
    else:
        # **No code, so no code story.** The runtime reconnected on a credential the home already
        # held, which is what a local profile does; `ai_path` is immutable, so this sign-in cannot
        # move it either way, and the ordinary door is what a returning founder uses.
        with recorder.step("no device code: the runtime reconnected on the credential its "
                           "home already held, so this founder signs in as a returning one",
                           party="stack", kind="note") as h:
            h.record_wire({"outcome": result.get("outcome")},
                          {"user_code": user_code,
                           "why it does not decide a door": (
                               "keel-cloud reads the door only on the branch that CREATES "
                               "the account (keel-cloud spec 044 FR-014); a returning "
                               "founder keeps whatever their row already says")})
        auth.sign_in(founder_one)
    Landing(page, recorder, web_base).visit()
    return user_code
