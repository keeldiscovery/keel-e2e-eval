"""Spec 183 -- the story rules at instruction level (keel-cloud 349). FR-1 / FR-2 the board and the sixteen cases;
FR-4 `harness/story_plan_349.py` -- keel-cloud 349's `StoryFollowUps.plan`, `topLimits` and `refusal`, rule for rule,
pinned to the Java where a sibling with 349 is named; FR-3 / FR-5 the case runner and the checks on a recorded reader
(each case's hand-written read makes the case's expected plan); FR-6 the report; the refusals. Nothing paid, no
network, no JVM (but the one oracle test, skipped unless `KEEL_CLOUD_DIR` names a compiled keel-cloud with 349)."""

from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

import pytest

from evals import story_rules as rules
from evals import topics as tp
from harness import story_plan_349 as sp

LQ = {0: "How do you handle freight that never gets measured?",
      1: "How do you handle a size on the paperwork you can't trust?",
      2: "How do you handle trips to the station clogging the dock?"}
CQ = "And oversized shipments billed short, how much does that cost you?"
TAPE_Q = "When you tape and weigh every pallet at the door, what gets in your way?"
TAPE_CQ = "When you tape and weigh every pallet at the door, what does it cost you?"
REPORT_Q = "When you work off the variance report, what gets in your way?"
REPORT_CQ = "When you work off the variance report, what does it cost you?"
OURS = "a sample through the dimensioner, the rest off the paperwork"


def ideal(way=OURS, match="same", hit=(), own=(), pain=None, pain_match=None, wayq=None, waycq=None) -> dict:
    """A read as `experience-read.md` asks for it: a limit question for every topic not hit (k2 included -- code asks
    only the top two), a cost question where the cost is not said or differs, the other way's two where they apply."""
    if way is None:
        match = None
    pending = pain is None or pain_match == "differs"
    return {"way": way, "way_match": match, "limits_hit": list(hit), "hits": [{"k": k, "words": "x"} for k in hit],
            "own_limits": list(own), "pain": pain, "pain_match": pain_match if pain else None, "pain_count": None,
            "limit_questions": [{"k": k, "question": LQ[k]} for k in range(3) if k not in hit],
            "cost_questions": [{"k": 0, "question": CQ}] if pending else [],
            "way_question": wayq, "way_cost_question": waycq, "limits_followed": [], "costs_followed": []}


BILLED = "oversized stuff goes out billed short"
#: Each case's right read(s), round by round, and the INTERPRET word.
IDEAL = {
    "T1": ([ideal(hit=(0, 1, 2), pain=BILLED, pain_match="same")], "ANCHORED"),
    "T2": ([ideal(pain=BILLED, pain_match="same")], "ANCHORED"),
    "T3": ([ideal()], "ANCHORED"),
    "T4": ([ideal(hit=(0,), pain=BILLED, pain_match="same")], "ANCHORED"),
    "T4b": ([ideal(hit=(0, 1), pain=BILLED, pain_match="same")], "ANCHORED"),
    "T5": ([ideal(own=("camera can't read black shrink-wrap",), pain=BILLED, pain_match="same")], "ANCHORED"),
    "T6": ([ideal(hit=(0, 1), pain="tearing trailers down and reloading", pain_match="differs")], "ANCHORED"),
    "T7": ([ideal(way="every pallet taped and weighed at the door", match="differs",
                  own=("tape's no good on crated stuff",), pain="two extra guys every night",
                  pain_match="differs")], "ANCHORED"),
    "T8": ([ideal(way="every pallet taped and weighed at the door", match="differs", wayq=TAPE_Q, waycq=TAPE_CQ)],
           "ANCHORED"),
    "T9": ([ideal(way="tape and weigh every pallet at the door", match="differs",
                  own=("tape's no good on crated freight",), waycq=TAPE_CQ)], "ANCHORED"),
    "T10": ([ideal(way="go off the variance report next morning", match="differs",
                   pain="billed under its real size", pain_match="same", wayq=REPORT_Q)], "ANCHORED"),
    "T11": ([ideal(way=None), ideal()], "ANCHORED"),
    "T12": ([ideal(way=None), ideal(way=None)], "GUESSED"),
    "T13": ([ideal()], "ANCHORED"),
    "T14": ([ideal()], "ANCHORED"),
    "T15": ([ideal(way=None), ideal()], "ANCHORED"),
}


def fake_seam(plan_oracle=None):
    """The seam's four ops without a JVM: the requests carry their op and text; `plan` is the mirror's own (or
    `plan_oracle`'s, to make a disagreement)."""
    def seam(op, **kw):
        if op == "constants":
            return {"story_prompt": sp.STORY_PROMPT, "story_way": sp.STORY_WAY, "story_limit": sp.STORY_LIMIT,
                    "story_cost": sp.STORY_COST, "longest": sp.LONGEST, "top_limits": sp.TOP_LIMITS}
        if op in ("read_request", "interpret_request"):
            return {"system": "S", "prompt": f"{op}:{kw['text']}", "envelope": {"type": "object"},
                    "max_tokens": 1000, "context": {"follow_ups": kw.get("follow_ups")}}
        if op == "plan":
            if plan_oracle is not None:
                return plan_oracle(**kw)
            return [p.as_dict() for p in sp.plan(kw["result"], rules.plan_board(kw["board"]), None, kw["story"],
                                                 kw["asked"])]
        raise AssertionError(op)
    return seam


def recorded(reads: dict[str, tuple[list, str]], calls: list | None = None):
    """A recorded reader: `call(request, model, tag)` -> the read `story_reads.read_once` would return for the case's
    hand-written result (round by the tag), `INTERPRET`'s word on the interpret tag."""
    def call(request, model, tag):
        case, _, what = tag.split("-", 2)
        if calls is not None:
            calls.append({"tag": tag, "model": model, "prompt": request["prompt"]})
        results, word = reads[case]
        if what.startswith("interpret"):
            assert model == rules.INTERPRET_MODEL
            result = {"invitationId": "x", "anchoring": word, "unprompted": [], "flags": []}
        else:
            assert model == rules.READ_MODEL
            result = results[int(what[-1]) - 1]
        return {"secs": 1.0, "input_tokens": 100, "output_tokens": 50, "envelope": {"outcome": "COMPLETED",
                                                                                     "result": result},
                "prose": False, "error": None, "text": ""}
    return call


def _cases():
    return {c["id"]: c for c in rules.load_cases()}


# ------------------------------------------------------------------------------------------- FR-1 / FR-2 the fixtures

def test_the_board_is_the_founders_transload_board():
    board = rules.load_board()
    assert [t["heading"] for t in board["topics"]] == ["Most freight never gets measured",
                                                       "Paperwork size nobody can trust", "Station trips clog the dock"]
    assert [t["rank"] for t in board["topics"]] == [1, 2, 3] and [t["k"] for t in board["topics"]] == [0, 1, 2]
    assert board["cost"] == "Oversized shipments get out billed short"
    assert board["person"]["actor_plural"] == "dock supervisors at LTL carriers, cross-dock terminals in the U.S."
    assert board["person"]["job"] == "get every shipment built at its true size without slowing the dock down"
    assert board["act"] == ("sending a sample of shipments through the dimensioning station and building everything "
                            "by the size on the paperwork")
    assert len(board["steps"]) == 4 and "dimensioning station" in board["steps"][0]


def test_the_sixteen_cases_and_their_shape():
    cases = rules.load_cases()
    assert [c["id"] for c in cases] == ["T1", "T2", "T3", "T4", "T4b", "T5", "T6", "T7", "T8", "T9", "T10", "T11",
                                        "T12", "T13", "T14", "T15"]
    tokens = re.compile(r"^(way|limit:[0-9]|cost|wayq|waycostq)\??$")
    for c in cases:
        assert c["story"].strip() and c["what"].strip() and c["interpret"] in ("ANCHORED", "GUESSED")
        assert len(c["rounds"]) == (2 if c.get("way_answer") else 1), c["id"]
        for want in c["rounds"]:
            assert set(want) <= {"way", "hit", "own", "pain", "pain_match", "plan"}, c["id"]
            assert all(tokens.match(t) for t in want.get("plan") or []), c["id"]
            # the third-ranked topic is never expected to be asked
            assert "limit:2" not in (want.get("plan") or []) and "limit:2?" not in (want.get("plan") or [])
        if c.get("way_answer"):
            assert c["rounds"][0] == {"way": None, "plan": ["way"]}
    assert [c["id"] for c in cases if c["guess"] == "GUESSED"] == ["T12"]
    # every story is spoken plainly: no founder's heading read back, no digit
    for c in cases:
        assert not re.search(r"\d", c["story"] + (c.get("way_answer") or "")), c["id"]


def test_the_cases_load_by_id_or_needle():
    assert [c["id"] for c in rules.load_cases("T4")] == ["T4"]
    assert [c["id"] for c in rules.load_cases("t4b")] == ["T4b"]
    assert rules.load_cases("nope") == []


# ------------------------------------------------------------------------------------------------ FR-4 the mirror

def _board(ranks=(1, 2, 3), theirs=()):
    topics = [{"rank": r, **({"theirs": True} if k in theirs else {})} for k, r in enumerate(ranks)]
    return {"limits": [{"k": k, "heading": f"h{k}"} for k in range(len(ranks))], "cost": "billed short",
            "topics": topics}


def test_top_limits_by_rank_never_the_third_and_the_rows_board():
    assert sp.top_limits(_board()) == [0, 1]
    assert sp.top_limits(_board(ranks=(3, 1, 2))) == [1, 2]
    assert sp.top_limits(_board(ranks=(None, None, None))) == [0, 1]           # no rank: its place
    assert sp.top_limits(_board(ranks=(2, None, 1))) == [2, 0]                 # k1 ranks by place (2), after k0
    assert sp.top_limits(_board(ranks=(1, 2, None), theirs=(0,))) == [1, 2]    # a strangers' topic is never asked
    rows = {"limits": [{"k": 0, "limit": "a"}, {"k": 1, "limit": "b"}, {"k": 2, "limit": "c"}], "cost": "x"}
    assert sp.top_limits(rows) == [0, 1] and sp.top_limits(None) == []
    assert sp.top_limits({"limits": [{"k": 0, "limit": "a"}]}) == [0]


def test_the_plan_the_way_alone_then_nothing_after_it_was_asked():
    way = {"kind": "way", "k": None, "question": sp.STORY_WAY, "answer": "dunno"}
    planned = sp.plan(ideal(way=None), _board(), None, "s")
    assert [(p.kind, p.text, p.composed) for p in planned] == [("way", "How do you do it today?", False)]
    assert sp.plan(ideal(way=None), _board(), None, "s", [way]) == []
    assert sp.plan(None, _board(), None, "s") == []


def test_the_plan_on_the_founders_way_two_top_topics_then_one_cost():
    planned = sp.plan(ideal(), _board(), None, "s")
    assert [sp.token(p, "same") for p in planned] == ["limit:0", "limit:1", "cost"]
    assert planned[2].text == CQ and planned[2].costK == 0 and all(p.composed for p in planned)
    # ranks move the two asked; the third-ranked is never asked, hit or not
    assert [sp.token(p, "same") for p in sp.plan(ideal(), _board(ranks=(3, 1, 2)), None, "s")] == \
        ["limit:1", "limit:2", "cost"]
    assert [sp.token(p, "same") for p in sp.plan(ideal(hit=(0, 1)), _board(), None, "s")] == ["cost"]
    # a topic already asked is not asked again; nor the cost once asked
    asked = [{"kind": "limit", "k": 0}, {"kind": "cost", "k": 0}]
    assert [sp.token(p, "same") for p in sp.plan(ideal(), _board(), None, "s", asked)] == ["limit:1"]
    # the cost said and the same: no cost question; said and differs: the board's cost asked
    assert [sp.token(p, "same") for p in sp.plan(ideal(hit=(0, 1), pain="x", pain_match="same"), _board(), None,
                                                 "s")] == []
    assert [sp.token(p, "same") for p in sp.plan(ideal(hit=(0, 1), pain="x", pain_match="differs"), _board(), None,
                                                 "s")] == ["cost"]


def test_a_refused_limitation_falls_to_the_fixed_line_once_and_no_further():
    read = ideal()
    read["limit_questions"][0]["question"] = "How do you handle the 3 pallets?"
    refused = []
    planned = sp.plan(read, _board(), None, "s", (), refused)
    assert [(p.kind, p.limitK, p.text, p.composed) for p in planned] == \
        [("limit", None, "What gets in your way?", False), ("cost", None, CQ, True)]
    assert [sp.token(p, "same") for p in planned] == ["limit!", "cost"]
    assert refused[0].k == 0 and refused[0].reason == sp.A_NUMBER
    # a k-less limitation already asked: nothing in its place
    planned = sp.plan(read, _board(), None, "s", [{"kind": "limit", "k": None}])
    assert [sp.token(p, "same") for p in planned] == ["cost"]
    # a refused cost question: the fixed line
    read = ideal()
    read["cost_questions"][0]["question"] = "How much is it?"
    assert [p.text for p in sp.plan(read, _board(), None, "s")][-1] == "What does it cost you?"


def test_the_plan_on_another_way_their_way_said_back_never_the_board():
    planned = sp.plan(ideal(way="tape", match="differs", wayq=TAPE_Q, waycq=TAPE_CQ), _board(), None, "s")
    assert [(sp.token(p, "differs"), p.kind, p.limitK, p.costK) for p in planned] == \
        [("wayq", "limit", None, None), ("waycostq", "cost", None, None)]
    # their own limitation named: only the cost; a cost said: only the way question; both: nothing
    assert [sp.token(p, "differs") for p in sp.plan(ideal(way="t", match="differs", own=("x",), waycq=TAPE_CQ),
                                                    _board(), None, "s")] == ["waycostq"]
    assert [sp.token(p, "differs") for p in sp.plan(ideal(way="t", match="differs", pain="y", pain_match="same",
                                                          wayq=TAPE_Q), _board(), None, "s")] == ["wayq"]
    assert sp.plan(ideal(way="t", match="differs", own=("x",), pain="y", pain_match="differs"), _board(), None,
                   "s") == []
    # refused or missing: the fixed lines; asked already: not again
    planned = sp.plan(ideal(way="t", match="differs", wayq=None, waycq="When you tape, what gets in your way?"),
                      _board(), None, "s")
    assert [(p.text, p.composed) for p in planned] == [("What gets in your way?", False),
                                                       ("What does it cost you?", False)]
    assert sp.plan(ideal(way="t", match="differs", wayq=TAPE_Q, waycq=TAPE_CQ), _board(), None, "s",
                   [{"kind": "limit", "k": None}, {"kind": "cost", "k": None}]) == []


def test_the_guard_the_other_ways_cost_frame_and_the_rest():
    assert sp.refusal(TAPE_CQ, sp.WAY_COST_QUESTION, None, "s") is None
    assert sp.refusal(TAPE_Q, sp.WAY_COST_QUESTION, None, "s") == sp.NOT_WAY_COST_FRAME
    assert sp.refusal(TAPE_Q, sp.WAY_QUESTION, None, "s") is None
    assert sp.refusal("When you tape 2 pallets, what does it cost you?", sp.WAY_COST_QUESTION, None, "s") == \
        sp.A_NUMBER
    assert sp.refusal(None, sp.WAY_COST_QUESTION, None, "s") == sp.NO_QUESTION
    assert sp.refusal("When you, what does it cost you?", sp.WAY_COST_QUESTION, None, "s") == sp.NOT_WAY_COST_FRAME
    long = "When you " + "really " * 16 + "tape, what does it cost you?"
    assert sp.refusal(long, sp.WAY_COST_QUESTION, None, "s") == sp.OVER_WORDS
    story = "every pallet gets taped and weighed right at the door before it goes"
    assert sp.refusal("When you get every pallet taped and weighed right at the door, what does it cost you?",
                      sp.WAY_COST_QUESTION, None, story) == sp.QUOTED
    assert sp.refusal(LQ[0], sp.LIMIT, None, "s") is None and sp.refusal(CQ, sp.COST, None, "s") is None
    assert sp.refusal("How do you handle it when they wait?", sp.LIMIT, None, "s").startswith(sp.GRAMMAR + "Y1")
    assert sp.refusal("When you tape it, what does it cost them and you?", sp.WAY_COST_QUESTION, None, "s") == \
        sp.NOT_WAY_COST_FRAME


def test_the_tokens_and_the_plan_match_with_optional_items():
    assert sp.plan_right(["limit:0", "limit:1"], ["limit:0", "limit:1", "cost?"])
    assert sp.plan_right(["limit:0", "limit:1", "cost"], ["limit:0", "limit:1", "cost?"])
    assert not sp.plan_right(["limit:0", "cost"], ["limit:0", "limit:1", "cost?"])
    assert sp.plan_right([], ["wayq?"]) and sp.plan_right(["wayq"], ["wayq?"]) and not sp.plan_right(["waycostq"],
                                                                                                     ["wayq?"])
    assert sp.plan_right(["cost"], ["limit:0?", "limit:1?", "cost"]) and sp.plan_right(["x"], None)
    assert not sp.plan_right(["limit:0", "limit:1", "cost", "cost"], ["limit:0", "limit:1", "cost"])


def _java(keel_cloud: Path) -> Path:
    return keel_cloud / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"


def _cloud_349() -> Path:
    path = tp.cloud_path(None, os.environ)
    source = _java(path) / "application" / "StoryFollowUps.java"
    if not source.is_file() or "LONGEST" not in source.read_text(encoding="utf-8"):
        pytest.skip(f"no keel-cloud with 349 at {path} (KEEL_CLOUD_DIR names one)")
    return path


def test_the_mirrors_constants_frames_and_reasons_are_the_javas():
    java = _java(_cloud_349())
    plan = (java / "application" / "StoryFollowUps.java").read_text(encoding="utf-8")
    assert f"LONGEST = {sp.LONGEST};" in plan and f"TOP_LIMITS = {sp.TOP_LIMITS};" in plan
    assert f'LIMIT_FRAME = "{sp.LIMIT_FRAME}"' in plan and f'WAY_COST_CLOSES = "{sp.WAY_COST_CLOSES}"' in plan
    assert f'WAY_OPENS = "{sp.WAY_OPENS}"' in plan and f'WAY_CLOSES = "{sp.WAY_CLOSES}"' in plan
    assert f'COST_OPENS = "{sp.COST_OPENS}"' in plan and f'COST_CLOSES = "{sp.COST_CLOSES}"' in plan
    assert f'WAY_COST_QUESTION = "{sp.WAY_COST_QUESTION}"' in plan
    for reason in (sp.NO_QUESTION, sp.NOT_ONE_QUESTION, sp.A_NUMBER, sp.REFUSED_CHARS, sp.FOUNDERS_NAME,
                   sp.NOT_LIMIT_FRAME, sp.NOT_COST_FRAME, sp.NOT_WAY_FRAME, sp.NOT_WAY_COST_FRAME, sp.QUOTED):
        assert f'"{reason}"' in plan, reason
    composer = (java / "application" / "interviewer" / "PassageComposer.java").read_text(encoding="utf-8")
    for line in (sp.STORY_WAY, sp.STORY_LIMIT, sp.STORY_COST):
        assert f'"{line}"' in composer
    cap = (java / "domain" / "vectors" / "SpokenCap.java").read_text(encoding="utf-8")
    assert re.sub(r'"\s*\+\s*"', "", cap).count(sp.STORY_PROMPT) >= 1


def test_the_mirror_is_the_clouds_own_plan_on_every_case():
    """The oracle: every hand-written read (and the refused and other-way edges) planned by the cloud's own
    `StoryFollowUps.plan` through the seam, against the mirror. Needs a JVM and the sibling's compiled classes."""
    keel_cloud = _cloud_349()
    if not shutil.which("javac") or not (keel_cloud / rules.PLAN_CLASS).is_file():
        pytest.skip("no JDK or no compiled keel-cloud classes")
    work = Path(os.environ.get("TMPDIR", "/tmp")) / "story-rules-oracle"
    work.mkdir(parents=True, exist_ok=True)
    try:
        seam = rules.Seam(keel_cloud, work)
    except rules.Refused as exc:
        pytest.skip(str(exc))
    try:
        board = rules.load_board()
        pinned = seam("constants")
        assert pinned["story_prompt"] == sp.STORY_PROMPT and pinned["longest"] == sp.LONGEST
        edges = [ideal(way="t", match="differs", wayq="no", waycq=None)]
        refused = ideal()
        refused["limit_questions"][1]["question"] = "How do you handle the paperwork; really?"
        edges.append(refused)
        reads = [r for results, _ in IDEAL.values() for r in results] + edges
        for asked in ([], [{"kind": "way", "k": None, "question": sp.STORY_WAY, "answer": "a"}],
                      [{"kind": "limit", "k": 0, "question": LQ[0], "answer": "a"}]):
            for read in reads:
                cloud = seam("plan", board=board, result=read, story="the story", asked=asked)
                mirror = [p.as_dict() for p in sp.plan(read, rules.plan_board(board), None, "the story", asked)]
                assert [rules._slim(p) for p in cloud] == [rules._slim(p) for p in mirror], (read, asked)
    finally:
        seam.close()


# --------------------------------------------------------------------------------- FR-3 / FR-5 the runner, the checks

@pytest.mark.parametrize("cid", list(IDEAL))
def test_each_cases_right_read_makes_its_expected_plan_and_passes(cid):
    case = _cases()[cid]
    calls = []
    row = rules.run_case(case, rules.load_board(), 1, fake_seam(), recorded(IDEAL, calls))
    assert row["pass"], (row["diffs"], row["broken"])
    assert [c["model"] for c in calls] == [rules.READ_MODEL] * len(case["rounds"]) + [rules.INTERPRET_MODEL]
    if case.get("way_answer"):
        second = row["rounds"][1]
        assert second["text"] == case["story"] + "\n" + case["way_answer"]
        assert second["asked"] == [{"kind": "way", "k": None, "question": "How do you do it today?",
                                    "answer": case["way_answer"]}]
        assert calls[-1]["prompt"] == "interpret_request:" + second["text"]
    assert row["guess"] == case["guess"]


def test_a_wrong_read_names_the_fields_that_differed():
    case = _cases()["T4"]
    wrong = {"T4": ([ideal(hit=(0, 1), pain=None)], "GUESSED")}
    row = rules.run_case(case, rules.load_board(), 2, fake_seam(), recorded(wrong))
    fields = {d["field"]: d for d in row["diffs"]}
    assert not row["pass"] and set(fields) == {"limits_hit", "pain", "pain_match", "plan", "INTERPRET", "guess"}
    assert fields["plan"]["want"] == ["limit:1"] and fields["plan"]["got"] == ["cost"]
    assert fields["limits_hit"]["got"] == [0, 1] and fields["guess"]["got"] == "GUESSED"


def test_the_rules_another_way_a_refusal_the_guess_and_the_oracle():
    board = rules.load_board()
    # another way read with a board limitation question would be a rule break -- the mirror never plans one, so the
    # rule is held on a forged plan
    case = _cases()["T8"]
    row = rules.run_case(case, board, 1, fake_seam(), recorded(IDEAL))
    forged = dict(row)
    forged["rounds"] = [dict(row["rounds"][0], planned=[{"kind": "limit", "limitK": 0, "costK": None, "text": LQ[0],
                                                         "composed": True}], tokens=["limit:0"])]
    assert any(b["rule"] == rules.R_NO_BOARD_ON_OTHER_WAY for b in rules.check(case, board, forged)["broken"])
    forged["rounds"] = [dict(row["rounds"][0], planned=[{"kind": "limit", "limitK": 2, "costK": None,
                                                         "text": LQ[2], "composed": True}], tokens=["limit:2"])]
    assert any(b["rule"] == rules.R_TOP_TWO for b in rules.check(case, board, forged)["broken"])
    # a question the guard refuses breaks the guard rule and plans the fixed line
    read = ideal(way="tape", match="differs", wayq="When you tape (by hand), what gets in your way?", waycq=TAPE_CQ)
    row = rules.run_case(case, board, 1, fake_seam(), recorded({"T8": ([read], "ANCHORED")}))
    assert [b["rule"] for b in row["broken"]] == [rules.R_GUARD] and row["rounds"][0]["tokens"] == ["limit!",
                                                                                                    "waycostq"]
    # the guess: INTERPRET ANCHORED but no way read -> GUESSED; INTERPRET GUESSED with a way -> GUESSED
    t13 = _cases()["T13"]
    row = rules.run_case(t13, board, 1, fake_seam(), recorded({"T13": ([ideal()], "GUESSED")}))
    assert row["guess"] == "GUESSED" and not row["pass"]
    t12 = _cases()["T12"]
    row = rules.run_case(t12, board, 1, fake_seam(), recorded({"T12": ([ideal(way=None), ideal(way=None)],
                                                                       "ANCHORED")}))
    assert row["guess"] == "GUESSED" and [d["field"] for d in row["diffs"]] == ["INTERPRET"]
    # round two planning something after a still-unknown way cannot happen in the mirror; the round-one way alone is
    # held: a read whose way is null on round one plans the way alone
    assert row["rounds"][0]["tokens"] == ["way"] and row["rounds"][1]["tokens"] == []
    # the oracle disagreeing is a rule break, named
    row = rules.run_case(_cases()["T3"], board, 1, fake_seam(plan_oracle=lambda **kw: []), recorded(IDEAL))
    assert [b["rule"] for b in row["broken"]] == [rules.R_ORACLE]


def test_a_round_two_owed_but_not_reached_is_a_difference():
    # T15's story read as a way told: round one plans the limitations, never the way, and the second round is skipped
    row = rules.run_case(_cases()["T15"], rules.load_board(), 1, fake_seam(),
                         recorded({"T15": ([ideal(), ideal()], "ANCHORED")}))
    assert not row["pass"] and row["rounds"][1]["skipped"]
    assert {d["field"] for d in row["diffs"]} >= {"way_match", "plan", "round"}


# ------------------------------------------------------------------------------------------------ FR-6 the report

def test_the_run_end_to_end_on_a_recorded_reader_and_the_sheet(tmp_path, monkeypatch):
    calls = []
    reads = dict(IDEAL)
    reads["T4"] = ([ideal(hit=(0, 1), pain=None)], "ANCHORED")         # one case read wrong on every run
    monkeypatch.setattr(rules, "Caller", lambda key, post=None, folder=None: _Caller(reads, calls))
    code = rules.main(["--n", "2", "--out", str(tmp_path / "b"), "--cloud", str(tmp_path)],
                      env={"KEEL_ANTHROPIC_API_KEY": "sk-test"}, seam_factory=fake_seam)
    assert code == 1
    sheet = (tmp_path / "b" / rules.SHEET_NAME).read_text(encoding="utf-8")
    assert "**FAIL**: 15 of 16 cases passed every run" in sheet
    assert "| T4 | 0/2 |" in sheet and "| T1 | 2/2 |" in sheet and "| T15 | 2/2 |" in sheet
    assert "### T4 run 1" in sheet and "### T4 run 2" in sheet and "`plan`: want `['limit:1']`, got `['cost']`" in sheet
    assert f"planned `cost`: {CQ}" in sheet and "INTERPRET: ANCHORED; the guess: ANCHORED" in sheet
    verdict = json.loads((tmp_path / "b" / "verdict.json").read_text(encoding="utf-8"))
    assert verdict["meta"]["calls"] == len(calls) == 2 * (16 + 3 + 16)
    assert {s["case"]: s["passed"] for s in verdict["summary"]}["T4"] == 0
    assert "sk-test" not in sheet and "sk-test" not in json.dumps(verdict)


class _Caller:
    def __init__(self, reads, calls):
        self.call, self.calls = recorded(reads), calls

    def __call__(self, request, model, tag):
        self.calls.append({"tag": tag, "model": model, "input_tokens": 100, "output_tokens": 50, "usd": 0.001,
                           "prose": False, "error": None})
        return self.call(request, model, tag)

    def usd(self):
        return round(sum(c["usd"] for c in self.calls), 4)


def test_the_run_refuses_without_a_key_on_an_old_cloud_and_on_drifted_constants(tmp_path, capsys):
    assert rules.main(["--cloud", str(tmp_path)], env={}, seam_factory=fake_seam) == 2
    assert "KEEL_ANTHROPIC_API_KEY" in capsys.readouterr().err
    (tmp_path / "canon").mkdir()
    (tmp_path / "canon" / "openapi-v2.yaml").write_text("info:\n  x-keel-contract: 130\n", encoding="utf-8")
    assert rules.main(["--cloud", str(tmp_path), "--dry-run", "--out", str(tmp_path / "o")], env={}) == 2
    assert "contract 130" in capsys.readouterr().err

    def drifted(**_):
        seam = fake_seam()
        return lambda op, **kw: dict(seam(op, **kw), story_way="How did you do it that time?") \
            if op == "constants" else seam(op, **kw)
    assert rules.main(["--cloud", str(tmp_path), "--dry-run", "--out", str(tmp_path / "d")], env={},
                      seam_factory=drifted) == 2
    assert "constants are not the cloud's" in capsys.readouterr().err
    assert rules.main(["--k", "nope", "--cloud", str(tmp_path)], env={}, seam_factory=fake_seam) == 2


def test_the_dry_run_builds_every_request_and_calls_nothing(tmp_path, capsys):
    code = rules.main(["--dry-run", "--out", str(tmp_path / "d"), "--cloud", str(tmp_path)], env={},
                      seam_factory=fake_seam)
    assert code == 0
    built = sorted(p.name for p in (tmp_path / "d" / "requests").iterdir())
    assert len(built) == 16 + 3 + 16 and "T15-read2.json" in built and "T12-interpret.json" in built
    body = json.loads((tmp_path / "d" / "requests" / "T12-interpret.json").read_text(encoding="utf-8"))
    assert body["model"] == "claude-haiku-5-5" and body["output_config"] == {"effort": "medium"}
    assert body["thinking"] == {"type": "adaptive"} and "tool_choice" not in body
    read = json.loads((tmp_path / "d" / "requests" / "T3-read1.json").read_text(encoding="utf-8"))
    assert read["model"] == "claude-sonnet-5-5"
    assert "DRY" in (tmp_path / "d" / rules.SHEET_NAME).read_text(encoding="utf-8")


def test_the_make_target_names_the_key_and_the_spec():
    from stack.config import REPO_ROOT
    make = (REPO_ROOT / "Makefile").read_text(encoding="utf-8")
    block = make[make.index("# make story-rules"):make.index("story-rules: venv")]
    assert "KEEL_ANTHROPIC_API_KEY=$$(security find-generic-password -s keel-anthropic-api-key -w) make story-rules" \
        in block and "spec 183" in block
    assert "-m evals.story_rules" in make[make.index("story-rules: venv"):]
