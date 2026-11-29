"""Spec 179 -- the mirror of keel-cloud 295 and 296 (contracts 106, 107): the money link heard plainly, one fee if it
fixed this issue. FR-1 the sacrifice question's final frames on both links (the sheet's 36 seeds x 2, the founder's
table's 23 cases, the 17 commercial-chain fixtures), the label naming the unit on both links, the founder's question,
the mode words, the belief's *extra*. FR-2 the one-fee price stem on every link (the page of record's 37 cases x 2),
the amortization per shape, the bands and the floor, the founder's `askedAs` words, the brief's price line, a two-step
pick read as the one fee, `unit_of` on the new stems. FR-3 the CHECK clip in the orb's set, `WINDOW_MISSING` on the lock,
the band words said back, Importance's *those two*, the judge's two rules. FR-4 the cards refreshed and the digest moved.
Every line here is keel-cloud's own (`TheSacrificeQuestionInPlainWordsTest`, `OneFeeStemCorpusTest`,
`AmortizedPriceTest`, `TheMoneyLinkHeardPlainlyTest` at keel-cloud-docs `6a75dbdd`) -- nothing paid, no stack."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest
import yaml

from evals import feedback_marks
from evals import interviewer_leg as il
from evals import interviewer_marks as im
from harness import follow_ups as fu
from harness import interviewer_fake as fake
from harness import vectors_screens as vs_screens
from harness import vectors_script as vs
from instructions import brief_facts as brief_mod
from instructions import chain as chain_mod
from instructions import corpus as corpus_mod
from quality import cards
from stack.config import load_config

CONFIG = load_config(validate=False)
CLOUD = Path(CONFIG.keel_cloud)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"
FIXTURES = CLOUD / "src" / "test" / "resources" / "commercial-chain"
CONTRACT_179 = 107


def _need(path: Path) -> Path:
    if not path.is_file():
        pytest.skip(f"no keel-cloud at {path}")
    return path


def _text(path: Path) -> str:
    return _need(path).read_text(encoding="utf-8")


def hours(base, unit, period):
    return {"mode": "HOURS", "measure": "hours", "base": base, "unit": unit, "period": period}


def money(base, unit, period):
    return {"mode": "MONEY", "measure": "$", "base": base, "unit": unit, "period": period}


def rate(measure, base, unit, period, loss):
    return {"mode": "RATE", "measure": measure, "base": base, "unit": unit, "period": period, "lossPhrase": loss}


# ------------------------------------------------------------------------------------ FR-1 the sacrifice question

#: The back-test sheet's 36 seeds (keel-cloud 295's `TheSacrificeQuestionInPlainWordsTest.SHEET`, the coordinator's
#: `sacrifice-backtest.json`): `(case, team, actor_plural, occasion, cost, own link, decision-maker's link)`.
SHEET = [
    ("08-fresco", True, "construction superintendents on commercial jobs", None,
     {"mode": "HOURS", "low": 30, "high": 60, "rate": 55, "measure": "hours", "base": "the daily log", "unit": "site", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours per site did you spend dealing with this issue?",
     "Last month, about how many extra hours per site did your construction superintendents spend dealing with this issue?"),
    ("09-karsa", False, "people in Pakistan who earn in rupees and save", None,
     {"mode": "RATE", "low": 1.5, "high": 1.5, "measure": "%", "base": "the rupees they move to dollars", "unit": "person", "period": "month", "currency": "USD", "lossPhrase": "The premium paid over the fair rate for dollars"},
     "Last month, about what percent of the rupees you move to dollars were paid over the fair rate for dollars?",
     "Last month, about what percent of the rupees they move to dollars were paid over the fair rate for dollars?"),
    ("10-palus", True, "finance leads at startups holding cash from a raise", None,
     {"mode": "RATE", "low": 2, "high": 2, "measure": "%", "base": "the long-term reserve", "unit": "company", "period": "year", "currency": "USD", "lossPhrase": "Yield they gave up by leaving the reserve at the bank"},
     "Last year, about what percent of the long-term reserve per company was yield you gave up?",
     "Last year, about what percent of the long-term reserve per company was yield you gave up?"),
    ("11-issen", False, "intermediate and advanced learners of a foreign language", None,
     {"mode": "HOURS", "low": 8, "high": 16, "measure": "hours", "base": "the speaking practice they go without", "unit": "person", "period": "month", "currency": "USD"},
     "Last month, about how many hours of speaking practice did you miss because of this issue?",
     "Last month, about how many hours of speaking practice did your intermediate and advanced learners miss because of this issue?"),
    ("12-transload", True, "dock supervisors at LTL cross-dock terminals", None,
     {"mode": "RATE", "low": 10, "high": 10, "measure": "%", "base": "the shipments", "unit": "terminal", "period": "month", "currency": "USD", "lossPhrase": "Charges never billed on freight bigger than its paperwork"},
     "Last month, about what percent of the shipments per terminal were never billed on freight bigger than its paperwork?",
     "Last month, about what percent of the shipments per terminal were never billed on freight bigger than its paperwork?"),
    ("13-aircaps", False, "deaf and hard-of-hearing adults", None,
     {"mode": "RATE", "low": 12, "high": 12, "measure": "conversations", "base": "the conversations they are in", "unit": "person", "period": "month", "currency": "USD", "lossPhrase": "Conversations they lost the thread of"},
     "Last month, about how many conversations did this issue cost you?",
     "Last month, about how many conversations did this issue cost you?"),
    ("14-code-four", True, "patrol officers at small and mid-sized police departments", None,
     {"mode": "HOURS", "low": 40, "high": 60, "rate": 37, "measure": "hours", "base": "the incident reports", "unit": "officer", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours per officer did you spend dealing with this issue?",
     "Last month, about how many extra hours did your patrol officers spend dealing with this issue?"),
    ("15-voltair", True, "linemen who inspect poles at US power utilities", "pole inspection patrol",
     {"mode": "MONEY", "low": 4, "high": 10, "measure": "$", "base": "the pole inspections", "unit": "pole", "period": "each", "currency": "USD"},
     "On your last pole inspection patrol, about how much extra money per pole did this issue cost you?",
     "On your last pole inspection patrol, about how much extra money per pole did this issue cost you?"),
    ("16-pairio", True, "maintenance technicians at US manufacturing plants", None,
     {"mode": "HOURS", "low": 150, "high": 300, "rate": 31, "measure": "hours", "base": "the hunt for each breakdown's fix", "unit": "technician", "period": "year", "currency": "USD"},
     "Last year, about how many extra hours per technician did you spend dealing with this issue?",
     "Last year, about how many extra hours did your maintenance technicians spend dealing with this issue?"),
    ("17-expanse", True, "researchers who run jobs on shared GPU clusters", None,
     {"mode": "RATE", "low": 30, "high": 59, "measure": "%", "base": "the reserved GPU hours", "unit": "cluster", "period": "month", "currency": "USD", "lossPhrase": "Reserved GPU hours that sit idle"},
     "Last month, about what percent of the reserved GPU hours per cluster sat idle?",
     "Last month, about what percent of the reserved GPU hours per cluster sat idle?"),
    ("18-careforce", True, "medical assistants at community health centers", None,
     {"mode": "RATE", "low": 30, "high": 33, "measure": "%", "base": "the patients due for a visit or screening", "unit": "health center", "period": "month", "currency": "USD", "lossPhrase": "Visits and screenings never booked because nobody reached the patient"},
     "Last month, about what percent of the patients due for a visit or screening per health center were never booked?",
     "Last month, about what percent of the patients due for a visit or screening per health center were never booked?"),
    ("19-veles", True, "account executives selling software to enterprises", None,
     {"mode": "RATE", "low": 2, "high": 4, "measure": "deals", "base": "the deals they quote", "unit": "sales team", "period": "month", "currency": "USD", "lossPhrase": "Deals lost or signed on worse terms because the pricing was worked out by hand"},
     "Last month, about how many deals per sales team did this issue cost you?",
     "Last month, about how many deals per sales team did this issue cost you?"),
    ("20-lemma", True, "engineers at AI startups running agents in production", None,
     {"mode": "RATE", "low": 10, "high": 40, "measure": "%", "base": "the agent's runs in production", "unit": "agent", "period": "month", "currency": "USD", "lossPhrase": "Runs that fail in front of customers before anyone notices"},
     "Last month, about what percent of the agent's runs in production failed in front of customers before anyone noticed?",
     "Last month, about what percent of the agent's runs in production failed in front of customers before anyone noticed?"),
    ("21-codyco", True, "reservation agents at hotel groups", None,
     {"mode": "RATE", "low": 5, "high": 5, "measure": "%", "base": "the reservation calls", "unit": "hotel", "period": "month", "currency": "EUR", "lossPhrase": "Booking calls that rang out unanswered"},
     "Last month, about what percent of the reservation calls per hotel did not get answered?",
     "Last month, about what percent of the reservation calls per hotel did not get answered?"),
    ("22-andy-ai", True, "home health nurses at independent agencies", "visit chart",
     {"mode": "HOURS", "low": 1, "high": 1.5, "rate": 45, "measure": "hours", "base": "charting", "unit": "visit", "period": "each", "currency": "USD"},
     "On your last visit chart, about how many extra hours per visit did you spend dealing with this issue?",
     "On your last visit chart, about how many extra hours per visit did your people spend dealing with this issue?"),
    ("23-taiga", False, "clinicians who own independent practices", None,
     {"mode": "RATE", "low": 5, "high": 10, "measure": "%", "base": "the practice's collections", "unit": "practice", "period": "month", "currency": "USD", "lossPhrase": "What billing staff or a billing company costs, plus claims rejected and never paid"},
     "Last month, about what percent of the practice's collections went to this issue?",
     "Last month, about what percent of the practice's collections went to this issue?"),
    ("24-probo", False, "founders of small startups selling to larger companies", None,
     {"mode": "MONEY", "low": 800, "high": 1200, "measure": "$", "base": "compliance software and audits", "unit": "startup", "period": "month", "currency": "USD"},
     "Last month, about how much extra money per startup did this issue cost you?",
     "Last month, about how much extra money per startup did this issue cost you?"),
    ("25-bidflow", True, "estimators at electrical contractors", "bid takeoff",
     {"mode": "MONEY", "low": 0.1, "high": 0.1, "measure": "$", "base": "estimator time", "unit": "symbol", "period": "each", "currency": "USD"},
     "On your last bid takeoff, about how much extra money per symbol did this issue cost you?",
     "On your last bid takeoff, about how much extra money per symbol did this issue cost you?"),
    ("26-cubic", True, "developers on teams that merge many pull requests", None,
     {"mode": "RATE", "low": 5, "high": 10, "measure": "%", "base": "the pull requests they merge", "unit": "developer", "period": "month", "currency": "USD", "lossPhrase": "Pull requests merged with a bug that review should have caught"},
     "Last month, what percent of the pull requests you merge were merged with a bug that review should have caught?",
     "Last month, what percent of the pull requests they merge were merged with a bug that review should have caught?"),
    ("27-blacksmith", True, "engineers whose CI runs on GitHub Actions", "CI run",
     {"mode": "MONEY", "low": 8, "high": 8, "measure": "$", "base": "GitHub-hosted runner time", "unit": "thousand CI minutes", "period": "each", "currency": "USD"},
     "On your last CI run, about how much extra money per thousand CI minutes did this issue cost you?",
     "On your last CI run, about how much extra money per thousand CI minutes did this issue cost you?"),
    ("28-relvy-ai", True, "engineers on an on-call rotation", None,
     {"mode": "HOURS", "low": 8, "high": 16, "rate": 64, "measure": "hours", "base": "alert investigations", "unit": "engineer", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours per engineer did you spend dealing with this issue?",
     "Last month, about how many extra hours did your engineers spend dealing with this issue?"),
    ("29-risklytics", False, "operators at startups building robots, drones, autonomous systems or satellites", None,
     {"mode": "MONEY", "low": 6000, "high": 13000, "measure": "$", "base": "the premium", "unit": "company", "period": "year", "currency": "USD"},
     "Last year, about how much extra money per company did this issue cost you?",
     "Last year, about how much extra money per company did this issue cost you?"),
    ("31-understood-care", False, "older adults on Medicare who handle their own care", None,
     {"mode": "HOURS", "low": 4, "high": 10, "measure": "hours", "base": "sorting out their care", "unit": "patient", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours per patient did you spend dealing with this issue?",
     "Last month, about how many extra hours per patient did your older adults spend dealing with this issue?"),
    ("32-frizzle", False, "math teachers at US public schools", None,
     {"mode": "HOURS", "low": 360, "high": 540, "measure": "hours", "base": "grading", "unit": "teacher", "period": "year", "currency": "USD"},
     "Last year, about how many extra hours per teacher did you spend dealing with this issue?",
     "Last year, about how many extra hours did your math teachers spend dealing with this issue?"),
    ("33-cardboard", False, "founders, marketers and creators who edit their own videos", None,
     {"mode": "HOURS", "low": 12, "high": 24, "measure": "hours", "base": "getting to a first cut", "unit": "person", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours did you spend dealing with this issue?",
     "Last month, about how many extra hours did your founders, marketers and creators spend dealing with this issue?"),
    ("34-wideframe", False, "freelance video editors who cut short videos for brands", None,
     {"mode": "HOURS", "low": 20, "high": 40, "measure": "hours", "base": "preparing footage before the edit", "unit": "editor", "period": "month", "currency": "USD"},
     "Last month, about how many extra hours per editor did you spend dealing with this issue?",
     "Last month, about how many extra hours did your freelance video editors spend dealing with this issue?"),
    ("T1 payroll (his project)", True, "payroll practitioners", None,
     {"mode": "HOURS", "base": "a payroll run", "unit": "company", "period": "week"},
     "Last week, about how many extra hours per company did you spend dealing with this issue?",
     "Last week, about how many extra hours per company did your payroll practitioners spend dealing with this issue?"),
    ("T9 consumer money no base", False, "parents", None,
     {"mode": "MONEY", "period": "month"},
     "Last month, about how much extra money did this issue cost you?",
     "Last month, about how much extra money did this issue cost you?"),
    ("T11 older AMOUNT no period", False, "people", None,
     {"mode": "AMOUNT"},
     "Last month, about how much extra money did this issue cost you?",
     "Last month, about how much extra money did this issue cost you?"),
    ("T14 count each time", False, "agents", "shift",
     {"mode": "RATE", "measure": "bookings", "period": "each"},
     "On your last shift, about how many bookings did this issue cost you?",
     "On your last shift, about how many bookings did this issue cost you?"),
    ("T17 share no base", True, "teams", None,
     {"mode": "RATE", "measure": "%", "unit": "company", "period": "month"},
     "Last month, about what percent went to this issue?",
     "Last month, about what percent went to this issue?"),
    ("T18 day", False, "nurses", None,
     {"mode": "HOURS", "base": "charting", "period": "day"},
     "Yesterday, about how many extra hours did you spend dealing with this issue?",
     "Yesterday, about how many extra hours did your nurses spend dealing with this issue?"),
    ("T19 quarter money", True, "ops leads", None,
     {"mode": "MONEY", "unit": "site", "period": "quarter"},
     "In the last three months, about how much extra money per site did this issue cost you?",
     "In the last three months, about how much extra money per site did this issue cost you?"),
    ("T21 unit > 3 words", True, "dock supervisors", None,
     {"mode": "HOURS", "unit": "regional distribution centre site", "period": "week"},
     "Last week, about how many extra hours did you spend dealing with this issue?",
     "Last week, about how many extra hours did your dock supervisors spend dealing with this issue?"),
    ("T22 long persona", True, "dock supervisors at LTL carriers' cross-dock terminals in the US", None,
     {"mode": "HOURS", "unit": "terminal", "period": "week"},
     "Last week, about how many extra hours per terminal did you spend dealing with this issue?",
     "Last week, about how many extra hours per terminal did your dock supervisors spend dealing with this issue?"),
    ("T22b long persona + long unit", True, "senior payroll and benefits administrators", None,
     {"mode": "HOURS", "unit": "client company", "period": "month"},
     "Last month, about how many extra hours per client company did you spend dealing with this issue?",
     "Last month, about how many extra hours per client company did your people spend dealing with this issue?"),
]

#: The founder's table's 23 cases (`theTwentyThreeCases`): `(n, team, occasion, cost, actor_plural, served)`.
CASES = [
    (1, True, "payroll run", hours("a payroll run", "company", "week"), "payroll practitioners",
     "Last week, about how many extra hours per company did your payroll practitioners spend dealing with this issue?"),
    (2, True, "month-end close", hours("month-end close", None, "month"), "accountants",
     "Last month, about how many extra hours did your accountants spend dealing with this issue?"),
    (3, False, "night", hours("the baby's nights", None, "week"), "parents of newborns",
     "Last week, about how many extra hours did you spend dealing with this issue?"),
    (4, False, "practice session", hours("the speaking practice they go without", "person", "month"), "learners",
     "Last month, about how many hours of speaking practice did you miss because of this issue?"),
    (5, False, "payroll run", hours(None, None, "each"), None,
     "On your last payroll run, about how many extra hours did you spend dealing with this issue?"),
    (6, True, "inspection", hours(None, "site", "each"), "field inspectors",
     "On your last inspection, about how many extra hours per site did your field inspectors spend dealing with this issue?"),
    (7, True, "pole inspection", money("pole inspections", "site", "month"), "line crews",
     "Last month, about how much extra money per site did this issue cost you?"),
    (8, True, "hire", money("agency fees", None, "year"), "recruiters",
     "Last year, about how much extra money did this issue cost you?"),
    (9, False, "night", money(None, None, "month"), None, "Last month, about how much extra money did this issue cost you?"),
    (10, False, "pole inspection patrol", money("pole inspections", "pole", "each"), None,
     "On your last pole inspection patrol, about how much extra money per pole did this issue cost you?"),
    (11, True, None, {"mode": "AMOUNT"}, None, "Last month, about how much extra money did this issue cost you?"),
    (12, True, "quote", rate("deals", "the deals they quote", "rep", "month", "deals that go cold"), "sales reps",
     "Last month, about how many deals per rep did this issue cost you?"),
    (13, False, "group conversation", rate("conversations", "the conversations they are in", None, "week", None), None,
     "Last week, about how many conversations did this issue cost you?"),
    (14, False, "shift", rate("bookings", "the bookings", None, "each", None), None,
     "On your last shift, about how many bookings did this issue cost you?"),
    (15, True, "cash review", rate("%", "the operating cash", "company", "year",
                                   "interest on cash that sits in the operating account"), "treasurers",
     "Last year, what percent of the operating cash per company was interest on cash that sat in the operating account?"),
    ("15b", True, "cash review", rate("%", "the operating cash", "company", "year", None), "treasurers",
     "Last year, about what percent of the operating cash per company went to this issue?"),
    (16, False, "transfer", rate("%", "the rupees they move", None, "each", None), None,
     "On your last transfer, about what percent of the rupees you move went to this issue?"),
    (17, True, None, rate("%", None, "company", "month", None), None, "Last month, about what percent went to this issue?"),
    (18, False, None, hours(None, None, "day"), None,
     "Yesterday, about how many extra hours did you spend dealing with this issue?"),
    (19, True, None, money(None, None, "quarter"), None,
     "In the last three months, about how much extra money did this issue cost you?"),
    (20, True, "payroll run", hours(None, "company", "week"), "payroll practitioners",
     "Last week, about how many extra hours per company did your payroll practitioners spend dealing with this issue?"),
    (21, True, "stock count", hours(None, "regional distribution centre site", "month"), "warehouse teams",
     "Last month, about how many extra hours did your warehouse teams spend dealing with this issue?"),
    (22, True, "cash review", rate("%", "the operating cash held across every one of the group's regional treasury "
                                        "accounts", "company", "year", None), None,
     "Last year, about what percent went to this issue?"),
]
OPENER = re.compile(r"^(Yesterday|Last week|Last month|In the last three months|Last year|The last time|On your last [A-Za-z -]+), .*")


def _held(line: str, cost: dict) -> None:
    """`TheSacrificeQuestionInPlainWordsTest.asked`'s rule, on every served line."""
    assert fake.words(line) <= vs.STEM_MAX_WORDS, line
    assert line.count("?") == 1 and line.endswith("?"), line
    if "this issue" not in line:
        assert cost.get("mode") == "RATE" and cost.get("lossPhrase"), ("only a share's loss line stands without the issue", line)
    elif "went to this issue" not in line:
        assert re.search(r"\b(you|your)\b", line), line
    low = line.lower()
    for never in ("approximately", "your team", "lose", "lost", "go without", "fell through", "(", "/"):
        assert never not in low, (never, line)
    assert vs.loss_word(line) is None, line
    assert OPENER.match(line), line


@pytest.mark.parametrize("case, team, actor, occasion, cost, own, dm", SHEET, ids=[r[0] for r in SHEET])
def test_the_sheets_thirty_six_seeds_on_both_links(case, team, actor, occasion, cost, own, dm):
    """FR-1: every seed's line on the person's own link and on the decision-maker's -- the sheet's, word for word."""
    assert vs.cost_question(False, occasion, None, cost, None, actor) == own
    assert vs.cost_question(True, occasion, None, cost, None, actor) == dm
    _held(own, cost)
    _held(dm, cost)


def test_the_sheet_is_thirty_six_seeds_and_the_shares_that_stand():
    assert len(SHEET) == 36
    standing = [r for r in SHEET if r[4].get("mode") == "RATE" and r[4].get("measure") == "%" and r[4].get("lossPhrase")
                and "went to this issue" not in r[6]]
    assert sorted(r[0] for r in standing) == ["09-karsa", "10-palus", "12-transload", "17-expanse", "18-careforce",
                                               "20-lemma", "21-codyco", "26-cubic"]
    taiga = next(r for r in SHEET if r[0] == "23-taiga")
    assert taiga[6] == "Last month, about what percent of the practice's collections went to this issue?", \
        "a free relative pasted whole (*were what ...*) falls to the frame"


@pytest.mark.parametrize("n, team, occasion, cost, actor, served", CASES, ids=[str(r[0]) for r in CASES])
def test_the_founders_table_of_twenty_three_cases(n, team, occasion, cost, actor, served):
    """FR-1 (keel-cloud 295 FR-8): the founder's table, every frame -- the served line on the row's link."""
    line = vs.cost_question(team, occasion, None, cost, None, actor)
    assert line == served
    _held(line, cost)


def test_the_cases_details_the_cap_the_base_the_label_and_the_box():
    one = vs.cost_question(True, "payroll run", None, hours("a payroll run", "company", "week"), None,
                           "payroll practitioners")
    assert fake.words(one) == 18, "the founder counted 17; code's count is 18"
    assert "of the operating cash" in vs.cost_question(True, "cash review", None, rate(
        "%", "the long-term reserve", "company", "year", "Interest on operating cash"), None, "treasurers"), \
        "spec 239 FR-4 stands: the base the loss line names"
    long_unit = hours(None, "regional distribution centre site", "month")
    assert vs.stranger_cost_label(long_unit, "stock count", None, True) == \
        "hours per regional distribution centre site last month", "case 21: kept on the answer box's label"
    assert vs.stranger_cost_label(hours("a payroll run", "company", "week"), "payroll run", None, True) == \
        "hours per company last week"
    assert vs.stranger_cost_label(money("pole inspections", "site", "month"), "pole inspection", None, True) == \
        "of pole inspections per site last month"
    assert vs.value_box_answer_line(hours("a payroll run", "company", "week"), "hours per company last week") == \
        "A number of hours per company last week."
    assert vs.VALUE_BOX_LABELS["NOTHING"] == "None" and vs.VALUE_BOX_LABELS["DONT_KNOW"] == "I can't recall"
    # EACH with no occasion: the period's opener
    assert vs.cost_question(True, None, None, hours(None, "site", "each"), None, "inspectors") == \
        "The last time, about how many extra hours per site did your inspectors spend dealing with this issue?"


def test_the_persona_the_unit_and_the_give_way():
    """FR-1 (keel-cloud 295 FR-2 rules 1, 2 and the give-way): `persona_core`, `unit_said`, `person_unit`."""
    assert vs.persona_core("construction superintendents on commercial jobs") == "construction superintendents"
    assert vs.persona_core("dock supervisors at LTL carriers' cross-dock terminals in the US") == "dock supervisors"
    assert vs.persona_core("senior payroll and benefits administrators") == "people", "five words: your people"
    assert vs.persona_core(None) == "people" and vs.persona_core("  ") == "people"
    assert vs.PERSON_UNITS == chain_mod.PERSON_UNITS
    for unit in ("person", "people", "user", "users", "employee", "employees", "member", "respondent", "you", "yourself",
                 "individual"):
        assert vs.person_unit(unit), unit
    assert vs.person_unit("per user's seat") and not vs.person_unit("site") and not vs.person_unit("sales team")
    assert vs.unit_said(hours(None, "engineer", "month"), None, "engineers") == "", "the persona names the unit"
    assert vs.unit_said(hours(None, "engineer", "month"), None, None) == " per engineer"
    assert vs.unit_said(rate("%", "the practice's collections", "practice", "month", None),
                        "the practice's collections", None) == "", "the base names the unit"
    assert vs.unit_said(hours(None, "person", "month"), None, None) == "" and \
        vs.unit_said(hours(None, "regional distribution centre site", "month"), None, None) == ""
    # `per_unit` no longer reads the link: the unit on both, a person unit never
    assert vs.per_unit(rate("conversations", None, "team", "month", None), False, "conversations") == " per team"
    assert vs.per_unit(rate("conversations", None, "person", "month", None), True, "conversations") == ""
    # the missed frame's *miss* is let through S15; any other *miss* is not
    assert vs.loss_word("Last month, about how many hours of speaking practice did you miss because of this issue?") is None
    assert vs.loss_word("Last month, about how many hours did you miss?") == "miss"
    # a cost with no period reads as a month; nothing typed reads as money
    assert vs.cost_question(False, None, None, {"mode": "MONEY"}) == \
        "Last month, about how much extra money did this issue cost you?"


def test_the_label_names_the_unit_on_both_links_as_the_question_does():
    """FR-1 (keel-cloud 296, the 295 follow-up): `stranger_cost_label` on the person's own link too; the spoken
    answer line follows it."""
    assert vs.stranger_cost_label(rate("conversations", None, "team", "month", None), "x", None, False) == \
        "conversations per team last month"
    assert vs.stranger_cost_label(rate("conversations", None, "person", "month", None), "x", None, False) == \
        "conversations last month"
    assert vs.stranger_cost_label(rate("recipes", "the recipes they save", "household", "month", None), "x", None,
                                  False) == "recipes per household last month"
    assert vs.stranger_cost_label(hours("x", "site", "month"), "x", None, False) == "hours per site last month"
    assert vs.stranger_cost_label(rate("%", "the rupees they move to dollars", "person", "month", None), "x", None,
                                  False) == "% of the rupees you move to dollars"
    assert vs.stranger_cost_label(rate("%", "the rupees they move to dollars", "team", "month", None), "x", None,
                                  False) == "% of the rupees you move to dollars per team"
    assert vs.label_unit(hours(None, "person", "month")) is None and vs.label_unit(hours(None, "site", "month")) == "site"
    assert vs.value_box_answer_line(rate("conversations", None, "team", "month", None),
                                    "conversations per team last month") == "A number of conversations per team last month."


def test_the_founders_question_the_mode_words_and_the_beliefs_extra():
    """FR-1 (keel-cloud 295 FR-10; keel-web 293 FR-5b): the founder's question names the persona; the modes say the
    extra; the belief says *extra* and *dealing with this issue* / *on this issue* with no base."""
    assert vs.founder_cost_question("payroll practitioners") == "How would you measure what this issue costs payroll practitioners?"
    assert vs.founder_cost_question(None) == "How would you measure what this issue costs them?"
    estimate = _text(JAVA / "domain/vectors/CostEstimate.java")
    assert 'QUESTION_OPENING = "How would you measure what this issue costs"' in estimate
    assert vs.COST_MODE_WORDS == vs_screens.CHAIN_MODE_WORD == {"MONEY": "Extra money they spend",
                                                                 "HOURS": "Extra time they spend", "RATE": "A share they lose"}
    translate = Path(CONFIG.keel_web) / "src/lib/translate.ts"
    if translate.is_file():
        text = translate.read_text(encoding="utf-8")
        for word in vs.COST_MODE_WORDS.values():
            assert f'"{word}"' in text, word
    assert chain_mod.cost_belief({"mode": "HOURS", "low": 4, "high": 10, "period": "week", "unit": "company",
                                  "currency": "USD"}, "payroll run", None, None, True,
                                 actor_plural="payroll practitioners") == \
        "Payroll practitioners already spend 4 to 10 extra hours per company a week dealing with this issue."
    assert chain_mod.cost_belief({"mode": "MONEY", "low": 500, "high": 900, "period": "month", "unit": "site",
                                  "currency": "USD"}, "x", None, None, True, actor_plural="line crews") == \
        "Line crews already spend an extra $500 to $900 per site a month on this issue."
    assert chain_mod.cost_belief({"mode": "HOURS", "low": 30, "high": 60, "measure": "hours", "base": "the daily log",
                                  "unit": "site", "period": "month", "rate": 55}, "site walk", None, None, True,
                                 actor="site superintendent", actor_plural="site superintendents") == \
        "Site superintendents already spend 30 to 60 extra hours per site a month on the daily log."
    assert chain_mod.cost_belief({"mode": "RATE", "low": 2, "high": 2, "measure": "%", "base": "the balance",
                                  "unit": "company", "period": "year", "currency": "USD",
                                  "lossPhrase": "Interest on cash that sits in the operating account"}, "x", None, None,
                                 False, actor_plural="finance leads") == \
        "About 2% of the balance per company a year: interest on cash that sits in the operating account."
    assert chain_mod.extra_hours(hours(None, None, "week"), 4, 10) == "4 to 10 extra hours"
    # the corpus's recorded (pre-295) sentences read by 295's rule until a revision records them
    assert corpus_mod.spec295_extra("Site superintendents already spend 30 to 60 hours per site a month on the daily log.",
                                    {"mode": "HOURS", "low": 30, "high": 60, "measure": "hours", "currency": "USD"},
                                    "site superintendents") == \
        "Site superintendents already spend 30 to 60 extra hours per site a month on the daily log."
    assert corpus_mod.spec295_extra("US general contractors already spend about $800 to $1,000 per site a month on x.",
                                    {"mode": "MONEY", "low": 800, "high": 1000, "currency": "USD"},
                                    "site superintendents") == \
        "Site superintendents already spend an extra $800 to $1,000 per site a month on x."
    assert corpus_mod.spec295_extra("Hotel groups already lose about 5% of the reservation calls a month.",
                                    {"mode": "RATE", "low": 5, "high": 5, "measure": "%", "base": "the reservation calls"},
                                    "reservation agents") == \
        "Reservation agents already lose about 5% of the reservation calls a month."


def _fixtures() -> list[tuple[str, dict]]:
    if not FIXTURES.is_dir():
        pytest.skip(f"no commercial-chain fixtures at {FIXTURES}")
    return [(p.name, json.loads(p.read_text(encoding="utf-8"))) for p in sorted(FIXTURES.glob("*.json"))]


def test_the_seventeen_chain_fixtures_sacrifice_item_and_price_item():
    """FR-1, FR-2 (keel-cloud 295 / 296's regenerated fixtures): the question, the label, the price stem, the one
    ladder's labels and the brief's price line, each as the fixture's `expected` has it."""
    cases = _fixtures()
    assert len(cases) == 17
    for name, case in cases:
        g, e = case["input"], case["expected"]
        team = g["persona"].get("decider") == "SOMEONE_ELSE"
        actor = g["context"].get("actor")
        role = g["persona"].get("role") if team else actor
        actor_plural = g["context"].get("actor_plural") or chain_mod.plural_words(actor)
        occasion = g["context"].get("occasion")
        cost, price = g["cost"], dict(g["price"])
        currency = price.get("currency") or (cost or {}).get("currency") or "USD"
        price["currency"] = currency
        items = {i["dimension"]: i for i in e["stranger"]["items"]}
        sacrifice = items["commercial.existing_sacrifice"]
        assert vs.cost_question(team, occasion, "x", cost, None, actor_plural) == sacrifice["question"], name
        assert vs.stranger_cost_label(cost, occasion, role, team) == sacrifice["valueBox"]["label"], name
        price_item = items.get("commercial.price")
        if price_item:
            stem = chain_mod.stranger_price_question("X", price, cost, role if team else None, occasion, team)
            assert stem.split(" fixed this issue, ", 1)[1] == price_item["question"].split(" fixed this issue, ", 1)[1], name
            assert price_item["question"].startswith("If ") and " fixed this issue, " in price_item["question"], name
            assert [o for o in price_item["options"]] == chain_mod.fee_labels(chain_mod.amortized(price, cost), currency, team), name
            assert not any(str(o.get("unit") or "") for o in price_item.get("options", []) if isinstance(o, dict)), name
        line = (e["brief"].get("price") or {}).get("line") or ""
        if line.startswith("at "):
            assert chain_mod.low_or_more(chain_mod.amortized(price, cost), occasion, role if team else None) == \
                line[3:].split(" \u00b7 ")[0], name


# --------------------------------------------------------------------------------------- FR-2 the price question

#: The page of record's 37 cases (keel-cloud 296's `OneFeeStemCorpusTest.TAILS` + its shape cases; the
#: coordinator's `price-backtest.json`): `(case, name, team, price, cost, own link, decision-maker's link, the one
#: figure, its period)`.
PRICES = [
    ("08-fresco", "Fresco", True, {"shape": "AMOUNT_PERIOD", "low": 800, "high": 1000, "currency": "USD"}, {"unit": "site", "base": "the daily log", "period": "month"},
     "If Fresco fixed this issue, how much would you pay for it a month, per site?",
     "If Fresco fixed this issue, how much would you pay for it a month, per site?", 800.0, "month"),
    ("09-karsa", "Karsa", False, {"shape": "SHARE", "low": 1, "high": 1, "shareBase": "COST_BASE", "currency": "USD"}, {"unit": "person", "base": "the rupees they move to dollars", "period": "month"},
     "If Karsa fixed this issue, what monthly fee on the rupees you move to dollars would feel fair to you?",
     "If Karsa fixed this issue, what monthly fee, per person would feel fair to you?", None, None),
    ("10-palus", "Palus", True, {"shape": "SHARE", "low": 0.25, "high": 0.25, "shareBase": "COST_BASE", "currency": "USD"}, {"unit": "company", "base": "the long-term reserve", "period": "year"},
     "If Palus fixed this issue, what yearly fee on the long-term reserve would feel fair to you?",
     "If Palus fixed this issue, what yearly fee on the long-term reserve would feel fair to you?", None, None),
    ("11-issen", "Issen", False, {"shape": "AMOUNT_PERIOD", "low": 20, "high": 30, "currency": "USD"}, {"unit": "person", "base": "the speaking practice they go without", "period": "month"},
     "If Issen fixed this issue, how much would you pay for it a month?",
     "If Issen fixed this issue, how much would you pay for it a month, per person?", 20.0, "month"),
    ("12-transload", "Transload", True, {"shape": "AMOUNT_PERIOD", "low": 2000, "high": 3000, "currency": "USD"}, {"unit": "terminal", "base": "the shipments", "period": "month"},
     "If Transload fixed this issue, how much would you pay for it a month, per terminal?",
     "If Transload fixed this issue, how much would you pay for it a month, per terminal?", 2000.0, "month"),
    ("13-aircaps", "Aircaps", False, {"shape": "UPFRONT_THEN", "upfrontLow": 599, "upfrontHigh": 599, "low": 20, "high": 20, "currency": "USD"}, {"unit": "person", "base": "the conversations they are in", "period": "month"},
     "If Aircaps fixed this issue, how much would you pay for it a month?",
     "If Aircaps fixed this issue, how much would you pay for it a month, per person?", 69.91666666666666, "month"),
    ("14-code-four", "Code Four", True, {"shape": "AMOUNT_PERIOD", "low": 30, "high": 30, "currency": "USD"}, {"unit": "officer", "base": "the incident reports", "period": "month"},
     "If Code Four fixed this issue, how much would you pay for it a month, per officer?",
     "If Code Four fixed this issue, how much would you pay for it a month, per officer?", 30.0, "month"),
    ("15-voltair", "Voltair", True, {"shape": "AMOUNT_PERIOD", "low": 3, "high": 5, "currency": "USD"}, {"unit": "pole", "base": "the pole inspections", "period": "each"},
     "If Voltair fixed this issue, how much would you pay for it per pole?",
     "If Voltair fixed this issue, how much would you pay for it per pole?", 3.0, "each"),
    ("16-pairio", "Pairio", True, {"shape": "AMOUNT_PERIOD", "low": 600, "high": 1200, "currency": "USD"}, {"unit": "technician", "base": "the hunt for each breakdown's fix", "period": "year"},
     "If Pairio fixed this issue, how much would you pay for it a year, per technician?",
     "If Pairio fixed this issue, how much would you pay for it a year, per technician?", 600.0, "year"),
    ("17-expanse", "Expanse", True, {"shape": "AMOUNT_PERIOD", "low": 10000, "high": 20000, "currency": "USD"}, {"unit": "cluster", "base": "the reserved GPU hours", "period": "month"},
     "If Expanse fixed this issue, how much would you pay for it a month, per cluster?",
     "If Expanse fixed this issue, how much would you pay for it a month, per cluster?", 10000.0, "month"),
    ("18-careforce", "Careforce", True, {"shape": "AMOUNT_PERIOD", "low": 1500, "high": 3000, "currency": "USD"}, {"unit": "health center", "base": "the patients due for a visit or screening", "period": "month"},
     "If Careforce fixed this issue, how much would you pay for it a month, per health center?",
     "If Careforce fixed this issue, how much would you pay for it a month, per health center?", 1500.0, "month"),
    ("19-veles", "Veles", True, {"shape": "AMOUNT_PERIOD", "low": 250, "high": 500, "currency": "USD"}, {"unit": "sales team", "base": "the deals they quote", "period": "month"},
     "If Veles fixed this issue, how much would you pay for it a month, per sales team?",
     "If Veles fixed this issue, how much would you pay for it a month, per sales team?", 250.0, "month"),
    ("20-lemma", "Lemma", True, {"shape": "AMOUNT_PERIOD", "low": 300, "high": 600, "currency": "USD"}, {"unit": "agent", "base": "the agent's runs in production", "period": "month"},
     "If Lemma fixed this issue, how much would you pay for it a month, per agent?",
     "If Lemma fixed this issue, how much would you pay for it a month, per agent?", 300.0, "month"),
    ("21-codyco", "Codyco", True, {"shape": "UPFRONT_THEN", "upfrontLow": 3000, "upfrontHigh": 3000, "low": 1000, "high": 1500, "currency": "EUR"}, {"unit": "hotel", "base": "the reservation calls", "period": "month"},
     "If Codyco fixed this issue, how much would you pay for it a month, per hotel?",
     "If Codyco fixed this issue, how much would you pay for it a month, per hotel?", 1250.0, "month"),
    ("22-andy-ai", "Andy Ai", True, {"shape": "AMOUNT_PERIOD", "low": 10, "high": 15, "currency": "USD"}, {"unit": "visit", "base": "charting", "period": "each"},
     "If Andy Ai fixed this issue, how much would you pay for it per visit?",
     "If Andy Ai fixed this issue, how much would you pay for it per visit?", 10.0, "each"),
    ("23-taiga", "Taiga", False, {"shape": "SHARE", "low": 6.5, "high": 6.5, "shareBase": "COST_BASE", "currency": "USD"}, {"unit": "practice", "base": "the practice's collections", "period": "month"},
     "If Taiga fixed this issue, what monthly fee on the practice's collections, per practice would feel fair to you?",
     "If Taiga fixed this issue, what monthly fee on the practice's collections, per practice would feel fair to you?", None, None),
    ("24-probo", "Probo", False, {"shape": "AMOUNT_PERIOD", "low": 150, "high": 250, "currency": "USD"}, {"unit": "startup", "base": "compliance software and audits", "period": "month"},
     "If Probo fixed this issue, how much would you pay for it a month, per startup?",
     "If Probo fixed this issue, how much would you pay for it a month, per startup?", 150.0, "month"),
    ("25-bidflow", "Bidflow", True, {"shape": "AMOUNT_PERIOD", "low": 0.03, "high": 0.03, "currency": "USD"}, {"unit": "symbol", "base": "estimator time", "period": "each"},
     "If Bidflow fixed this issue, how much would you pay for it per symbol?",
     "If Bidflow fixed this issue, how much would you pay for it per symbol?", 0.03, "each"),
    ("26-cubic", "Cubic", True, {"shape": "AMOUNT_PERIOD", "low": 20, "high": 30, "currency": "USD"}, {"unit": "developer", "base": "the pull requests they merge", "period": "month"},
     "If Cubic fixed this issue, how much would you pay for it a month, per developer?",
     "If Cubic fixed this issue, how much would you pay for it a month, per developer?", 20.0, "month"),
    ("27-blacksmith", "Blacksmith", True, {"shape": "AMOUNT_PERIOD", "low": 4, "high": 4, "currency": "USD"}, {"unit": "thousand CI minutes", "base": "GitHub-hosted runner time", "period": "each"},
     "If Blacksmith fixed this issue, how much would you pay for it per thousand CI minutes?",
     "If Blacksmith fixed this issue, how much would you pay for it per thousand CI minutes?", 4.0, "each"),
    ("28-relvy-ai", "Relvy Ai", True, {"shape": "AMOUNT_PERIOD", "low": 40, "high": 40, "currency": "USD"}, {"unit": "engineer", "base": "alert investigations", "period": "month"},
     "If Relvy Ai fixed this issue, how much would you pay for it a month, per engineer?",
     "If Relvy Ai fixed this issue, how much would you pay for it a month, per engineer?", 40.0, "month"),
    ("29-risklytics", "Risklytics", False, {"shape": "SHARE", "low": 10, "high": 20, "shareBase": "COST_BASE", "currency": "USD"}, {"unit": "company", "base": "the premium", "period": "year"},
     "If Risklytics fixed this issue, what yearly fee on the premium would feel fair to you?",
     "If Risklytics fixed this issue, what yearly fee on the premium would feel fair to you?", None, None),
    ("30-realroots", "Realroots", False, {"low": 289, "high": 314, "period": "quarter", "currency": "USD"}, {"unit": None, "base": None, "period": None},
     "If Realroots fixed this issue, how much would you pay for it a quarter?",
     "If Realroots fixed this issue, how much would you pay for it a quarter?", 289.0, "quarter"),
    ("31-understood-care", "Understood Care", False, {"shape": "AMOUNT_PERIOD", "low": 78, "high": 126, "currency": "USD"}, {"unit": "patient", "base": "sorting out their care", "period": "month"},
     "If Understood Care fixed this issue, how much would you pay for it a month, per patient?",
     "If Understood Care fixed this issue, how much would you pay for it a month, per patient?", 78.0, "month"),
    ("32-frizzle", "Frizzle", False, {"shape": "AMOUNT_PERIOD", "low": 200, "high": 200, "currency": "USD"}, {"unit": "teacher", "base": "grading", "period": "year"},
     "If Frizzle fixed this issue, how much would you pay for it a year, per teacher?",
     "If Frizzle fixed this issue, how much would you pay for it a year, per teacher?", 200.0, "year"),
    ("33-cardboard", "Cardboard", False, {"shape": "AMOUNT_PERIOD", "low": 60, "high": 150, "currency": "USD"}, {"unit": "person", "base": "getting to a first cut", "period": "month"},
     "If Cardboard fixed this issue, how much would you pay for it a month?",
     "If Cardboard fixed this issue, how much would you pay for it a month, per person?", 60.0, "month"),
    ("34-wideframe", "Wideframe", False, {"shape": "AMOUNT_PERIOD", "low": 100, "high": 100, "currency": "USD"}, {"unit": "editor", "base": "preparing footage before the edit", "period": "month"},
     "If Wideframe fixed this issue, how much would you pay for it a month, per editor?",
     "If Wideframe fixed this issue, how much would you pay for it a month, per editor?", 100.0, "month"),
    ("35-candle", "Candle", False, {"low": 12.99, "high": 12.99, "period": "month", "currency": "USD"}, {"unit": None, "base": None, "period": None},
     "If Candle fixed this issue, how much would you pay for it a month?",
     "If Candle fixed this issue, how much would you pay for it a month?", 12.99, "month"),
    ("HIS payroll (pay assist)", "pay assist", True, {"shape": "AMOUNT_PERIOD", "low": 100, "high": 200, "currency": "USD"}, {"unit": "company", "period": "week"},
     "If pay assist fixed this issue, how much would you pay for it a week?",
     "If pay assist fixed this issue, how much would you pay for it a week?", 100.0, "week"),
    ("S1 fixed fee per site a month", "Fresco", True, {"shape": "AMOUNT_PERIOD", "low": 800, "high": 1000, "currency": "USD"}, {"unit": "site", "period": "month"},
     "If Fresco fixed this issue, how much would you pay for it a month, per site?",
     "If Fresco fixed this issue, how much would you pay for it a month, per site?", 800.0, "month"),
    ("S2 fixed fee each time", "Voltair", True, {"shape": "AMOUNT_PERIOD", "low": 3, "high": 5, "currency": "USD"}, {"unit": "pole", "period": "each"},
     "If Voltair fixed this issue, how much would you pay for it per pole?",
     "If Voltair fixed this issue, how much would you pay for it per pole?", 3.0, "each"),
    ("S3 percent of the cost's base", "Palus", True, {"shape": "SHARE", "low": 0.25, "high": 0.25, "shareBase": "COST_BASE", "currency": "USD"}, {"unit": "company", "period": "year", "base": "the long-term reserve"},
     "If Palus fixed this issue, what yearly fee on the long-term reserve would feel fair to you?",
     "If Palus fixed this issue, what yearly fee on the long-term reserve would feel fair to you?", None, None),
    ("S4 percent of what it gets back", "Taiga", False, {"shape": "SHARE", "low": 6.5, "high": 6.5, "shareBase": "RECOVERED", "currency": "USD"}, {"unit": "practice", "period": "month", "base": "the practice's collections"},
     "If Taiga fixed this issue, what monthly fee on what it gets back, per practice would feel fair to you?",
     "If Taiga fixed this issue, what monthly fee on what it gets back, per practice would feel fair to you?", None, None),
    ("S5 one price, then a fee", "Codyco", True, {"shape": "UPFRONT_THEN", "upfrontLow": 3000, "upfrontHigh": 3000, "low": 1000, "high": 1500, "currency": "EUR"}, {"unit": "hotel", "period": "month"},
     "If Codyco fixed this issue, how much would you pay for it a month, per hotel?",
     "If Codyco fixed this issue, how much would you pay for it a month, per hotel?", 1250.0, "month"),
    ("S6 one price, then nothing", "Aircaps", False, {"shape": "UPFRONT_THEN", "upfrontLow": 599, "upfrontHigh": 599, "thenNothing": True, "currency": "USD"}, {"unit": "person", "period": "month"},
     "If Aircaps fixed this issue, how much would you pay for it a month?",
     "If Aircaps fixed this issue, how much would you pay for it a month, per person?", 49.916666666666664, "month"),
    ("S7 before the chain (period only)", "Realroots", False, {"low": 289, "high": 314, "period": "quarter", "currency": "USD"}, None,
     "If Realroots fixed this issue, how much would you pay for it a quarter?",
     "If Realroots fixed this issue, how much would you pay for it a quarter?", 289.0, "quarter"),
    ("S8 free to them", "Lullaby", False, {"shape": "FREE"}, {"unit": "person", "period": "month"},
     "(nothing asked: free to them)",
     "(the payer's one fee where one is priced)", None, "month"),
]


@pytest.mark.parametrize("case, name, team, price, cost, own, dm, figure, period", PRICES, ids=[r[0] for r in PRICES])
def test_every_served_stem_on_both_links_and_the_one_figure(case, name, team, price, cost, own, dm, figure, period):
    """FR-2 (keel-cloud 296 FR-1, FR-2): the one stem on the person's own link and on the decision-maker's, the page
    of record's word for word; under 20 words, no leaning word, the second person, one question; the amortized
    figure and its period per shape."""
    if price.get("shape") == "FREE":
        fee = chain_mod.amortized(price, cost)
        assert fee["kind"] == chain_mod.FREE and fee["asked"] is None and chain_mod.codes(price, cost) == []
        assert chain_mod.founder_line(fee, team) is None and chain_mod.tile(fee, team) is None
        return
    for link, want in ((False, own), (True, dm)):
        stem = chain_mod.stranger_price_question(name, price, cost, None, None, link)
        assert stem == want, (case, link)
        assert fake.words(stem) <= vs.STEM_MAX_WORDS and chain_mod.leaning_word(stem) is None
        assert stem.endswith("?") and ". " not in stem and " they " not in stem.lower().replace(" they move", "")
    fee = chain_mod.amortized(price, cost)
    if figure is not None:
        assert abs(float(fee["low"]) - figure) < 0.005 and fee["period"] == period, case
    codes = chain_mod.codes(price, cost)
    assert len(codes) == 6 and not any(c.startswith(chain_mod.UPFRONT) for c in codes), "one ladder, no plan step"


def test_the_amortization_per_shape_the_bands_the_floor_and_the_founders_words():
    """FR-2 (keel-cloud 296 FR-2, FR-2b, FR-3, FR-3b; `AmortizedPriceTest`, `OneFeeStemCorpusTest.SHAPES`, the tasks
    record's tables): every shape to one fee, the rungs around it, the edge the answers are read against, and the
    founder's `askedAs` words per shape."""
    def P(**k):
        return k
    week = chain_mod.amortized(P(shape="AMOUNT_PERIOD", low=100, high=200, currency="USD"), {"unit": "company", "period": "week"})
    assert week["kind"] == chain_mod.FIXED and week["period"] == "week" and chain_mod.fee_floor(week) == 100
    assert chain_mod.codes(P(shape="AMOUNT_PERIOD", low=100, high=200, currency="USD"), {"unit": "company", "period": "week"}) == \
        ["under_50", "band_50_100", "band_100_250", "band_250_500", "over_500", "would_not_pay"]
    assert chain_mod.fee_at_or_above(week, "band_100_250") and not chain_mod.fee_at_or_above(week, "band_50_100")
    assert chain_mod.fee_beyond(week, "band_250_500") and not chain_mod.fee_at_or_above(week, "would_not_pay")
    assert chain_mod.founder_line(week, True) == "Strangers are asked what they would pay a week; your $100 to $200 is where their bands sit."
    assert chain_mod.beside(week, True) == "Asked as $100 a week" and chain_mod.tile(week, True) == "$100 a week (your $100 to $200)"
    assert chain_mod.low_or_more(week) == "$100 or more per company a week"
    plan = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=1000, upfrontHigh=1000, low=100, high=150, currency="USD"),
                               {"unit": "site", "period": "month"})
    assert plan["kind"] == chain_mod.SPREAD_PLAN and chain_mod.fee_spread(plan)
    assert plan["low"] == chain_mod.D("183.33") and chain_mod.fee_top(plan) == chain_mod.D("233.33") and plan["period"] == "month"
    assert chain_mod.fee_floor(plan) == 100 and plan["asked"]["shape"] == "AMOUNT_PERIOD"
    assert [c for c, _, _ in chain_mod.fee_bands(plan)] == ["under_50", "band_50_100", "band_100_250", "band_250_500", "over_500", "would_not_pay"]
    assert chain_mod.fee_labels(plan, "USD") == ["Under $50", "$50 to under $100", "$100 to under $250", "$250 to under $500",
                                                 "$500 or more", "I wouldn't pay for this"]
    assert chain_mod.fee_at_or_above(plan, "band_100_250") and not chain_mod.fee_at_or_above(plan, "band_50_100")
    assert chain_mod.fee_beyond(plan, "band_250_500") and not chain_mod.fee_beyond(plan, "band_100_250")
    assert chain_mod.founder_line(plan, True) == ("Strangers are asked one monthly figure, not two. Your $1,000 up front spread "
                                                  "over a year, plus $100 a month, is about $183 a month. That is what their "
                                                  "answers are read against.")
    assert chain_mod.beside(plan, True) == "Asked as about $183 a month, per site"
    assert chain_mod.tile(plan, True) == "about $183 a month, per site (your $1,000 up front over a year, plus $100 a month)"
    assert chain_mod.low_or_more(plan) == "$100 or more per site a month"
    assert chain_mod.founder_range(plan, True) == "asked as about $183 a month, per site: it sits here"
    euros = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=3000, upfrontHigh=3000, low=1000, high=1500, currency="EUR"),
                                {"unit": "hotel", "period": "month"})
    assert euros["low"] == 1250 and chain_mod.plain(euros["low"]) == "1250"
    assert chain_mod.codes(euros["price"], euros["cost"]) == ["under_500", "band_500_1000", "band_1000_2500", "band_2500_5000",
                                                              "over_5000", "would_not_pay"]
    assert chain_mod.founder_line(euros, True) == ("Strangers are asked one monthly figure, not two. Your \u20ac3,000 up front "
                                                   "spread over a year, plus \u20ac1,000 a month, is \u20ac1,250 a month. That "
                                                   "is what their answers are read against.")
    assert chain_mod.tile(euros, True) == "\u20ac1,250 a month, per hotel (your \u20ac3,000 up front over a year, plus \u20ac1,000 a month)"
    # the plan's period gives the divisor
    for period, low in (("week", "119.23"), ("quarter", "350"), ("year", "1100"), ("day", "2")):
        fee = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=1000 if period != "day" else 365, upfrontHigh=None,
                                    low=100 if period != "day" else 1, high=None, currency="USD"), {"unit": "site", "period": period})
        assert fee["low"] == chain_mod.D(low), period
    weekly = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=1000, upfrontHigh=1000, low=100, high=100, currency="USD"),
                                 {"unit": "site", "period": "week"})
    assert chain_mod.founder_line(weekly, True).startswith("Strangers are asked one weekly figure, not two. Your $1,000 up front")
    assert chain_mod.beside(weekly, True) == "Asked as about $119 a week, per site"
    once = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=599, upfrontHigh=599, thenNothing=True, currency="USD"),
                               {"unit": "person", "period": "month"})
    assert once["kind"] == chain_mod.SPREAD_ONCE and once["low"] == chain_mod.D("49.92") and once["period"] == "month"
    assert chain_mod.fee_floor(once) == 20 and once["asked"]["period"] == "month" and not chain_mod.once(once["asked"])
    assert chain_mod.codes(once["price"], once["cost"]) == ["under_10", "band_10_20", "band_20_50", "band_50_100", "over_100", "would_not_pay"]
    assert chain_mod.founder_line(once, False) == ("Strangers are asked one monthly figure. Your $599 once, spread over a year, is "
                                                   "about $50 a month. That is what their answers are read against.")
    assert chain_mod.beside(once, False) == "Asked as about $50 a month" and chain_mod.beside(once, True) == "Asked as about $50 a month, per person"
    assert chain_mod.tile(once, False) == "about $50 a month (your $599 once, over a year)"
    each = chain_mod.amortized(P(shape="UPFRONT_THEN", upfrontLow=3000, upfrontHigh=3000, low=3, high=5, currency="USD"),
                               {"unit": "pole", "period": "each"})
    assert each["kind"] == chain_mod.ONE_OFF and each["low"] == 3000 and chain_mod.fee_floor(each) == 3000 and chain_mod.once(each["asked"])
    assert "band_3000_5000" in chain_mod.codes(each["price"], each["cost"]) and "under_1000" in chain_mod.codes(each["price"], each["cost"])
    assert chain_mod.stranger_price_question("Voltair", each["price"], each["cost"], None, None, True) == \
        "If Voltair fixed this issue, how much would you pay for it once, per pole?"
    assert chain_mod.founder_line(each, True) == ("Strangers are asked your one price, once; a fee each time cannot be spread over a "
                                                  "year, so the plan is not asked. Your $3,000 is where their bands sit.")
    assert chain_mod.beside(each, True) == "Asked as $3,000 once, per pole"
    share = chain_mod.amortized(P(shape="SHARE", low=6.5, high=6.5, shareBase="COST_BASE", currency="USD"),
                                {"unit": "practice", "period": "month", "base": "the practice's collections"})
    assert share["kind"] == chain_mod.SHARE and share["low"] == chain_mod.D("6.5") and chain_mod.fee_floor(share) == chain_mod.D("6.5")
    assert "band_6.5_10" in chain_mod.codes(share["price"], share["cost"])
    assert chain_mod.fee_labels(share, "USD", False) == ["Under 2%", "2% to under 6.5%", "6.5% to under 10%",
                                                         "10% to under 25%", "25% or more", "I wouldn't pay a fee"]
    assert chain_mod.fee_labels(share, "USD", True)[-1] == "I wouldn't pay for this", "keel-cloud 129 FR-5: the fee's on the own link"
    assert chain_mod.tile(share, False) == "6.5% of the practice's collections a month"
    assert chain_mod.beside(share, False) == "Asked as 6.5% of the practice's collections a month"
    assert chain_mod.founder_line(share, False) == ("Strangers are asked what monthly fee on the practice's collections would feel "
                                                    "fair; your 6.5% is where their bands sit.")
    assert chain_mod.low_or_more(share) == "6.5% or more of the practice's collections a month"
    recovered = chain_mod.amortized(P(shape="SHARE", low=6.5, high=6.5, shareBase="RECOVERED", currency="USD"),
                                    {"unit": "practice", "period": "month", "base": "the practice's collections"})
    assert chain_mod.founder_line(recovered, False) == ("Strangers are asked what monthly fee on what it gets back would feel fair; "
                                                        "your 6.5% is where their bands sit.")
    assert chain_mod.tile(recovered, False) == "6.5% of what it gets back a month"
    before = chain_mod.amortized(P(low=289, high=314, period="quarter", currency="USD"), None)
    assert before["kind"] == chain_mod.FIXED and chain_mod.before_the_chain(before["price"]) and before["period"] == "quarter"
    assert chain_mod.fee_floor(before) == 250, "spec 073's ladder: the founder's band's floor, as today"
    assert chain_mod.fee_labels(before, "USD") == ["Under $100", "$100 to under $250", "$250 to under $500", "$500 to under $1,000",
                                                   "$1,000 or more", "I wouldn't pay for this"]
    assert chain_mod.founder_line(before, False) == "Strangers are asked what they would pay a quarter; your $289 to $314 is where their bands sit."
    assert chain_mod.beside(before, False) == "Asked as $289 a quarter" and chain_mod.tile(before, False) == "$289 a quarter (your $289 to $314)"
    # the rounding for the founder's eye: whole money from 10 up, cents under, *about* only where the rounding moved it
    assert chain_mod.rounded(chain_mod.D("183.33")) == 183 and chain_mod.rounded(chain_mod.D("49.92")) == 50
    assert chain_mod.rounded(chain_mod.D("0.42")) == chain_mod.D("0.42") and chain_mod.rounded(chain_mod.D("1250")) == 1250
    # the ladder's own points around a spread figure, never the figure as an edge
    assert chain_mod.ladder_floor(chain_mod.D("183.33")) == 100 and chain_mod.ladder_floor(chain_mod.D("0.001")) == chain_mod.D("0.01")
    assert chain_mod.MONEY_POINTS[-1] == 100_000_000 and len(chain_mod.MONEY_POINTS) == 31, "keel-cloud 122's points above a million"
    java = _text(JAVA / "domain/vectors/AmortizedPrice.java")
    assert 'PERIODS_A_YEAR = Map.of("day", 365, "week", 52, "month", 12' in java.replace("\n", "").replace("    ", " ").replace("  ", " ") \
        or "PERIODS_A_YEAR" in java
    assert chain_mod.PERIODS_A_YEAR == {"day": 365, "week": 52, "month": 12, "quarter": 4, "year": 1}


def test_a_scripted_pick_is_read_against_the_fees_floor_and_a_two_step_pick_as_the_fee_it_implies():
    """FR-2 (keel-cloud 296 FR-2b, its judgement calls 3 and 10): `reached` against the floor; a recorded two-step pick
    (the corpus's revision-25 shape) read as the one fee on a lock from 296, as it was served before; the follow-ups'
    edge (`founder_side`) the floor."""
    aircaps = {"shape": "UPFRONT_THEN", "upfrontLow": 599, "upfrontHigh": 599, "low": 20, "high": 20, "currency": "USD"}
    cost = {"unit": "person", "period": "month"}
    assert chain_mod.codes(aircaps, cost) == ["under_20", "band_20_50", "band_50_100", "band_100_250", "over_250", "would_not_pay"]
    assert chain_mod.recorded_codes(aircaps)[:2] == ["upfront.under_250", "upfront.band_250_599"] and len(chain_mod.recorded_codes(aircaps)) == 12
    assert chain_mod.fee_floor(chain_mod.amortized(aircaps, cost)) == 50, "$69.92 sits in $50 to under $100"
    assert chain_mod.reached(aircaps, "band_50_100", cost) and not chain_mod.reached(aircaps, "band_20_50", cost)
    assert not chain_mod.reached(aircaps, "would_not_pay", cost) and not chain_mod.reached(aircaps, {"chip": "cant_say"}, cost)
    assert chain_mod.reached(aircaps, ["upfront.band_599_1000", "band_20_50"], cost), "a two-step answer as spec 128 read it"
    assert not chain_mod.reached(aircaps, ["upfront.band_250_599", "band_20_50"], cost)
    assert chain_mod.one_fee_pick(aircaps, cost, ["upfront.band_599_1000", "band_20_50"]) == "band_50_100", "599/12 + 20 = 69.92"
    assert chain_mod.one_fee_pick(aircaps, cost, ["upfront.band_250_599", "band_20_50"]) == "band_20_50", "250/12 + 20 = 40.83"
    assert chain_mod.one_fee_pick(aircaps, cost, ["upfront.over_2500", "band_20_50"]) == "band_100_250"
    assert chain_mod.one_fee_pick(aircaps, cost, ["upfront.would_not_pay", "band_20_50"]) == "would_not_pay"
    assert chain_mod.one_fee_pick(aircaps, cost, ["band_20_50"]) is None and chain_mod.one_fee_pick({"shape": "SHARE"}, cost, ["a", "b"]) is None
    fixed = {"shape": "AMOUNT_PERIOD", "low": 800, "high": 1000, "currency": "USD"}
    assert chain_mod.reached(fixed, "band_800_2500", {"unit": "site", "period": "month"}) and not chain_mod.reached(fixed, "band_500_800", {"unit": "site", "period": "month"})
    assert chain_mod.served_as_before(chain_mod.amortized(aircaps, cost), ["upfront.under_250", "band_20_50"])
    assert not chain_mod.served_as_before(chain_mod.amortized(aircaps, cost), chain_mod.codes(aircaps, cost))
    # the walker: a person's two-step pick answered as the one fee where the served item carries no plan step
    from types import SimpleNamespace                                     # noqa: PLC0415
    entry = SimpleNamespace(price=lambda: aircaps, cost=lambda: cost)
    person = vs.PersonInputs(person="Diego", link=vs.LINK_PRIMARY, recency=True, story=None, anchor_chip=None,
                             picks=[vs.Pick(dimension="commercial.price", codes=["upfront.band_599_1000", "band_20_50"])],
                             pilot_opt_in=False, anchoring=None)
    moved, notes = vs.served_price_pick(entry, person, {"commercial.price": {"options": [{"optionId": "x"}]}})
    assert moved.picks[0].codes == ["band_50_100"] and len(notes) == 1 and "band_50_100" in notes[0] and "Diego" in notes[0]
    same, none = vs.served_price_pick(entry, person, {"commercial.price": {"plan": {"question": "And after that?"}}})
    assert same is person and none == []
    # the follow-ups' edge is the fee's floor (`Ladder.Founder.of`)
    ladder = _text(JAVA / "domain/vectors/Ladder.java")
    assert "AmortizedPrice fee = AmortizedPrice.of(price.price(), CommercialChain.cost(answers));" in ladder
    assert "low = price.price().free() ? " + "null" + " : fee.floor();" in ladder


def test_the_band_words_the_stem_unit_and_the_chain_median():
    """FR-2 (keel-cloud 296 FR-1, FR-4, FR-3b): `stem_unit` on both links; `unit_of` reads the new stems (the
    follow-up's `{band}` over the fee's period); the brief's chain median off the fee's rungs with `askedAs`."""
    assert chain_mod.stem_unit({"unit": "person"}, None, True) == "person" and chain_mod.stem_unit({"unit": "person"}, None, False) is None
    assert chain_mod.stem_unit({"unit": "company"}, None, True) is None and chain_mod.stem_unit({"unit": "site"}, None, False) == "site"
    assert chain_mod.stem_unit({}, "operator", True) == "operator"
    assert fake.unit_of("If Fresco fixed this issue, how much would you pay for it a month, per site?") == "a site a month"
    assert fake.unit_of("If Taiga fixed this issue, what monthly fee on the practice's collections, per practice would feel fair to you?") == "a practice a month"
    assert fake.unit_of("If Palus fixed this issue, what yearly fee on the long-term reserve would feel fair to you?") == "a year"
    assert fake.unit_of("If Voltair fixed this issue, how much would you pay for it per pole?") == "a pole"
    assert fake.unit_of("If Karsa fixed this issue, what monthly fee, per person would feel fair to you?") == "a person a month"
    assert fake.unit_of("If Candle fixed this issue, how much would you pay for it a month?") == "a month"
    assert fake.unit_of("What would Fresco be worth to you a month, per site?") == "a site a month", "a lock before 296 as before"
    assert fake.band_written("$50 to under $100", fake.unit_of("If Fresco fixed this issue, how much would you pay for it a month, per site?")) == \
        "about $50 to $100 a site a month"
    band_said = _text(JAVA / "domain/vectors/BandSaid.java")
    assert "would you pay for it" in band_said and "ONE_FEE" in band_said
    from types import SimpleNamespace                                     # noqa: PLC0415
    entry = SimpleNamespace(price=lambda: {"shape": "UPFRONT_THEN", "upfrontLow": 1000, "upfrontHigh": 1000, "low": 100,
                                           "high": 150, "currency": "USD"},
                            cost=lambda: {"unit": "site", "period": "month", "currency": "USD"}, occasion=lambda: "site walk",
                            b2b=lambda: True, decision_maker_role=lambda: "operations lead", market={"country": "US"})
    median = brief_mod.chain_price_median_for(entry, ["band_100_250", "band_100_250", "band_250_500", "band_50_100",
                                                      "upfront.band_599_1000", "would_not_pay"])
    assert median == {"edgeSaid": "$100 per site a month", "chose": 3, "n": 5,
                      "askedAs": "about $183 a month, per site (your $1,000 up front over a year, plus $100 a month)"}
    below = brief_mod.chain_price_median_for(entry, ["under_50", "under_50", "band_50_100"])
    assert below["below"] is True and below["edgeSaid"] == "under $50 per site a month" and below["chose"] == 2
    assert brief_mod.chain_price_median_for(entry, []) is None
    assert corpus_mod.price_ladder_codes(100, {"shape": "UPFRONT_THEN", "upfrontLow": 1000, "upfrontHigh": 1000, "low": 100,
                                               "high": 150, "currency": "USD"}, {"unit": "site", "period": "month"}) == \
        ["under_50", "band_50_100", "band_100_250", "band_250_500", "over_500", "would_not_pay"]


def test_contract_107_serves_the_five_asked_as_fields_the_check_clip_and_the_window_refusal():
    """FR-2, FR-3 (keel-cloud 295 contract 106, 296 contract 107): the openapi's five `askedAs` fields, `InterviewItem.plan`
    a lock-before-296 field, `InterviewerPlayer.clips.check` (optional), `WINDOW_MISSING` the enum's last value and the
    lock's 422."""
    spec = _text(CLOUD / "canon/openapi-v2.yaml")
    assert int(re.search(r"x-keel-contract: (\d+)", spec).group(1)) >= CONTRACT_179
    schemas = (yaml.safe_load(spec).get("components") or {}).get("schemas") or {}
    clips = ((schemas["InterviewerPlayer"].get("properties") or {}).get("clips") or {})
    props = clips.get("properties") or {}
    assert "check" in props and "condition" in props, sorted(props)
    assert "check" not in (clips.get("required") or []), "optional: a set from before 295 has none"
    price_spec = (schemas["PriceSpec"].get("properties") or {}) if "PriceSpec" in schemas else {}
    if price_spec:
        assert {"askedAs", "askedAsLine"} <= set(price_spec), sorted(price_spec)
    assert spec.count("askedAs:") >= 4, "PriceSpec.askedAs / askedAsLine, BeliefRow.askedAs, DimensionStanding.askedAs, PriceMedian.askedAs"
    enum = re.search(r"VectorRefusalCode:\s*\n\s*type: string\s*\n\s*enum: \[([^\]]*)\]", spec).group(1)
    codes = [c.strip() for c in enum.split(",")]
    assert codes[-1] == feedback_marks.WINDOW_MISSING and "ONE_MORE_NEEDED" in codes
    lock = spec.split("/v2/projects/{projectId}/lock:", 1)[1][:6000] if "/v2/projects/{projectId}/lock:" in spec else spec
    assert "WINDOW_MISSING" in lock and "choose how far back strangers should look, then lock" in lock
    project = _text(JAVA / "domain/project/Project.java")
    assert f'"{feedback_marks.WINDOW_MISSING_REMEDY}"' in project
    assert "VectorRefusalCode.WINDOW_MISSING" in project


# ---------------------------------------------------------------------------------- FR-3 the link and the lock

def test_the_check_clip_in_the_orbs_set():
    """FR-3 (keel-cloud 295 FR-1): CHECK last in the enum; the clip's words the check's question as served; in the
    spoken order after OPENING / CONDITION, before the plate or the idea; absent where no check is served."""
    text = _text(JAVA / "domain/interviewer/ClipKind.java")
    body = text.split("enum ClipKind", 1)[1]
    assert tuple(re.findall(r"^\s+([A-Z_]+)[,;]?$", body, re.M)) == fake.KINDS and fake.KINDS[-1] == "CHECK"
    assert "CHECK" not in fake.UNSPOKEN and "CHECK" not in fake.PLAYER_LINES
    served = {"problemCheck": {"question": "Does your payroll practitioners have this problem?"},
              "interviewer": {"clips": {"check": {"clipId": "c-1", "url": "/v2/clips/c-1", "seconds": 2.6}}}}
    assert fake.check_clip(served) == "Does your payroll practitioners have this problem?"
    assert fake.check_clip({"problemCheck": {"question": "  "}}) is None and fake.check_clip({}) is None
    assert fake.check_ref(served) == {"clipId": "c-1", "url": "/v2/clips/c-1", "seconds": 2.6}
    assert fake.check_ref({"interviewer": {"clips": {}}}) is None
    assert il._check_place(served) == {"script": "Does your payroll practitioners have this problem?"}
    assert il._check_place({"parts": []}) is None
    role = {"kind": "COMMERCIAL_LINK", "money_film": True, "check": il._check_place(served),
            "condition": {"where": "idea", "script": "Do you run payroll? Yes or no."},
            "parts": [{"part": 3, "items": ["commercial.price"]}]}
    assert im._expected_kinds(role) == [("OPENING", None), ("CONDITION", None), ("CHECK", None), ("PLATE_BEFORE", None),
                                        ("PLATE_AFTER", None), ("COMMERCIAL", None), ("ITEM", "commercial.price"),
                                        ("PILOT", None), ("THANKS", None)]
    role["money_film"] = False
    kinds = im._expected_kinds(role)
    assert kinds.index(("CHECK", None)) == kinds.index(("SOLUTION", None)) - 1
    assert ("CHECK", None) not in im._expected_kinds(role, with_check=False), "a set from before 295"
    assert ("CHECK", None) not in im._expected_kinds({"kind": "COMMERCIAL_LINK", "parts": []})
    words = il._framing_words(served | {"kind": "COMMERCIAL_LINK", "founderFirstName": "Ada"}, dict(role, parts=[]))
    assert words["CHECK"] == {"whole": "Does your payroll practitioners have this problem?"}
    composer = _text(JAVA / "application/interviewer/PassageComposer.java")
    assert "clips.add(Clip.pending(role, ClipKind.CHECK, " + "null" + ", check));" in composer
    assert "public static String checkOf(InterviewComposer.Interview interview)" in composer


def test_the_follow_ups_band_words_those_two_and_the_judges_two_rules():
    """FR-3 (keel-cloud 295 FR-3): Importance's `shorter` is the registry's *those two*; the option's short form said
    back (`said_back`); the judge's prompt reads a two-part line as one question and *those two* / the short form as
    the answer said back; code's read beside it."""
    registry = json.loads(_text(CLOUD / "src/main/resources/keel/dimension-registry.json"))
    importance = next(d for d in registry["dimensions"] if d["key"] == "problem.importance")
    assert importance["follow_up"]["shorter"] == fake.FORMS["problem.importance"]["shorter"] == \
        "Why do those two matter more to you than {own_short}?"
    assert fake.shorter_of("problem.importance", 2) == fake.FORMS["problem.importance"]["shorter"]
    assert fake.shorter_of("problem.importance", 1) is None and fake.shorter_of("problem.importance", 0) is None
    values = {"{own_short}": "running an approved payroll without errors", "{their_pick}": "getting sign-off from busy signers",
              "{their_next}": "keeping tax rules current", "{name}": "Runcheck"}
    two = fake.compose("problem.importance", values, picks=2)
    assert two["text"] == "Why do those two matter more to you than running an approved payroll without errors?" and two["reason"] is None
    short = fake.compose("problem.importance", {**values, "{own_short}": "a payroll run"}, picks=2)
    assert short["text"] == "Why do getting sign-off from busy signers and keeping tax rules current matter more to you than a payroll run?", \
        "within the cap: the several form stands"
    assert fake.said_back(None, "Yes, and it would take a long time") == "a long time"
    assert fake.said_back(None, "Yes, but it would be quick") == "quick"
    assert fake.said_back(None, "It wouldn't be needed") == "it wouldn't be needed"
    assert fake.said_back("days_30_to_90", "1 to under 3 months") == "1 to 3 months"
    assert fake.said_back(None, " ") is None and fake.said_back("x", None) is None
    line = fake.compose("commercial.purchase_friction", {"{their_answer}": "a long time", "{name}": "Runcheck"})
    assert line["text"] == "You said a long time. What would take that time when buying Runcheck?" and line["reason"] is None
    pasted = fake.compose("commercial.purchase_friction", {"{their_answer}": "yes, and it would take a long time", "{name}": "Runcheck"})
    assert pasted["reason"] == "pasted_whole" and pasted["text"] == "What would take the time when buying Runcheck?"
    java = _text(JAVA / "domain/vectors/PurchaseFriction.java")
    assert 'List.of("Yes, and it would take ", "Yes, but it would be ", "No, ")' in java
    prompt = _text(Path(fu.__file__).resolve().parent.parent / "quality" / "readers" / "follow-ups-judge.md")
    assert "A two-part line with one question mark" in prompt and "is one question: it was decided so" in prompt
    assert "a picked option by its short form" in prompt and 'said back as "those two"' in prompt
    heard = {"text": "You said a long time. What would take that time when buying Runcheck?",
             "spoken": "You said a long time. What would take that time when buying Runcheck?", "clip": {"url": "/v2/clips/x"}}
    read = fu.code_reads(heard, answer="Yes, and it would take a long time", fallback="What would take the time when buying Runcheck?",
                         stored=heard["text"])
    assert read["answer_said_back"] and read["one_question_mark"] and not read["is_fallback"]
    picks = {"text": "Why do those two matter more to you than an error-free payroll run?", "spoken": "Why do those two matter more to you than an error-free payroll run?",
             "clip": {"url": "/v2/clips/y"}}
    assert fu.code_reads(picks, answer="Chasing late timesheets + Keeping tax rules current", fallback=None, stored=picks["text"])["answer_said_back"]
    two_part = {"text": "How do you run payroll, and why doesn't this issue happen to you?", "spoken": "How do you run payroll, and why doesn't this issue happen to you?",
                "clip": {"url": "/v2/clips/z"}}
    assert fu.code_reads(two_part, answer="No", fallback=None, stored=two_part["text"])["one_question_mark"]


# -------------------------------------------------------------------------------------------- FR-4 the cards

def test_the_two_money_cards_say_the_final_words_and_the_digest_moved():
    """FR-4: the Existing sacrifice card's stranger item on 295's final frames and its meaning the registry's; the Price
    card's stranger item on 296's one-fee stem and the amortization; section 7 byte for byte the cloud's; the digest
    pinned; the cloud's copy (295's vendoring of spec 178's file) differs in these two alone and owes the re-vendor."""
    text = cards.cards_text()
    assert hashlib.sha256(text.encode("utf-8")).hexdigest() == cards.CARDS_SHA256
    sacrifice = cards.card("commercial.existing_sacrifice", text)
    registry = json.loads(_text(CLOUD / "src/main/resources/keel/dimension-registry.json"))
    rows = {d["key"]: d for d in registry["dimensions"]}
    assert cards.meaning(sacrifice) == rows["commercial.existing_sacrifice"]["meaning"]
    two = " ".join(cards.section(sacrifice, 2).split())
    for words in ("*your {persona}*", "about how many extra hours{ per unit} did you spend dealing with this issue?",
                  "about how much extra money{ per unit} did this issue cost you?", "went to this issue?",
                  "said on BOTH links as entered", "the persona's form, then *your people*, then the unit",
                  "*extra* on hours and money only", "naming the unit on both links as the question does"):
        assert words in two, words
    assert "on the decision-maker's link only" not in two and "never on a consumer" not in two
    five = " ".join(cards.section(sacrifice, 5).split())
    assert "about how many extra hours per site did your construction superintendents spend dealing with this issue?" in five
    assert "30 to 60 extra hours per site a month" in five
    price = cards.card("commercial.price", text)
    assert cards.meaning(price) == rows["commercial.price"]["meaning"]
    two = " ".join(cards.section(price, 2).split())
    for words in ("If {name} fixed this issue,", "how much would you pay for it {a month}{, per site}?", "what {yearly} fee on",
                  "**One fee, amortized:**", "$1,000 then $100 a month is $183.33 a month", "$599 once is $49.92 a month",
                  "ONE pick on every study locked from 296", "*Asked as about $183 a month, per site*", "*I wouldn't pay a fee*"):
        assert words in two, words
    assert "What would Fresco be worth to you a month, per site?" not in price
    assert "If Fresco fixed this issue, how much would you pay for it a month, per site?" in " ".join(cards.section(price, 5).split())
    three = " ".join(cards.section(price, 3).split())
    assert "the one fee's floor" in three and "both steps" in three
    theirs = _text(CLOUD / "src/main/resources/keel/dimension-cards.md")
    assert cards.section(price, 7) == cards.section(cards.card("commercial.price", theirs), 7), "section 7 the cloud's, byte for byte"
    assert set(cards.differing_cards(theirs)) <= set(cards.CARDS_MOVED)
    assert cards.CARDS_MOVED_179 == ("commercial.existing_sacrifice", "commercial.price")
    review = _text(JAVA / "application/RespondentReview.java")
    sha = re.search(r'CARDS_SHA256 = "([0-9a-f]{64})"', review).group(1)
    if sha != cards.CARDS_SHA256:
        assert set(cards.differing_cards(theirs)) >= set(cards.CARDS_MOVED_179), "the re-vendor owed (DRIFT #172)"
