"""Spec 180 -- the story read back-test and the mirror of keel-cloud 298 (contract 109). FR-1 the 27 fixtures and
their expectations; FR-2 `harness/story_plan.py` -- keel-cloud 298's `StoryFollowUps.plan` and `refusal`, rule for rule
(the FR-6 cases of keel-cloud 298's `StoryFollowUpTest.ThePlan`, the guard's every rule, the constants pinned to the
Java source), the runner's request shape and refusals; FR-3 the scoring, the rule checks, the verdict and the sheet;
FR-4 the mirror -- the fake's order, the way question's frame, the second round on the way's window, the judge's rule,
contract 109 pinned, the fixed lines unchanged. Nothing paid, no stack, no model: every call here is a stub."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from evals import story_reads as sr
from harness import follow_ups as fu
from harness import interviewer_fake as fake
from harness import story_plan as sp
from stack.config import REPO_ROOT, load_config

CONFIG = load_config(validate=False)
CLOUD = Path(CONFIG.keel_cloud)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"
#: FR-4: keel-cloud 298's contract (the sixteen pins moved 108 -> 109 there; the harness had none at 108 -- 179's is 107).
CONTRACT_180 = 109
FIXTURES = REPO_ROOT / "fixtures" / "story-reads"
STORY = "We just check the bank feed every morning and sort it from there. Last Tuesday it was late again."
BOARD = {"steps": ["Pull the report", "Check it by hand", "Fix the lines"], "act": "checking the report by hand",
         "limits": [{"k": 0, "limit": "Seasonal workers' errors hide in the higher volumes"},
                    {"k": 1, "limit": "The hours do not match the rota"}],
         "cost": "A whole afternoon every run", "costs": [{"k": 0, "cost": "A whole afternoon every run"}]}


def _need(path: Path) -> Path:
    if not path.is_file():
        pytest.skip(f"no keel-cloud at {path}")
    return path


def _text(path: Path) -> str:
    return _need(path).read_text(encoding="utf-8")


def _result(**over) -> dict:
    base = {"way": "checked the report by hand", "way_match": "same", "limits_hit": [0], "own_limits": [],
            "pain": "a whole afternoon", "pain_match": "same", "pain_count": 1,
            "limit_questions": [{"k": 1, "question": "How do you handle the hours not matching?"}],
            "cost_questions": [{"k": 0, "question": "And a whole afternoon gone, how much does that cost you?"}],
            "way_question": None, "limits_followed": [], "costs_followed": []}
    base.update(over)
    return base


def _kinds(planned):
    return [(p.kind, p.limitK, p.costK, p.composed) for p in planned]


# ------------------------------------------------------------------------------------------------ FR-1 the fixtures

def test_the_27_fixtures_and_their_expectations_hold_the_readings_shape():
    cases = sr.load_cases()
    expected = sr.load_expected()
    assert len(cases) == 27 and sorted(cases) == sorted(expected)
    for case, context in cases.items():
        assert sorted(context) == ["answers", "board", "follow_ups", "story"], case
        assert context["story"]["prompt"] and context["story"]["text"], case
        board = context["board"]
        assert [l["k"] for l in board["limits"]] == list(range(len(board["limits"]))) and board["cost"], case
        assert board["costs"] == [{"k": 0, "cost": board["cost"]}], case
        want = expected[case]
        assert want["way"] in ("same", "differs", None) and isinstance(want["hit"], list), case
        assert isinstance(want["own"], bool) and want["pain"] in (True, False, None), case
        assert all(k.rstrip("?") in ("limit", "wayq", "way", "cost") for k in want["plan"]), case
        assert want["round2"] == bool(context["follow_ups"]), case
        if want["round2"]:
            assert [f["kind"] for f in context["follow_ups"]] == ["way"], case
    assert sorted(sr.load_cases("r2")) == ["auth-rob-r2-differs", "lien-ray-r2-null", "rest-ken-r2-same"]
    # the founder's realism rule: every story a person in that trade would say -- never a placeholder
    for case, context in cases.items():
        assert not re.search(r"\b(lorem|todo|placeholder)\b", context["story"]["text"], re.I), case


# ------------------------------------------------------------------------------------------- FR-2 the plan, rule for rule

def test_the_way_unknown_is_asked_alone_then_nothing_on_the_second_round():
    """keel-cloud 298 `theWayFirstAloneThenTheOrderAndTheCap` / `theSecondRound`: the way unknown -> `STORY_WAY` alone
    whatever the questions say; asked and still unknown -> nothing."""
    thin = _result(way=None, way_match=None, limits_hit=[], pain=None, pain_match=None, pain_count=None,
                   limit_questions=[{"k": 0, "question": "How do you handle seasonal workers?"},
                                    {"k": 1, "question": "How do you handle the hours not matching?"}])
    planned = sp.plan(thin, BOARD, None, STORY)
    assert _kinds(planned) == [("way", None, None, False)] and planned[0].text == sp.STORY_WAY
    assert sp.plan(thin, BOARD, None, STORY, [{"kind": "way"}]) == []
    assert sp.plan(dict(thin, way="  "), BOARD, None, STORY) == [sp.Planned.fixed("way")]
    assert sp.plan(None, BOARD, None, STORY) == []


def test_another_way_never_asks_the_founders_limitations():
    """keel-cloud 298 `anotherWayWithTheirOwnLimitation` / `anotherWayBare`: never a `limit_questions` entry; the way
    question where nothing of their own got in its way (refused or missing -> `STORY_LIMIT` once); nothing on the
    limitation side where `own_limits` names one; then the pending cost."""
    bare = _result(way="check the bank feed every morning", way_match="differs", limits_hit=[], pain=None,
                   pain_match=None, pain_count=None,
                   limit_questions=[{"k": 0, "question": "How do you handle seasonal workers?"},
                                    {"k": 1, "question": "How do you handle the hours not matching?"}],
                   way_question="When you check the bank feed each morning, what gets in your way?")
    refused: list = []
    planned = sp.plan(bare, BOARD, None, STORY, [], refused)
    assert _kinds(planned) == [("limit", None, None, True), ("cost", None, 0, True)] and refused == []
    assert planned[0].text == bare["way_question"]
    assert sr.kinds_of(planned, "differs") == ["wayq", "cost"]
    # refused by the guard (a number) or missing: the fixed line once
    for broken in ("When you check 2 feeds, what gets in your way?", None, "", "How do you handle it?"):
        refused = []
        planned = sp.plan(dict(bare, way_question=broken), BOARD, None, STORY, [], refused)
        assert _kinds(planned)[0] == ("limit", None, None, False) and planned[0].text == sp.STORY_LIMIT
        assert len(refused) == 1 and refused[0].kind == sp.WAY_QUESTION and refused[0].k is None
    # the pain said: the way question alone
    said = dict(bare, pain="late again", pain_match="same", pain_count=None)
    assert _kinds(sp.plan(said, BOARD, None, STORY)) == [("limit", None, None, True)]
    # their own limitation named: nothing on the limitation side, the cost alone
    own = dict(bare, own_limits=["the feed is a day behind"])
    assert _kinds(sp.plan(own, BOARD, None, STORY)) == [("cost", None, 0, True)]
    # no board: still their way said back
    assert _kinds(sp.plan(bare, None, None, STORY)) == [("limit", None, None, True), ("cost", None, None, False)]
    # the second round on another way: the way question, the cap less the way asked
    assert len(sp.plan(bare, BOARD, None, STORY, [{"kind": "way"}])) == 2


def test_the_founders_way_asks_the_missing_limitations_in_the_boards_order_then_the_cost():
    """keel-cloud 298 rule 3 (spec 287's): every board limitation not hit, in order, by `limit_questions`; a refused
    one `STORY_LIMIT` once and no further; the cost where pending; the cap of three."""
    planned = sp.plan(_result(), BOARD, None, STORY)
    assert _kinds(planned) == [("limit", 1, None, True)]
    pending = _result(limits_hit=[], pain=None, pain_match=None, pain_count=None,
                      limit_questions=[{"k": 0, "question": "How do you handle seasonal workers?"},
                                       {"k": 1, "question": "How do you handle the hours not matching?"}])
    planned = sp.plan(pending, BOARD, None, STORY)
    assert _kinds(planned) == [("limit", 0, None, True), ("limit", 1, None, True), ("cost", None, 0, True)]
    # the cap across rounds: the way already asked leaves room for two
    assert _kinds(sp.plan(pending, BOARD, None, STORY, [{"kind": "way"}])) == [("limit", 0, None, True),
                                                                              ("limit", 1, None, True)]
    assert sp.plan(pending, BOARD, None, STORY, [{"kind": "way"}, {"kind": "limit"}, {"kind": "limit"}]) == []
    # a refused limitation question: the fixed line once, no further limitation, the cost still
    refused: list = []
    broken = dict(pending, limit_questions=[{"k": 0, "question": "Seasonal workers?"},
                                            {"k": 1, "question": "How do you handle the hours not matching?"}])
    planned = sp.plan(broken, BOARD, None, STORY, [], refused)
    assert _kinds(planned) == [("limit", None, None, False), ("cost", None, 0, True)]
    assert planned[0].text == sp.STORY_LIMIT and [(r.kind, r.k, r.reason) for r in refused] == \
        [("limit", 0, sp.NOT_LIMIT_FRAME)]
    # a differing pain: the cost asked; a refused cost question: `STORY_COST`
    differs = _result(pain="three calls", pain_match="differs", cost_questions=[{"k": 0, "question": "Costly?"}])
    planned = sp.plan(differs, BOARD, None, STORY)
    assert _kinds(planned) == [("limit", 1, None, True), ("cost", None, None, False)] and planned[1].text == sp.STORY_COST
    # no board limitation and none named -> STORY_LIMIT; no board pain and none said -> STORY_COST
    none = {"steps": [], "act": None, "limits": [], "cost": None, "costs": []}
    planned = sp.plan(_result(limits_hit=[], pain=None, pain_match=None), none, None, STORY)
    assert [p.text for p in planned] == [sp.STORY_LIMIT, sp.STORY_COST]
    assert sp.plan(_result(limits_hit=[], own_limits=["the feed lags"]), none, None, STORY) == []


def test_the_guard_refuses_what_the_java_refuses_and_names_the_reason():
    """keel-cloud 298 `theGuard`: the frame, one sentence that is one question, 20 words, no digit, no founder name,
    the refused characters, the stranger's grammar, never six of their words in a row -- the Java's own reasons."""
    ok = "When you check the bank feed each morning, what gets in your way?"
    assert sp.refusal(ok, sp.WAY_QUESTION, "Ada", STORY) is None
    assert sp.refusal(None, sp.WAY_QUESTION, None, STORY) == sp.NO_QUESTION
    assert sp.refusal("   ", sp.LIMIT, None, STORY) == sp.NO_QUESTION
    assert sp.refusal("How do you handle it. Really?", sp.LIMIT, None, STORY) == sp.NOT_ONE_QUESTION
    assert sp.refusal("How do you handle it? Why?", sp.LIMIT, None, STORY) == sp.NOT_ONE_QUESTION
    assert sp.refusal("How do you handle it", sp.LIMIT, None, STORY) == sp.NOT_ONE_QUESTION
    assert sp.refusal("How do you handle " + "it and " * 10 + "that?", sp.LIMIT, None, STORY) == sp.OVER_WORDS
    assert sp.refusal("How do you handle 3 systems?", sp.LIMIT, None, STORY) == sp.A_NUMBER
    assert sp.refusal("How do you handle (this)?", sp.LIMIT, None, STORY) == sp.REFUSED_CHARS
    assert sp.refusal("How do you handle Ada's rota?", sp.LIMIT, "Ada", STORY) == sp.FOUNDERS_NAME
    assert sp.refusal("How do you handle Ada's rota?", sp.LIMIT, "Bo", STORY) is None
    assert sp.refusal("What about the rota?", sp.LIMIT, None, STORY) == sp.NOT_LIMIT_FRAME
    assert sp.refusal("How do you handle ?", sp.LIMIT, None, STORY) == sp.NOT_LIMIT_FRAME
    assert sp.refusal("And the afternoon, how much?", sp.COST, None, STORY) == sp.NOT_COST_FRAME
    assert sp.refusal("And , how much does that cost you?", sp.COST, None, STORY) == sp.NOT_COST_FRAME
    assert sp.refusal("Where you check the feed, what gets in your way?", sp.WAY_QUESTION, None, STORY) == sp.NOT_WAY_FRAME
    assert sp.refusal("When you , what gets in your way?", sp.WAY_QUESTION, None, STORY) == sp.NOT_WAY_FRAME
    # the stranger's grammar (StrangerGrammar.fault): Y1 you and they in one sentence
    y1 = sp.refusal("And the subs calling about their money, how much does that cost you?", sp.COST, None, STORY)
    assert y1 is not None and y1.startswith(sp.GRAMMAR + "Y1:")
    assert sp.grammar_fault("Did you be unable to find it?") and sp.grammar_fault("Did you be unable to find it?").startswith("Y3")
    assert sp.grammar_fault("Have had the list come out of the system?").startswith("Y4")
    assert sp.grammar_fault("Why did nobody never check it?").startswith("Y5")
    assert sp.grammar_fault("You checked it yourself?").startswith("Y2")
    assert sp.grammar_fault("How do you handle the hours not matching?") is None
    assert sp.grammar_fault("And errors getting through, how much does that cost you?") is None
    assert sp.grammar_fault("When you cube every pallet at the door, what gets in your way?") is None
    # six of their words in a row
    quoted = "How do you handle check the bank feed every morning and sort?"
    assert sp.refusal(quoted, sp.LIMIT, None, STORY) == sp.QUOTED
    assert sp.quotes("we just check the bank feed every", STORY) and not sp.quotes("the bank feed", STORY)
    assert not sp.quotes("anything at all here is fine", None)
    assert sp.words("  a  b c ") == 3 and sp.words(None) == 0


def test_the_ports_constants_are_the_javas():
    """The port pinned to keel-cloud's source as merged: the cap, the frames, the quoted run, the reasons, the spoken
    cap, the three fixed lines (unchanged by 298), the contract's `way_question`, the fake's null, the delivery
    sentence of the instruction."""
    java = _text(JAVA / "application/StoryFollowUps.java")
    assert "public static final int MAX = 3;" in java and sp.MAX == 3
    assert f'LIMIT_FRAME = "{sp.LIMIT_FRAME}"' in java
    assert f'COST_OPENS = "{sp.COST_OPENS}"' in java and f'COST_CLOSES = "{sp.COST_CLOSES}"' in java
    assert f'WAY_OPENS = "{sp.WAY_OPENS}"' in java and f'WAY_CLOSES = "{sp.WAY_CLOSES}"' in java
    assert f"QUOTED_RUN = {sp.QUOTED_RUN};" in java
    assert 'WAY_QUESTION = "way_question"' in java
    for reason in (sp.NO_QUESTION, sp.NOT_ONE_QUESTION, sp.A_NUMBER, sp.REFUSED_CHARS, sp.FOUNDERS_NAME,
                   sp.NOT_LIMIT_FRAME, sp.NOT_COST_FRAME, sp.NOT_WAY_FRAME, sp.QUOTED):
        assert reason.replace("'", "'") in java.replace("\\'", "'"), reason
    assert '"over " + SpokenForm.STEM_MAX_WORDS + " words"' in java
    assert f"STEM_MAX_WORDS = {sp.STEM_MAX_WORDS};" in _text(JAVA / "domain/vectors/SpokenForm.java")
    composer = _text(JAVA / "application/interviewer/PassageComposer.java")
    assert f'STORY_WAY = "{sp.STORY_WAY}"' in composer and f'STORY_LIMIT = "{sp.STORY_LIMIT}"' in composer
    assert f'STORY_COST = "{sp.STORY_COST}"' in composer
    assert (sp.STORY_WAY, sp.STORY_LIMIT, sp.STORY_COST) == (fake.STORY_WAY, fake.STORY_LIMIT, fake.STORY_COST)
    contracts = _text(JAVA / "application/story/StoryContracts.java")
    assert 'properties.put("way_question", nullableString(200));' in contracts
    assert '"cost_questions", "way_question", "limits_followed"' in contracts
    assert 'result.put("way_question", "differs".equals(result.get("way_match"))' in \
        _text(JAVA / "application/story/FakeStoryReadings.java")
    reading = _text(JAVA / "application/ExperienceReading.java")
    assert "WAY_QUESTION_WORDS = 20;" in reading
    instruction = _text(CLOUD / sr.INSTRUCTION)
    assert ("You deliver the JSON object by calling the `StructuredOutput` tool with it as the input -- never as text, "
            "never with prose before or after it.") in instruction
    assert "`way_question` -- one question where `way_match` is `differs` and `own_limits` is empty" in instruction
    draft = CLOUD / "canon/drafts/inference-instructions-draft/story/experience-read.md"
    if draft.is_file():
        body = draft.read_text(encoding="utf-8").split("## Instruction", 1)[1].strip()
        assert body.split("\n", 1)[-1].strip() in instruction or instruction.strip() in body


def test_the_request_is_the_executors_shape_and_the_read_is_parsed():
    """FR-2: the Messages body (the tool offered, tool_choice unset, adaptive thinking, the effort explicit, the
    charge's max_tokens); a `tool_use` read, a prose read parsed from the text, an error read."""
    request = {"system": "S", "prompt": "P", "envelope": {"type": "object"}, "max_tokens": 48000}
    body = sr.body_of(request)
    assert body == {"model": "claude-sonnet-5-5", "max_tokens": 48000, "system": "S",
                    "messages": [{"role": "user", "content": "P"}],
                    "tools": [{"name": "StructuredOutput", "input_schema": {"type": "object"}}],
                    "thinking": {"type": "adaptive"}, "output_config": {"effort": "medium"}}
    assert "tool_choice" not in body and sr.TIMEOUT_S == 120

    class Response:
        def __init__(self, status, payload):
            self.status_code, self._payload = status, payload

        def json(self):
            return self._payload

    calls = []

    def post(url, json=None, timeout=None, headers=None):
        calls.append({"url": url, "timeout": timeout, "headers": headers, "body": json})
        return Response(200, {"content": [{"type": "tool_use", "name": "StructuredOutput",
                                           "input": {"outcome": "COMPLETED", "result": _result()}}],
                              "usage": {"input_tokens": 10, "output_tokens": 5}, "stop_reason": "tool_use",
                              "model": "claude-sonnet-5-5"})
    read = sr.read_once(body, "sk-test", post=post)
    assert read["envelope"]["result"]["way_match"] == "same" and read["prose"] is False and read["error"] is None
    assert read["output_tokens"] == 5 and calls[0]["timeout"] == 120 and calls[0]["url"] == sr.API_URL
    assert calls[0]["headers"]["x-api-key"] == "sk-test" and "sk-test" not in json.dumps(read)
    prose = sr.read_once(body, "k", post=lambda *a, **k: Response(200, {
        "content": [{"type": "text", "text": 'Here: {"outcome": "COMPLETED", "result": {"way": null}} done'}],
        "usage": {}, "stop_reason": "end_turn"}))
    assert prose["prose"] is True and prose["envelope"] == {"outcome": "COMPLETED", "result": {"way": None}}
    failed = sr.read_once(body, "k", post=lambda *a, **k: Response(400, {"error": {"message": "bad"}}))
    assert failed["error"].startswith("HTTP 400") and failed["envelope"] is None and failed["prose"] is False


# ------------------------------------------------------------------------------------------- FR-3 the score and the verdict

def _case(**over):
    context = {"story": {"prompt": "p", "text": STORY}, "board": BOARD, "follow_ups": [], "answers": []}
    context.update(over)
    return context


def _read(result, secs=2.0, prose=False, error=None):
    return {"secs": secs, "output_tokens": 300, "input_tokens": 7000, "envelope": None if result is None else
            {"outcome": "COMPLETED", "result": result}, "prose": prose, "error": error}


def test_a_read_is_scored_against_the_expectation_and_the_rules():
    want = {"way": "same", "hit": [0], "own": False, "pain": True, "plan": ["limit", "cost?"], "round2": False}
    row = sr.score("c", 1, _case(), want, _read(_result()))
    assert (row["ok_way"], row["ok_hit"], row["ok_own"], row["ok_pain"], row["ok_plan"]) == (True,) * 5
    assert row["kinds"] == ["limit"] and all(row["checks"].values()) and row["refused"] == []
    # a miss on each mark
    assert not sr.score("c", 1, _case(), dict(want, way="differs"), _read(_result()))["ok_way"]
    assert not sr.score("c", 1, _case(), dict(want, hit=[0, 1]), _read(_result()))["ok_hit"]
    assert not sr.score("c", 1, _case(), dict(want, own=True), _read(_result()))["ok_own"]
    assert not sr.score("c", 1, _case(), dict(want, pain=False), _read(_result()))["ok_pain"]
    assert sr.score("c", 1, _case(), dict(want, pain=None), _read(_result(pain=None)))["ok_pain"]
    assert not sr.score("c", 1, _case(), dict(want, plan=["limit", "limit"]), _read(_result()))["ok_plan"]
    assert sr.plan_right(["limit", "cost"], ["limit", "cost?"]) and sr.plan_right([], []) and not sr.plan_right(["way"], [])
    assert sr.plan_right(["wayq"], ["wayq", "cost?"]) and not sr.plan_right(["limit"], ["wayq", "cost?"])
    # the rule checks on the plan against the read: another way, the way unknown, the second round, the way question
    differs = _result(way="the bank feed", way_match="differs", limits_hit=[], own_limits=[],
                      way_question="When you check the bank feed each morning, what gets in your way?")
    row = sr.score("c", 1, _case(), {"way": "differs", "hit": [], "own": False, "pain": True, "plan": ["wayq"],
                                     "round2": False}, _read(differs))
    assert row["kinds"] == ["wayq"] and all(row["checks"].values()) and row["ok_plan"]
    thin = _result(way=None, way_match=None, limits_hit=[], pain=None, pain_match=None)
    row = sr.score("c", 1, _case(), {"way": None, "hit": [], "own": False, "pain": None, "plan": ["way"],
                                     "round2": False}, _read(thin))
    assert row["kinds"] == ["way"] and all(row["checks"].values())
    row = sr.score("c", 1, _case(follow_ups=[{"kind": "way", "k": None, "question": sp.STORY_WAY, "answer": "x"}]),
                   {"way": None, "hit": [], "own": False, "pain": None, "plan": [], "round2": True}, _read(thin))
    assert row["kinds"] == [] and all(row["checks"].values())
    # a plan that broke a rule is named (a hand-made plan: the port never writes one)
    planned = [sp.Planned("limit", 0, None, "How do you handle seasonal workers?", True)]
    checks = sr.rule_checks(differs, planned, round2=False, story=STORY)
    assert checks[sr.RULE_NO_LIMIT_ON_ANOTHER_WAY] is False and checks[sr.RULE_WAY_QUESTION] is False
    assert sr.rule_checks(thin, [], round2=False, story=STORY)[sr.RULE_WAY_ALONE] is False
    assert sr.rule_checks(thin, [sp.Planned.fixed("way")], round2=True, story=STORY)[sr.RULE_NOTHING_ON_ROUND_TWO] is False
    bad = sr.rule_checks(differs, [sp.Planned("limit", None, None, "When you check 2 feeds, what gets in your way?", True)],
                         round2=False, story=STORY)
    assert bad[sr.RULE_WAY_QUESTION] is False
    # an empty read: every mark a miss, every rule a break, named
    row = sr.score("c", 1, _case(), want, _read(None, error="HTTP 500: down"))
    assert row["empty"] and not row["ok_way"] and not any(row["checks"].values())


def test_the_verdict_holds_the_gate_and_names_the_case_and_the_rule():
    want = {"way": "same", "hit": [0], "own": False, "pain": True, "plan": ["limit", "cost?"], "round2": False}
    rows = [sr.score("c", i, _case(), want, _read(_result(), secs=1.0 + i / 10)) for i in range(1, 11)]
    v = sr.verdict(rows)
    assert v["pass"] and v["n"] == 10 and v["way"] == 10 and v["rules"] == 40 and v["p90"] == 1.9 and v["prose"] == 0
    # p90 past 4 s
    slow = rows[:-1] + [sr.score("c", 10, _case(), want, _read(_result(), secs=9.0))]
    assert sr.verdict(slow)["pass"] and sr.verdict(slow)["over_8s"] == 1              # one slow read is not the p90
    slower = [sr.score("c", i, _case(), want, _read(_result(), secs=5.0)) for i in range(1, 11)]
    v = sr.verdict(slower)
    assert not v["pass"] and any("p90" in r for r in v["reasons"])
    # prose
    v = sr.verdict(rows[:-1] + [sr.score("c", 10, _case(), want, _read(_result(), prose=True))])
    assert not v["pass"] and "prose 1 (must be 0)" in v["reasons"]
    # a mark under its floor: hit at 70 %
    off = [sr.score("c", i, _case(), dict(want, hit=[0, 1]) if i <= 3 else want, _read(_result()))
           for i in range(1, 11)]
    v = sr.verdict(off)
    assert not v["pass"] and any(r.startswith("hit 7/10") for r in v["reasons"])
    # a rule break names the case and the rule
    broken = sr.score("auth-x", 2, _case(), want, _read(_result()))
    broken["checks"][sr.RULE_WAY_ALONE] = False
    v = sr.verdict(rows + [broken])
    assert not v["pass"] and v["failed_rules"] == [("auth-x", 2, sr.RULE_WAY_ALONE)]
    assert f"auth-x r2: {sr.RULE_WAY_ALONE}" in v["reasons"]
    assert not sr.verdict([])["pass"]


def test_the_sheet_carries_the_head_lines_the_baseline_and_every_read():
    want = {"way": "same", "hit": [0], "own": False, "pain": True, "plan": ["limit", "cost?"], "round2": False}
    rows = [sr.score("pay-p1-same-all", i, _case(), want, _read(_result())) for i in (1, 2)]
    v = sr.verdict(rows)
    meta = {"started": "20261130T230000Z", "cloud": "93be24e7", "eval": "abc1234", "contract": 109,
            "instruction_sha": "deadbeef", "cases": 1, "runs": 2, "bundle": "runs/x", "seconds": 12,
            "input_tokens": 14000, "output_tokens": 600, "usd": 0.03}
    sheet = sr.sheet_markdown(meta, rows, v)
    assert "# The story read back-test -- spec 180 (keel-cloud 298), 20261130T230000Z" in sheet
    assert "The baseline of 2026-11-30 (the reference): 81 reads, p50 2.1 s, p90 3.1 s" in sheet
    assert "- **PASS**" in sheet and "- rung: n=2 p50=2.0s p90=2.0s" in sheet
    assert "- accuracy: way 2/2 hit 2/2 own 2/2 pain 2/2" in sheet and "- plan: right 2/2" in sheet
    assert "- rule checks: 8/8" in sheet and "| `pay-p1-same-all` | 1 | 2.0 | 300 | whopq | same | [0] |" in sheet
    assert "limit: How do you handle the hours not matching?" in sheet
    broken = sr.score("auth-x", 1, _case(), want, _read(_result()))
    broken["checks"][sr.RULE_WAY_ALONE] = False
    failed = sr.sheet_markdown(meta, rows + [broken], sr.verdict(rows + [broken]))
    assert "- **FAIL**: auth-x r1: the way alone" in failed and "### The rule breaks" in failed
    dry = sr.sheet_markdown(dict(meta, dry=True), [], sr.verdict([]))
    assert "DRY: every request built and printed, nothing called, nothing paid" in dry and "Verdict" not in dry


def test_the_run_refuses_without_a_key_and_builds_the_requests_dry(tmp_path, monkeypatch):
    """FR-5: no key -> refused by name, nothing called; the key is never printed. (The DRY build itself needs the
    cloud's compiled classes and a JDK: skipped here where either is missing, exercised by `DRY=1 make story-reads`.)"""
    code = sr.main(["--k", "pay-p1"], env={})
    assert code == 2
    assert sr.main(["--k", "no-such-case", "--dry-run"], env={}) == 2
    classes = CLOUD / sr.PLAN_CLASS
    if not classes.is_file():
        pytest.skip("no compiled keel-cloud classes beside the harness")
    out = tmp_path / "dry"
    code = sr.main(["--k", "pay-p4-thin", "--dry-run", "--out", str(out)], env={"ANTHROPIC_API_KEY": "sk-never-sent"})
    assert code == 0
    request = json.loads((out / "requests" / "pay-p4-thin.req.json").read_text(encoding="utf-8"))
    assert request["max_tokens"] == 48000 and request["system"].startswith("You are Keel's local inference executor")
    assert "way_question" in request["envelope"]["properties"]["result"]["required"]
    assert "<<<KEEL-DATA" in request["prompt"] and STORY not in request["prompt"]
    assert "You deliver the JSON object by calling the `StructuredOutput` tool" in request["prompt"]
    assert "sk-never-sent" not in (out / sr.SHEET_NAME).read_text(encoding="utf-8")
    assert not (out / "reads").exists()


# ------------------------------------------------------------------------------------------------- FR-4 the mirror

def test_the_fakes_order_frame_and_answer_follow_298():
    assert fake.STORY_FOLLOW_UP_ORDER == ("way", "limit", "cost") and fake.MAX_STORY_FOLLOW_UPS == sp.MAX
    q = "When you cube every pallet at the door, what gets in your way?"
    assert fake.WAY_FRAME.match(q) and fake.story_follow_up_kind(q) == "limit"
    said = fake.follow_up_answer(q)
    assert said.startswith("When I cube every pallet at the door,") and not re.search(r"\d", said)
    assert fake.follow_up_answer(q, ["Scripted."], 0) == "Scripted."
    assert sp.refusal(q, sp.WAY_QUESTION, None, "I cube them at the door.") is None
    # the judge's rule 2 on the way question: their way said back (code's read beside the judge)
    assert fu.way_said_back(q, "We cube every pallet right at the door before it goes on the truck")
    assert not fu.way_said_back(q, "We weigh the trucks on the bridge")
    assert not fu.way_said_back("How do you handle seasonal workers?", "seasonal workers")
    read = fu.code_reads({"text": q, "spoken": q, "clip": {"url": "/v2/clips/1"}},
                         answer="I cube every pallet at the door", fallback=None, stored=q)
    assert read["answer_said_back"] and read["one_question_mark"] and read["within_cap"]
    prompt = fu.prompt_template()
    assert "On the story's way question" in prompt and "THEIR WAY" in prompt


def test_contract_109_the_second_round_on_the_ways_window_and_the_fixed_lines():
    """FR-4: `x-keel-contract` 109 (keel-cloud 298); the `story_follow_up` window's reply documented with
    `storyFollowUps` (the second round); the kinds unchanged; the fixed lines unchanged."""
    spec = _text(CLOUD / "canon/openapi-v2.yaml")
    assert int(re.search(r"x-keel-contract: (\d+)", spec).group(1)) >= CONTRACT_180
    flat = " ".join(spec.split())
    assert "Spec 298 (FR-3, contract 109): THE SECOND ROUND AFTER THE WAY" in flat
    assert "the way's window answers with `storyFollowUps`, the second round" in flat
    assert re.search(r"kind:\s*\{\s*type: string,\s*enum: \[limit, way, cost\]", spec) or \
        "enum: [limit, way, cost]" in spec
    service = _text(JAVA / "application/StoryFollowUpService.java")
    assert "composeAgain" in service and "round=" in service
    interview = _text(JAVA / "application/InterviewService.java")
    assert "secondRound" in interview
    for line in (fake.STORY_WAY, fake.STORY_LIMIT, fake.STORY_COST):
        assert f'"{line}"' in _text(JAVA / "application/interviewer/PassageComposer.java")
