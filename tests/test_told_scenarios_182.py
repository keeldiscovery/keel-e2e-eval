"""Spec 182: the told scenarios -- every rule of `evals/told_scenarios.py` held without a stack (the scripts, the answers
built from a served interview, the settle rule, each scenario's judgement on a before/after pair, the report), the
registry's `plain_name` read (keel-cloud 332), the make target and the walker's file."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from evals import told_scenarios as tsc
from instructions import registry as reg_mod

ROOT = Path(__file__).resolve().parents[1]

INTERVIEW = {
    "gate": {"question": "In the last 5 working days, have you encountered this issue?"},
    "sequence": {"storyPrompt": "Think of your last dock shift. " + tsc.STORY_ASK},
    "parts": [{"items": [
        {"itemId": "f1", "dimension": "problem.frequency", "control": "fixed_five",
         "question": "How often do shipments go out billed by the declared size?",
         "options": [{"optionId": f"o{i}", "label": label} for i, label in enumerate(tsc.FREQUENCY_LABELS)]},
        {"itemId": "i1", "dimension": "problem.importance", "control": "pick_one_then_one",
         "escape": {"code": "none_of_these", "label": "None of these"},
         "options": [{"optionId": "a", "label": "Getting trailers loaded and out on time"},
                     {"optionId": "b", "label": "Getting every shipment measured"},
                     {"optionId": "c", "label": "Covering the doors with the crew on hand"}]}]}],
}
TASKS = ["Getting trailers loaded and out on time", "Covering the doors with the crew on hand"]


def told(**kw) -> dict:
    base = {"tellers": 0, "guessed": 0, "verdict": None,
            "way": {"yours": {"label": "sampling", "count": 0, "band": "NONE"}, "theirs": [], "notSaid": 0},
            "limits": {"yours": [{"k": 0, "count": 0, "band": "NONE", "topicId": "t0", "heading": "Only a sample",
                                  "phrasings": [], "unsure": 0}], "theirs": [], "candidates": []},
            "pain": {"yours": {"label": "billed short", "count": 0, "band": "NONE"}, "theirs": [], "notSaid": 0}}
    for k, v in kw.items():
        base[k] = v
    return base


def snap(t: dict, *, anchoring="ANCHORED", experience=None, ways=None, follow_ups=(), items=()) -> dict:
    standings = {"facts": {"problem": {"told": t}}}
    overview = {"ways": ways or {"state": "GROUPED", "read": max(1, t["tellers"]), "groups": []}}
    detail = {"experience": experience, "interview": {"anchoring": anchoring, "followUps": list(follow_ups),
                                                      "items": list(items)}}
    return tsc.snapshot(standings, overview, detail)


def exp(**kw) -> dict:
    base = {"way": "a sample at the frame", "wayMatch": "same", "limitsHit": [0], "ownLimits": [], "pain": "billed short",
            "painMatch": "same", "painCount": None, "confirms": 3, "differs": 0, "guessed": False}
    base.update(kw)
    return base


WALK = {"status": 201, "whys": [], "frequency_question": "How often do shipments go out billed by the declared size?"}


# ------------------------------------------------------------------------------------------------ the scripts

def test_six_strangers_in_order_one_each():
    assert tsc.SCENARIO_KEYS == ("reinforce", "new-limitation", "new-pain", "new-way", "general", "follow-up")
    assert len({s.name for s in tsc.STRANGERS}) == 6


def test_every_story_but_the_general_names_one_dated_occasion():
    days = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")
    for s in tsc.STRANGERS:
        dated = any(d in s.story.lower() for d in days)
        assert dated == (s.key != "general"), s.key
    assert "all the time" in tsc.by_key("general").story and "usually" in tsc.by_key("general").story


def test_each_new_item_story_holds_its_own_key_noun():
    for key in ("new-limitation", "new-pain", "new-way"):
        s = tsc.by_key(key)
        assert s.keys and tsc.holds_key(s.story, s.keys), key


def test_the_follow_up_stranger_answers_importance_thin():
    s = tsc.by_key("follow-up")
    assert s.importance == "none" and tsc.PROBLEM_IMPORTANCE in s.whys


def test_trade_words_only_the_dock():
    for s in tsc.STRANGERS:
        lower = s.story.lower()
        assert any(w in lower for w in ("dock", "frame", "skid", "pallet", "dimensioner", "lading", "doors")), s.key


# ------------------------------------------------------------------------------------------------ the link

def test_story_ask_found_anywhere_by_its_parts():
    assert tsc.story_ask_served(INTERVIEW) == INTERVIEW["sequence"]["storyPrompt"]
    old = copy.deepcopy(INTERVIEW)
    old["sequence"]["storyPrompt"] = "Tell me how you did it, what got in your way, and what it cost you."
    assert tsc.story_ask_served(old) is None


@pytest.mark.parametrize("q,ok", [
    ("How often do shipments go out billed by the declared size?", True),
    ("How often do you bill a shipment off the paperwork when it's bigger?", True),
    ("How often does freight cross the dock faster than anyone can measure it?", False),
    ("When you get every shipment billed at its true size without slowing the dock, how often does it happen?", False),
    ("How often does it happen to you?", False),
    (None, False),
])
def test_frequency_names_what_goes_wrong_loosely(q, ok):
    assert (not tsc.frequency_faults(q)) is ok, tsc.frequency_faults(q)


def test_link_checks_pass_on_the_served_shape():
    assert all(c.ok for c in tsc.link_checks(INTERVIEW))


# ------------------------------------------------------------------------------------------------ the answers

def test_answers_frequency_by_label_then_importance_own_first():
    a = tsc.answers_for(tsc.by_key("reinforce"), INTERVIEW, own_label=None, other_tasks=TASKS)
    assert a[0] == {"itemId": "f1", "optionIds": ["o1"]}
    assert a[1]["itemId"] == "i1" and a[1]["optionIds"][0] == "b" and len(a[1]["optionIds"]) == 2


def test_answers_none_of_these_is_the_served_escape():
    a = tsc.answers_for(tsc.by_key("follow-up"), INTERVIEW, own_label=None, other_tasks=TASKS)
    assert a[1] == {"itemId": "i1", "chip": "none_of_these"}


def test_response_is_typed_text_with_each_why_answered():
    s = tsc.by_key("follow-up")
    body = tsc.response_body(s, [{"itemId": "f1", "optionIds": ["o0"]}], [{"dimension": tsc.PROBLEM_IMPORTANCE}])
    assert body["format"] == "TEXT" and body["recency"] is True and body["story"] == s.story
    assert body["followUps"] == [{"dimension": tsc.PROBLEM_IMPORTANCE, "text": s.whys[tsc.PROBLEM_IMPORTANCE],
                                  "how": "TYPED"}]
    assert "followUps" not in tsc.response_body(s, [], [])


# ------------------------------------------------------------------------------------------------ settled

def test_settled_names_what_is_still_read():
    standings = {"facts": {"problem": {"told": told(limits={"yours": [], "theirs": [],
                                                           "candidates": [{"words": "no photo", "count": 1}]})}}}
    waiting = tsc.settled(standings, {"ways": {"state": "GROUPING"}},
                          {"interview": {"anchoring": "ANCHORED"}, "experience": None})
    assert any("EXPERIENCE_READ" in w for w in waiting) and any("GROUPING" in w for w in waiting)
    assert any("TOPIC_CANDIDATES" in w for w in waiting)
    assert tsc.settled({}, {}, {"interview": {"anchoring": None}}) == ["the anchoring (INTERPRET)"]
    assert tsc.settled({"facts": {"problem": {"told": told(tellers=1)}}}, {"ways": {"state": "GROUPED"}},
                       {"interview": {"anchoring": "ANCHORED"}, "experience": exp()}) == []


def test_a_guess_needs_no_boxes_to_settle():
    assert tsc.settled({}, {}, {"interview": {"anchoring": "GUESSED"}, "experience": None}) == []


# ------------------------------------------------------------------------------------------------ the judgements

def _yours(t: dict, way: int, pain: int, limit: int) -> dict:
    t = copy.deepcopy(t)
    t["way"]["yours"]["count"], t["pain"]["yours"]["count"] = way, pain
    t["limits"]["yours"][0]["count"] = limit
    return t


def test_reinforce_passes_on_the_founders_rows_and_fails_on_a_new_topic():
    before = snap(told(), experience=None)
    after = snap(_yours(told(tellers=1), 1, 1, 1), experience=exp())
    v = tsc.judge(tsc.by_key("reinforce"), before, after, WALK)
    assert v.passed, [(c.what, c.served) for c in v.checks if not c.ok]
    t = _yours(told(tellers=1), 1, 1, 1)
    t["limits"]["theirs"] = [{"topicId": "x", "heading": "No record", "definition": None, "count": 1,
                              "phrasings": ["no record"]}]
    v = tsc.judge(tsc.by_key("reinforce"), before, snap(t, experience=exp()), WALK)
    assert not v.passed and any("no new topic" in c.what and not c.ok for c in v.checks)


def test_new_limitation_needs_a_topic_of_one_holding_their_word():
    before = snap(_yours(told(tellers=1), 1, 1, 1))
    t = _yours(told(tellers=2), 2, 2, 2)
    t["limits"]["theirs"] = [{"topicId": "x", "heading": "No proof of the pallet", "definition": "d", "count": 1,
                              "phrasings": ["no photo and no record of the pallet"]}]
    after = snap(t, experience=exp(ownLimits=["no photo of the pallet as it left"]))
    assert tsc.judge(tsc.by_key("new-limitation"), before, after, WALK).passed
    t["limits"]["theirs"] = []
    t["limits"]["candidates"] = [{"words": "no photo", "count": 1}]
    v = tsc.judge(tsc.by_key("new-limitation"), before, snap(t, experience=exp(ownLimits=["no photo"])), WALK)
    assert not v.passed


def test_new_pain_needs_a_pain_row_of_one():
    before = snap(_yours(told(tellers=2), 2, 2, 2))
    t = _yours(told(tellers=3), 3, 2, 3)
    t["pain"]["theirs"] = [{"label": "A credit after a dispute", "count": 1,
                            "words": ["the customer disputed it and we issued a credit"]}]
    after = snap(t, experience=exp(pain="a credit issued", painMatch="differs"))
    assert tsc.judge(tsc.by_key("new-pain"), before, after, WALK).passed
    t["pain"]["theirs"][0]["count"] = 2
    assert not tsc.judge(tsc.by_key("new-pain"), before, snap(t, experience=exp(painMatch="differs")), WALK).passed


def test_new_way_needs_the_line_the_panel_and_frequency():
    before = snap(_yours(told(tellers=3), 3, 2, 3))
    t = _yours(told(tellers=4), 3, 3, 4)
    t["way"]["theirs"] = [{"label": "Sizing freight by eye", "count": 1,
                           "words": ["a dimensioner at door twelve only, the rest by eye"]}]
    ways = {"state": "GROUPED", "read": 4, "groups": [{"label": "sampling", "count": 3, "founders": True},
                                                       {"label": "Sizing freight by eye", "count": 1,
                                                        "founders": False}]}
    items = [{"dimension": "problem.frequency", "question": "q", "answer": "Most times"}]
    after = snap(t, experience=exp(wayMatch="differs", way="by eye"), ways=ways, items=items)
    assert tsc.judge(tsc.by_key("new-way"), before, after, WALK).passed
    no_freq = snap(t, experience=exp(wayMatch="differs"), ways=ways, items=[])
    assert not tsc.judge(tsc.by_key("new-way"), before, no_freq, WALK).passed
    old_q = dict(WALK, frequency_question="How often does freight cross the dock faster than anyone can measure it?")
    assert not tsc.judge(tsc.by_key("new-way"), before, after, old_q).passed


def test_general_is_a_guess_set_aside():
    before = snap(_yours(told(tellers=4), 3, 3, 4))
    after = snap(_yours(told(tellers=4, guessed=1), 3, 3, 4), anchoring="GUESSED", experience=exp(guessed=True))
    assert tsc.judge(tsc.by_key("general"), before, after, WALK).passed
    counted = snap(_yours(told(tellers=5), 4, 4, 5), anchoring="ANCHORED", experience=exp())
    v = tsc.judge(tsc.by_key("general"), before, counted, WALK)
    assert not v.passed and any("GUESSED" in c.what and not c.ok for c in v.checks)


def test_follow_up_recorded_and_capped_at_three():
    s = tsc.by_key("follow-up")
    before = snap(_yours(told(tellers=4, guessed=1), 3, 3, 4))
    fu = [{"dimension": tsc.PROBLEM_IMPORTANCE, "question": "You said none of these. ...",
           "text": s.whys[tsc.PROBLEM_IMPORTANCE]}]
    after = snap(_yours(told(tellers=5, guessed=1), 4, 4, 5), experience=exp(), follow_ups=fu)
    walk = dict(WALK, whys=[{"dimension": tsc.PROBLEM_IMPORTANCE}])
    assert tsc.judge(s, before, after, walk).passed
    four = dict(WALK, whys=[{"dimension": d} for d in ("a", "b", "c", tsc.PROBLEM_IMPORTANCE)])
    assert not tsc.judge(s, before, after, four).passed
    assert not tsc.judge(s, before, snap(_yours(told(tellers=5, guessed=1), 4, 4, 5), experience=exp()), walk).passed


def test_a_refused_response_fails_the_scenario():
    before = snap(told())
    after = snap(_yours(told(tellers=1), 1, 1, 1), experience=exp())
    assert not tsc.judge(tsc.by_key("reinforce"), before, after, dict(WALK, status=422)).passed


def test_report_names_each_scenario_and_quotes_the_served():
    v = tsc.Verdict("general", "General answer")
    v.add("read as a guess: anchoring GUESSED", False, "ANCHORED", "GUESSED")
    text = tsc.report_markdown({"project_id": "p1", "started": "s"}, [v], tsc.link_checks(INTERVIEW))
    assert "| 1 | General answer | FAIL |" in text and "ANCHORED" in text and "`p1`" in text


# ------------------------------------------------------------------------------------------------ the rest of 182

def test_registry_reads_plain_name_beside_name():
    import yaml
    doc = copy.deepcopy(yaml.safe_load((ROOT / "tests" / "fixtures" / "registry" / "slice.yaml").read_text()))
    for d in doc["dimensions"]:
        d["plain_name"] = f"plain {d['key']}"
    registry = reg_mod.from_document(doc, check=False)
    assert all(d.plain_name == f"plain {d.key}" for d in registry.dimensions)
    assert reg_mod.check_invariants(registry) == reg_mod.check_invariants(reg_mod.from_document(
        {**doc, "dimensions": [{k: v for k, v in d.items() if k != "plain_name"} for d in doc["dimensions"]]},
        check=False))


def test_make_target_names_the_walker_and_it_is_never_collected():
    make = (ROOT / "Makefile").read_text()
    assert "e2e-182: venv" in make and "evals/e2e_182_told_scenarios.py" in make
    assert not (ROOT / "evals" / "test_e2e_182_told_scenarios.py").exists()
    src = (ROOT / "evals" / "e2e_182_told_scenarios.py").read_text()
    assert "pytest.mark.live" in src and "keel-backtest.test" in src


def test_backtest_card_reader_reads_326s_ids():
    from evals import backtest
    assert "dimension-under" in backtest.CARD_JS and "card-founder-mark" in backtest.CARD_JS
    assert 'count: t(either("dimension-count"' in backtest.STAGE_JS


def test_the_founders_seven_beats_after_319():
    assert sorted(tsc.FOUNDER_BEATS) == [1, 2, 3, 4, 5, 6, 7] and tsc.OPEN_BEATS == (4, 7)
    assert "bill of lading" in tsc.FOUNDER_BEATS[3] and "forklift" in tsc.FOUNDER_BEATS[4]
    assert "billed short" in tsc.FOUNDER_BEATS[5]
    assert tsc.next_beat({"next": 5}) == "5" and tsc.next_beat({"next": "check"}) == "check" and tsc.next_beat(None) == ""


def test_settled_waits_for_the_told_card_to_count_the_stranger():
    """Staging 1841d52: the boxes were on the record before the told card counted the teller."""
    before = snap(told(tellers=2))
    standings = {"facts": {"problem": {"told": told(tellers=2)}}}
    detail = {"interview": {"anchoring": "ANCHORED"}, "experience": exp()}
    assert "the told card not yet counting this teller" in tsc.settled(standings, {}, detail, before)
    assert tsc.settled({"facts": {"problem": {"told": told(tellers=3)}}}, {}, detail, before) == []
    guess = {"interview": {"anchoring": "GUESSED"}, "experience": None}
    assert "the told card not yet counting this guess" in tsc.settled(standings, {}, guess, before)
    assert tsc.settled({"facts": {"problem": {"told": told(tellers=2, guessed=1)}}}, {}, guess, before) == []
    assert tsc.settled(standings, {}, detail) == []          # without `before`, as before


def test_counted_reads_one_more_teller_or_guess():
    before = snap(told(tellers=2, guessed=1))
    anchored = {"interview": {"anchoring": "ANCHORED"}}
    guessed = {"interview": {"anchoring": "GUESSED"}}
    assert not tsc.counted({"facts": {"problem": {"told": told(tellers=2)}}}, anchored, before)
    assert tsc.counted({"facts": {"problem": {"told": told(tellers=3)}}}, anchored, before)
    assert tsc.counted({"facts": {"problem": {"told": told(tellers=2, guessed=2)}}}, guessed, before)
    assert not tsc.counted({}, {"interview": {"anchoring": None}}, before)


def test_report_carries_the_lags():
    text = tsc.report_markdown({}, [], [], [{"scenario": "Reinforce", "counted_s": 7.2, "settled_s": 9.6},
                                            {"scenario": "General answer", "counted_s": None, "settled_s": 300}])
    assert "| Reinforce | 7.2 | 9.6 |" in text and "| General answer | never | 300 |" in text


def test_the_story_asks_first_sentence_has_no_article_after_last():
    assert tsc.story_ask_faults("Think of your last shift. " + tsc.STORY_ASK) == []
    assert tsc.story_ask_faults("Think of your last a shift when freight crosses the dock. " + tsc.STORY_ASK)
    assert tsc.story_ask_faults(None)
