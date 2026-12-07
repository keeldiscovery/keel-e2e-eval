"""keel-cloud 339 / keel-web 337 / keel-cloud 338: `evals/price_wizard.py` -- the eval's mirror of the price wizard's
test ids (read off the keel-web checkout), the walk's answers by served step, the one-amount checks, and the sign-off as
code composes it (the cloud's own examples, `ItemFrames.buyerPayerAtPrice`). No stack, no model."""

from __future__ import annotations

from pathlib import Path

import pytest

from evals import price_wizard as pw
from stack.config import load_config

KEEL_WEB = Path(load_config(validate=False).keel_web)


def _web(rel: str) -> str:
    path = KEEL_WEB / rel
    if not path.is_file():
        pytest.skip(f"no {rel} at {KEEL_WEB} (before keel-web 337)")
    return path.read_text(encoding="utf-8")


# ------------------------------------------------------------------------------------------------ the mirror

@pytest.mark.parametrize("rel", sorted(pw.WEB_IDS))
def test_every_mirrored_id_is_drawn_by_keel_web(rel):
    source = _web(rel)
    for test_id in pw.WEB_IDS[rel]:
        assert f'"{test_id}"' in source, (rel, test_id)


def test_the_choice_id_is_keel_webs_rule():
    source = _web(pw.CHOICE_ID_SOURCE)
    assert "price-choice-${value.trim().toLowerCase().replace(/\\s+/g, \"-\")}" in source
    assert pw.choice_test_id("FEE") == "price-choice-fee"
    assert pw.choice_test_id("dock supervisor") == "price-choice-dock-supervisor"
    assert pw.choice_test_id(" yes ") == "price-choice-yes"


def test_spec_332s_price_told_ids_are_gone_from_keel_web():
    _web("src/components/calibration/PriceWizard.tsx")
    src = KEEL_WEB / "src"
    drawn = [p for p in src.rglob("*.tsx") if ".test." not in p.name
             and any(f'"{gone}' in p.read_text(encoding="utf-8") for gone in pw.GONE_IDS)]
    assert not drawn, drawn
    assert not (src / "lib" / "priceTold.ts").exists()


def test_the_overview_line_is_your_price_and_the_served_sentence():
    translate = _web("src/lib/translate.ts")
    assert "PRICE_WORDS_LINE = (words: string): string => `Your price: ${words}`" in translate
    assert pw.OVERVIEW_PREFIX == "Your price: "


# ------------------------------------------------------------------------------------------------ the walk

def _steps(*parts):
    return [{"part": p} for p in parts]


def test_the_answers_held_follow_the_served_steps():
    fee = pw.STUDIES[0]
    assert pw.held_after(fee, _steps("WAY")) == {"way": "FEE"}
    assert pw.held_after(fee, _steps("WAY", "AMOUNT", "PERIOD", "UNIT")) == {
        "way": "FEE", "amount": 1000, "period": "month", "unit": "terminal"}
    assert pw.unanswered(_steps("WAY", "AMOUNT"), {"way": "FEE"}) == ["AMOUNT"]
    camera = pw.STUDIES[1]
    assert pw.held_after(camera, _steps("WAY", "AMOUNT", "PERIOD", "UNIT", "UPFRONT", "TYPICAL"))["typical"] == 800
    # a comparing number served where it must not be: answered honestly, so the walk reaches the finish
    assert pw.held_after(fee, _steps("WAY", "TYPICAL"))["typical"] == pytest.approx(1000 + 10000 / 12)
    assert pw.fallback_typical(pw.STUDIES[2]) == 12000


def test_the_three_studies_are_the_coordinators():
    keys = [s.key for s in pw.STUDIES]
    assert keys == ["fee-upfront", "fee-camera", "one-price"]
    assert [s.typical_owed for s in pw.STUDIES] == [False, True, False]
    assert "TYPICAL" not in pw.STUDIES[0].parts and "TYPICAL" in pw.STUDIES[1].parts


def test_one_amount_never_a_range():
    steps = [{"part": "AMOUNT", "control": "MONEY", "question": "About how much is the regular fee?"},
             {"part": "PERIOD", "control": "CHOICE", "question": "They pay about $1,000 every how often?"}]
    assert pw.range_faults(steps, {"sentence": "They pay about $1,000 every month, per terminal."}) == []
    bad = [{"part": "AMOUNT", "control": "MONEY_RANGE", "question": "Between what amounts is the fee?"}]
    assert {f["what"] for f in pw.range_faults(bad, {"sentence": "They pay about $600 to $1,000 every month."})} == {
        "a control that is not one tap or one number", "the question asks for or says a range",
        "the finish's sentence says a range"}
    assert pw.stored_low_equals_high({"price": {"low": 1000, "high": 1000, "upfrontLow": 1, "upfrontHigh": 1}}) == []
    assert pw.stored_low_equals_high({"price": {"low": 600, "high": 1000}})[0]["what"] == "low != high"


# ------------------------------------------------------------------------------------------------ the sign-off

def test_the_composed_sign_off_is_the_clouds():
    # keel-cloud 339 FR-8's two forms, on these studies' prices
    assert pw.composed_sign_off(pw.STUDIES[0].told, "the terminal manager", name="Transload") == (
        "Transload would be about $1,000 per terminal a month, plus about $10,000 up front. Could you sign off on "
        "that yourself, or would the terminal manager have to agree?")
    assert pw.composed_sign_off(pw.STUDIES[1].told, "the terminal manager", name="Transload") == (
        "Could you sign off on about $40 per camera a month yourself, or would the terminal manager have to agree?")
    assert pw.composed_sign_off(pw.STUDIES[2].told, "Terminal manager", name="Transload") == (
        "Could you sign off on about $12,000 per terminal yourself, or would the terminal manager have to agree?")
    # past the cap the fee gives way to the name (spec 128's ladder)
    assert pw.composed_sign_off(pw.STUDIES[1].told, "the regional vice president of operations",
                                 name="Transload") == (
        "Could you sign off on Transload yourself, or would the regional vice president of operations have to agree?")
    assert pw.composed_sign_off({"way": "FEE", "amount": 1000, "period": "day", "unit": "terminal", "upfront": True,
                                 "upfrontAmount": 1000}, "the terminal manager", name="Transload") == (
        "Transload would be about $1,000 per terminal a day, plus about $1,000 up front. Could you sign off on that "
        "yourself, or would the terminal manager have to agree?")   # keel-cloud 339 FR-8's own example


def test_the_verdict_and_the_spoken_rules():
    told = pw.STUDIES[0].told
    composed = pw.composed_sign_off(told, "the terminal manager", name="Transload")
    assert pw.sign_off_verdict(composed, composed) == "composed"
    assert pw.sign_off_verdict(composed.replace("Transload would be", "Transload costs"), composed) == "corrected"
    assert pw.sign_off_verdict(None, composed) == "missing"
    assert pw.sign_off_faults(composed, told, "the terminal manager") == []
    dropped = "Transload would be about $1,000 per terminal a month, plus about $10,000. Could you sign off on that " \
              "yourself, or would someone else have to agree?"
    assert {f["what"] for f in pw.sign_off_faults(dropped, told, "the terminal manager")} == {
        "the upfront cost said without 'up front'"}
    twice = "Could you sign off on about about $40 per camera a month yourself, or would the terminal manager have to agree?"
    whats = {f["what"] for f in pw.sign_off_faults(twice, pw.STUDIES[1].told, "the terminal manager")}
    assert "'about about'" in whats and "a sentence past 20 words" in whats


# ------------------------------------------------------------------------------------------------ the chain (340)

REPO = Path(__file__).resolve().parents[1]


def test_the_money_study_is_made_on_a_solution_never_by_name():
    # spec 182 FR-9 (keel-cloud 340 FR-1, FR-2): the solution names the problem, the money study names the solution
    assert pw.solution_create("bakery solution", "p-1") == {
        "name": "bakery solution", "scope": "SOLUTION", "parentProjectId": "p-1", "market": {"country": "US"}}
    assert pw.money_create("bakery money", "s-1") == {
        "name": "bakery money", "scope": "COMMERCIAL", "parentProjectId": "s-1", "market": {"country": "US"}}
    for body in (pw.solution_create("a", "p"), pw.money_create("b", "s")):
        assert "offerName" not in body
    assert not hasattr(pw, "OFFER")


def test_the_walk_sends_no_name_only_start():
    # one path: the walk builds both creates from the chain's bodies and never names an offer
    walk = (REPO / "evals" / "e2e_339_price_wizard.py").read_text(encoding="utf-8")
    pure = (REPO / "evals" / "price_wizard.py").read_text(encoding="utf-8")
    assert '"offerName"' not in walk and '"offerName"' not in pure
    assert "pw.solution_create(" in walk and "pw.money_create(" in walk
    assert walk.index("pw.solution_create(") < walk.index("wire.confirm()") < walk.index("pw.money_create(")


def test_the_lineage_is_held_to_the_chain():
    assert pw.lineage_faults({"problemProjectId": "p", "solutionProjectId": None}, problem="p") == []
    assert pw.lineage_faults({"problemProjectId": "p", "solutionProjectId": "s"}, problem="p", solution="s") == []
    # a money study that reads like the old name-only start: the problem named, no solution
    old = pw.lineage_faults({"problemProjectId": "p", "solutionProjectId": None}, problem="p", solution="s")
    assert [f["what"] for f in old] == ["the lineage does not name the solution"]
    assert {f["what"] for f in pw.lineage_faults(None, problem="p", solution="s")} == {
        "the lineage does not name the problem", "the lineage does not name the solution"}


def test_the_idea_name_is_the_corridors():
    # VectorCorridor.ideaName: the mechanism's short name, else the idea's lines' name
    assert pw.idea_name({"shortName": "Crumbcount", "name": "Crumbcount for bakeries"}) == "Crumbcount"
    assert pw.idea_name({"shortName": "  ", "name": "Crumbcount"}) == "Crumbcount"
    assert pw.idea_name({"shortName": None, "name": None, "what": None}) is None
    assert pw.idea_name(None) is None


def test_the_sign_off_is_composed_with_the_served_name():
    told = {"way": "FEE", "amount": 300, "period": "month", "unit": "bakery", "upfront": True, "upfrontAmount": 500}
    assert pw.composed_sign_off(told, "the head baker", name="Crumbcount") == (
        "Crumbcount would be about $300 per bakery a month, plus about $500 up front. Could you sign off on that "
        "yourself, or would the head baker have to agree?")
    with pytest.raises(TypeError):
        pw.composed_sign_off(told, "the head baker")          # no default name: the served one, always


#: A bakery's entry, in the back-test's shape (synthetic; no back-test file is read here).
BAKERY = {"id": "90-crumbcount", "title": "Crumbcount - the end-of-day count for a bakery",
          "solution_mechanism": {"actor": "The bakery", "trigger": "the shop closes",
                                 "mechanism": "counts what is left on the shelves with a phone",
                                 "output": "tomorrow's bake list", "short_name": "end-of-day count"},
          "statements": {"solution": "Crumbcount counts what is left at closing and writes tomorrow's bake list."}}
BAKERY_STORY = {"limits": ["The count is done by hand"], "cost": "loaves thrown away every night"}


class FakeRun:
    """The founder's signed-in call, answered as keel-cloud 340 does: a SOLUTION on the problem is 201, every idea
    write 200 (each beat closed), idea/confirm 200; a COMMERCIAL start is 201 only on the agreed solution."""

    def __init__(self):
        self.sent: list[tuple[str, str, dict | None]] = []
        self.agreed: set[str] = set()

    def call(self, method, path, body=None):
        self.sent.append((method, path, body))
        if path == "/v2/projects" and body["scope"] == "SOLUTION":
            return 201, {"projectId": "s-1", "lineage": {"problemProjectId": body["parentProjectId"],
                                                         "solutionProjectId": None}}
        if path == "/v2/projects" and body["scope"] == "COMMERCIAL":
            if body.get("parentProjectId") not in self.agreed or "offerName" in body:
                return 422, {"code": "NEEDS_SOLUTION_PROJECT", "rule": "lineage"}
            return 201, {"projectId": "m-1", "lineage": {"problemProjectId": "p-1", "solutionProjectId": "s-1"}}
        if path.endswith("/idea/confirm"):
            self.agreed.add(path.split("/")[3])
            return 200, {"build": {"state": "pending"}}
        return 200, {"done": True, "next": "check"}


def test_the_solution_is_agreed_with_nothing_more_and_the_money_study_starts_on_it():
    from evals.e2e_339_price_wizard import agree_a_solution
    run = FakeRun()
    out = agree_a_solution(run, BAKERY, BAKERY_STORY, "p-1", "339 solution bakery")
    assert out["id"] == "s-1" and out["confirm"] == 200 and out["brand"]["name"] == "Crumbcount"
    assert [(m, p) for m, p, _ in run.sent] == [
        ("POST", "/v2/projects"), ("POST", "/v2/projects/s-1/story/confirm"), ("PUT", "/v2/projects/s-1/idea/brand"),
        ("PUT", "/v2/projects/s-1/idea/turns/1"), ("PUT", "/v2/projects/s-1/idea/turns/2"),
        ("PUT", "/v2/projects/s-1/idea/turns/3"), ("PUT", "/v2/projects/s-1/idea/turns/4"),
        ("POST", "/v2/projects/s-1/idea/confirm")]          # no build waited for, no pilot, no lock
    assert run.sent[0][2] == pw.solution_create("339 solution bakery", "p-1")
    status, created = run.call("POST", "/v2/projects", pw.money_create("339 money bakery", out["id"]))
    assert status == 201 and pw.lineage_faults(created["lineage"], problem="p-1", solution="s-1") == []
    # the old start, refused as keel-cloud 340 refuses it
    assert run.call("POST", "/v2/projects", {"name": "x", "scope": "COMMERCIAL", "parentProjectId": "p-1",
                                             "offerName": "Crumbcount"})[0] == 422
