"""Spec 181 -- the topics back-test and the mirror of keel-cloud 307 and 308 (contracts 113, 114). FR-1 the ten
fixtures (the nine holdout entries and payroll's 29 Nov words); FR-2 / FR-3 `evals/topics.py` -- the scoring of each leg
in Python, and, against keel-cloud's own classes (`TopicsSeam.java` on the sibling that carries 307 and 308; skipped
where the sibling has neither), every leg run end to end on stubbed calls: the beat's repair turn, the topics' check and
fallback, the read's coding twice and a third on a difference, the verdict by leg and rule, the sheet. Nothing paid, no
stack, no model: every call here is a stub."""

from __future__ import annotations

import json
import os
import re
import tomllib
from pathlib import Path

import pytest

from evals import topics as tp
from stack.config import REPO_ROOT, load_config

CONFIG = load_config(validate=False)
#: The keel-cloud the seam tests run on: `KEEL_CLOUD_DIR` (the 308 worktree before 308 is merged), else stack.toml's.
CLOUD = Path(os.environ.get(tp.CLOUD_ENV) or CONFIG.keel_cloud)
HOLDOUT = tomllib.loads((REPO_ROOT / "quality" / "cycle.toml").read_text(encoding="utf-8"))["film"]["holdout"]


def _cloud_or_skip() -> Path:
    contract, _ = tp.contract_of(CLOUD)
    if contract is None or contract < tp.CONTRACT_MIN:
        pytest.skip(f"no keel-cloud with 308 at {CLOUD} (contract {contract}); set {tp.CLOUD_ENV}")
    try:
        tp.classes_current(CLOUD)
    except tp.Refused as exc:
        pytest.skip(str(exc))
    return CLOUD


@pytest.fixture(scope="module")
def seam(tmp_path_factory):
    cloud = _cloud_or_skip()
    s = tp.Seam(cloud, tmp_path_factory.mktemp("seam"))
    yield s
    s.close()


# ------------------------------------------------------------------------------------------------ FR-1 the fixtures

def test_the_ten_fixtures_are_the_nine_holdout_entries_and_payroll():
    cases = tp.load_cases()
    assert sorted(cases) == sorted(HOLDOUT + ["payroll"]) and len(HOLDOUT) == 9
    for name, case in cases.items():
        assert case["entry"] == (None if name == "payroll" else name), name
        assert set(case["person"]) == {"actor", "actor_plural", "job", "occasion", "circumstance", "domain", "titles"}
        f = case["founder"]
        assert f["short_answer"] and set(f) == {"short_answer", "rows_expected", "topics_expected"}, name
        assert all(r["tag"] in ("limit", "cost") and r["text"] and r["match"] for r in f["rows_expected"]), name
        limits = tp.limit_rows(case)
        assert sorted(k for t in f["topics_expected"] for k in t["rows"]) == list(range(len(limits))), name
        assert any(len(t["rows"]) > 1 for t in f["topics_expected"]) or name == "payroll", name
        for t in f["topics_expected"]:
            assert 2 <= len(t["words"]) <= 3 and not re.search(r"\d", t["heading"]), (name, t)
            assert len(t["definition"].split()) <= 20 and tp.spoken_faults(t["excerpt"], tp.founder_said(case)) == []
        kinds = [s["kind"] for s in case["strangers"]]
        assert 4 <= len(kinds) <= 5 and {"other-words", "other-mechanism", "cost"} <= set(kinds), name
        for s in case["strangers"]:
            assert s["expect"] in ("none", "cost") or 0 <= s["expect"] < len(f["topics_expected"]), (name, s)
            assert (s["expect"] == "none") == (s["kind"] == "other-mechanism") or s["kind"] == "own", (name, s)
            assert (s["expect"] == "cost") == (s["kind"] == "cost"), (name, s)
    assert 40 <= sum(len(c["strangers"]) for c in cases.values()) <= 45


def test_payroll_carries_the_29_nov_words_verbatim():
    """The atoms leg must show whether the instruction alone holds a bare *and* the code passes (cloud 307's judgement
    call 1): the 29 Nov words, never softened."""
    said = tp.load_cases("payroll")["payroll"]["founder"]["short_answer"]
    assert "So they work out each big difference by hand and the payroll run waits." in said
    assert "Payroll processing takes a long time and it is prone to errors." in said
    assert "Errors are very hard to find, each difference could be seasonality or an error." in said


def test_the_trade_words_of_no_two_cases_meet_and_nothing_names_a_trade_rule():
    cases = tp.load_cases()
    words = {name: tp.trade_words(c) for name, c in cases.items()}
    names = sorted(words)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            assert not words[a] & words[b], (a, b, words[a] & words[b])
    # the runner holds one rule for every case: no case's name in the scoring code
    source = (REPO_ROOT / "evals" / "topics.py").read_text(encoding="utf-8")
    assert not any(re.search(rf"\b{re.escape(n)}\b", source) for n in names if n != "payroll")


# ------------------------------------------------------------------------------------------------ FR-3 the scoring

PAYROLL = tp.load_cases("payroll")["payroll"]


def test_a_row_is_known_by_its_atoms_and_a_cost_inside_it_is_named():
    assert tp.atoms_in("Errors are very hard to find", PAYROLL) == [0]
    assert tp.atoms_in("Each big difference is worked out by hand", PAYROLL) == [1]
    fused = "They work out each big difference by hand and the payroll run waits"
    assert tp.atoms_in(fused, PAYROLL) == [1, 2]
    assert tp.holds_cost(fused, PAYROLL) == "the cost atom 'The payroll run waits'"
    assert tp.holds_cost("Payroll processing is prone to errors", PAYROLL) is not None
    assert tp.holds_cost("The approval sits in a queue waiting", PAYROLL) == "'waiting'"
    assert tp.holds_cost("Errors are very hard to find", PAYROLL) is None


def test_the_spoken_form_guard_on_an_excerpt():
    said = "only fifty poles a day, 10% of shipments"
    assert tp.spoken_faults("You can only get through fifty poles a day.", said) == []
    assert "not one sentence" in tp.spoken_faults("You check it. Then again.", said)
    assert any("over 20" in f for f in tp.spoken_faults(" ".join(["word"] * 21) + ".", said))
    assert any("'seven'" in f for f in tp.spoken_faults("Seven poles fail.", said))
    assert any("12" in f for f in tp.spoken_faults("You lose 12 shipments.", said))
    assert tp.spoken_faults("About 10% of shipments.", said) == []
    assert "a refused character" in tp.spoken_faults("You check it; then again.", said)
    assert "a refused character" in tp.spoken_faults('You say "late".', said)


def test_stems_meet_across_forms():
    assert tp._stem("measured") == tp._stem("measure") == tp._stem("measuring")
    assert tp._stem("poles") == tp._stem("pole") and tp._stem("booked") == tp._stem("booking")
    assert "body-cam" in tp.stems("Watching body-cam footage") or "body-cam" in {tp._stem("body-cam")}


def _atoms_row(case="c", run=1, **over):
    row = {"leg": "atoms", "case": case, "run": run, "error": None, "secs": [1.0], "limits": ["a", "b"], "costs": [],
           "rows": [], "clause_faults": [], "count": 2, "count_want": 2, "count_ok": True, "cost_rows": [],
           "split": [[0], [1]], "fused": [], "unmatched": [], "repaired": False, "first_faults": []}
    row.update(over)
    return row


def _call(leg, secs=1.0, prose=False):
    return {"leg": leg, "kind": "X", "tag": "", "secs": secs, "input_tokens": 1, "output_tokens": 1, "usd": 0.0,
            "prose": prose, "error": None, "stop": None, "repair": False}


def test_the_atoms_verdict_names_the_case_the_run_and_the_rule():
    rows = [_atoms_row(f"c{i}", run) for i in range(10) for run in (1, 2, 3)]
    calls = [_call("atoms") for _ in rows]
    v = tp.verdict(rows, calls, ("atoms",), 3)
    assert v["pass"], v["reasons"]
    # one fused cost anywhere fails the leg, by name
    rows[4] = _atoms_row("c1", 2, cost_rows=[{"row": "x and the run waits", "atoms": [0], "cost": "'waits'"}])
    v = tp.verdict(rows, calls, ("atoms",), 3)
    assert not v["pass"] and any(r.startswith("atoms: no row holds a cost -- c1 r2: row 'x and the run waits'")
                                 for r in v["reasons"])
    # two count misses in one run fail it (9 of 10 a run); the split differs in that case too
    rows = [_atoms_row(f"c{i}", run) for i in range(10) for run in (1, 2, 3)]
    for i in (0, 1):
        rows[i * 3] = _atoms_row(f"c{i}", 1, count=3, count_ok=False, split=[[0], [1], ["?"]])
    v = tp.verdict(rows, calls, ("atoms",), 3)
    assert any(tp.A_COUNT in r and "c0 r1: 3 rows, 2 expected" in r for r in v["reasons"])
    assert any(tp.A_STABLE in r for r in v["reasons"])
    # a slow p90 or a prose answer breaks the rung on the confirm-time legs
    v = tp.verdict([_atoms_row()], [_call("atoms", 7.0)], ("atoms",), 1)
    assert any(tp.A_RUNG in r and "p90 7.0" in r for r in v["reasons"])


def test_the_match_verdict_holds_each_share_on_every_run():
    def m(case, i, run, right=True, kind="other-words", expect=0, cost=False, unsure=False):
        return {"leg": "match", "case": case, "index": i, "run": run, "says": "s", "expect": expect, "kind": kind,
                "error": None, "right": right, "cost_on_topic": cost, "unsure": unsure, "coded_set": [0],
                "coded": {}, "key": "[0]", "atoms_n": 1, "agreed": 1, "second_had": True, "third_had": False}
    rows = [m(f"c{i}", 0, run) for i in range(10) for run in (1, 2, 3)]
    calls = [_call("match", 9.0)]
    v = tp.verdict(rows, calls, ("match",), 3)
    assert v["pass"], v["reasons"]      # the match leg's timings are reported, never a gate
    rows.append(m("c0", 1, 1, right=False, kind="cost", expect="cost", cost=True))
    v = tp.verdict(rows, calls, ("match",), 3)
    assert any(r.startswith("match: never a cost phrasing counted on a topic -- c0 s1 r1 (cost)") for r in v["reasons"])
    assert v["legs"]["match"]["rung"]["agreement"] == "31/31"


# ------------------------------------------------------------------------------- FR-2 the legs on keel-cloud's code

class _Response:
    def __init__(self, envelope):
        self.status_code = 200
        self._data = {"content": [{"type": "tool_use", "name": "StructuredOutput", "input": envelope}],
                      "usage": {"input_tokens": 1000, "output_tokens": 100}, "stop_reason": "tool_use",
                      "model": "claude-sonnet-5-5"}

    def json(self):
        return self._data


def _context(body) -> dict:
    prompt = body["messages"][0]["content"]
    raw = prompt.split("project_context:\n", 1)[1].split("\n<<<END KEEL-DATA", 1)[0]
    return json.loads(raw)


def _stub(answers):
    """A stub Messages API: the instruction's first words say the kind; `answers(kind, context, body)` -> the result."""
    seen = []

    def post(url, json=None, timeout=None, headers=None):   # noqa: A002 - requests' own name
        prompt = json["messages"][0]["content"]
        kind = ("TURN" if "You turn what a founder just said" in prompt else
                "STORY_TOPICS" if "group them into topics" in prompt else
                "EXPERIENCE_CODE" if "The atoms are source material" in prompt else "EXPERIENCE_READ")
        context = _context(json)
        seen.append((kind, context))
        return _Response({"outcome": "COMPLETED", "result": answers(kind, context, json)})
    post.seen = seen
    return post


def test_the_atoms_leg_runs_the_beat_its_repair_and_scores_the_rows(seam, tmp_path):
    """The 29 Nov fault: a fused row (`, and the payroll run waits`) is refused by code once and repaired; a bare *and*
    the code passes (cloud 307's judgement call 1) stands -- and the harness names its cost all the same."""
    replies = iter([
        {"limits": ["Errors are very hard to find", "Each big difference is worked out by hand, and the payroll run waits"],
         "steps": ["Compare the registers"], "act": "comparing registers", "statement": "s", "offer_name": "a check"},
        {"limits": ["Errors are very hard to find", "They work out each big difference by hand and the payroll run waits"],
         "steps": ["Compare the registers"], "act": "comparing registers", "statement": "s", "offer_name": "a check",
         "heard": {"costs": ["Payroll processing takes a long time"]}},
    ])
    post = _stub(lambda kind, context, body: next(replies))
    caller = tp.Caller(seam, "k", post=post, folder=tmp_path)
    row = tp.atoms_once("payroll", PAYROLL, 1, seam, caller)
    assert row["repaired"] and row["first_faults"] and "joins two clauses" in row["first_faults"][0]
    second_context = post.seen[1][1]
    assert second_context["repair"].startswith("REFUSED: limits row 2 (")
    assert row["clause_faults"] == []                  # code passes the bare "and" before a determiner
    assert row["count_ok"] and row["count"] == 2
    assert [c["row"] for c in row["cost_rows"]] == ["They work out each big difference by hand and the payroll run waits"]
    assert row["costs"] == ["Payroll processing takes a long time"]
    assert row["split"] == [[0], [1]]


def test_the_topics_leg_checks_repairs_and_falls_back(seam, tmp_path):
    case = tp.load_cases("12-transload")["12-transload"]
    good = {"topics": [{"heading": "Only a sample measured", "definition": "d.", "excerpt": "Only a sample of your freight gets measured.", "rows": [0]},
                       {"heading": "Billing off the paperwork", "definition": "d.", "excerpt": "Your billing goes off the paperwork.", "rows": [1]},
                       {"heading": "Forklift hauls to the station", "definition": "d.", "excerpt": "A forklift hauls each pallet to the station.", "rows": [2, 3]}],
            "moved_to_costs": []}
    bad = {"topics": good["topics"][:2], "moved_to_costs": []}
    replies = iter([bad, good])
    caller = tp.Caller(seam, "k", post=_stub(lambda *a: next(replies)), folder=tmp_path)
    others = {n: tp.trade_words(c) for n, c in tp.load_cases().items()}
    row = tp.topics_once("12-transload", case, 1, seam, caller, others)
    assert row["repaired"] == 1 and not row["fallback"] and row["grouping_ok"]
    assert all(h["ok"] for h in row["headings"]) and all(not e["faults"] for e in row["excerpts"])
    # two bad answers: the fallback, one topic a row -- a FAIL of that run
    replies2 = iter([bad, bad])
    caller = tp.Caller(seam, "k", post=_stub(lambda *a: next(replies2)), folder=tmp_path)
    row = tp.topics_once("12-transload", case, 2, seam, caller, others)
    assert row["fallback"] and row["grouping"] == [[0], [1], [2], [3]] and not row["grouping_ok"]
    assert any(f.startswith("TP3") for f in row["faults"])


def test_the_match_leg_reads_codes_twice_and_settles_a_difference(seam, tmp_path):
    case = tp.load_cases("12-transload")["12-transload"]

    def answers(kind, context, body):
        if kind == "EXPERIENCE_READ":
            assert [l["heading"] for l in context["board"]["limits"]][0] == "Only a sample measured"
            assert context["person"]["actor"] == "dock supervisor" and context["answers"][0]["answer"] == "Yes"
            return {"way": "dimensioner at door one", "way_match": "same", "limits_hit": [2],
                    "hits": [{"k": 2, "words": "drive it clear across the floor"}], "own_limits": ["frame misreads crates"],
                    "pain": None, "pain_match": None, "pain_count": None, "limit_questions": [], "cost_questions": [],
                    "way_question": None, "limits_followed": [], "costs_followed": []}
        atoms = [a["n"] for a in context["atoms"]]
        if len(atoms) == 2:              # the second coding: atom 0 agrees, atom 1 differs (topic 1, not none)
            return {"codes": [{"n": 0, "topic": 2}, {"n": 1, "topic": 1}]}
        return {"codes": [{"n": 1, "topic": "none"}]}     # the third, on atom 1 alone: none -> majority none
    post = _stub(answers)
    caller = tp.Caller(seam, "k", post=post, folder=tmp_path)
    row = tp.match_once("12-transload", case, 2, 1, seam, caller)
    kinds = [k for k, _ in post.seen]
    assert kinds == ["EXPERIENCE_READ", "EXPERIENCE_CODE", "EXPERIENCE_CODE"]
    assert post.seen[2][1]["atoms"] == [{"n": 1, "words": "frame misreads crates"}]
    assert row["coded_set"] == [2] and row["right"] and row["agreed"] == 1 and row["atoms_n"] == 2
    assert row["coded"]["own_limits"] == ["frame misreads crates"] and not row["unsure"]


def test_the_run_dry_builds_every_request_and_calls_nothing(seam, tmp_path, capsys):
    called = []
    code = tp.main(["--dry-run", "--k", "payroll", "--out", str(tmp_path / "b")], env={},
                   post=lambda *a, **k: called.append(1), seam_factory=lambda: seam)
    assert code == 0 and called == []
    names = sorted(p.name for p in (tmp_path / "b" / "requests").iterdir())
    assert names[:2] == ["atoms-payroll-turn.json", "match-payroll-s0-code-shape-experience_code.json"]
    assert len(names) == 1 + 1 + 2 * len(PAYROLL["strangers"])
    assert "DRY" in (tmp_path / "b" / "topics.md").read_text(encoding="utf-8")


def test_the_run_refuses_without_a_key_or_on_a_cloud_before_308(tmp_path):
    assert tp.main(["--k", "payroll", "--out", str(tmp_path / "x")], env={}) == 2
    old = tmp_path / "old"
    (old / "canon").mkdir(parents=True)
    (old / "canon" / "openapi-v2.yaml").write_text("info:\n  x-keel-contract: 113\n", encoding="utf-8")
    assert tp.main(["--k", "payroll", "--cloud", str(old), "--out", str(tmp_path / "y")],
                   env={"ANTHROPIC_API_KEY": "k"}) == 2


def test_a_whole_run_on_stubs_writes_the_sheet_by_leg_and_rule(seam, tmp_path):
    """Every leg on one case, N=2, on stubs that read every atom right and code every phrasing right -- PASS; the sheet
    carries the head, the rules held and every row."""
    case = PAYROLL

    def answers(kind, context, body):
        if kind == "TURN":
            return {"limits": ["Errors are very hard to find", "Each big difference is worked out by hand"],
                    "steps": ["Compare the registers"], "act": "comparing", "statement": "s", "offer_name": "a check",
                    "heard": {"costs": ["The payroll run waits"]}}
        if kind == "STORY_TOPICS":
            return {"topics": [dict(t, rows=t["rows"]) for t in
                               [{k: x[k] for k in ("heading", "definition", "excerpt", "rows")}
                                for x in case["founder"]["topics_expected"]]], "moved_to_costs": []}
        if kind == "EXPERIENCE_READ":
            text = context["story"]["text"]
            s = next(s for s in case["strangers"] if s["says"] in text)
            hit = [s["expect"]] if isinstance(s["expect"], int) else []
            own = ["bank details never sent over"] if s["expect"] == "none" else []
            return {"way": "pulled the register", "way_match": "same", "limits_hit": hit,
                    "hits": [{"k": k, "words": "couldn't tell" if k == 0 else "highlighter and calculator"}
                             for k in hit], "own_limits": own,
                    "pain": "next morning" if s["expect"] == "cost" else None,
                    "pain_match": "differs" if s["expect"] == "cost" else None, "pain_count": None,
                    "limit_questions": [], "cost_questions": [], "way_question": None, "limits_followed": [],
                    "costs_followed": []}
        return {"codes": [{"n": a["n"], "topic": ("none" if "bank" in a["words"] else 0 if "tell" in a["words"] else 1)}
                          for a in context["atoms"]]}

    code = tp.main(["--k", "payroll", "--n", "2", "--out", str(tmp_path / "run")], env={"ANTHROPIC_API_KEY": "k"},
                   post=_stub(answers), seam_factory=lambda: seam)
    sheet = (tmp_path / "run" / "topics.md").read_text(encoding="utf-8")
    assert "### atoms -- PASS" in sheet and "### topics -- PASS" in sheet, sheet[:3000]
    assert "held -- the same split across the runs" in sheet and "## match -- every phrasing, every run" in sheet
    verdict = json.loads((tmp_path / "run" / "verdict.json").read_text(encoding="utf-8"))
    match = verdict["verdict"]["legs"]["match"]
    assert match["checks"][tp.M_COST]["ok"] and match["checks"][tp.M_NONE]["ok"], match
    assert code == (0 if verdict["verdict"]["pass"] else 1)
