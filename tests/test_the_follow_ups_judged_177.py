"""Spec 177: the follow-ups' lines, the cards and the judge -- the mirror of keel-cloud 293 (contract 104, registry 10)
with no stack and no model.

FR-1 the lines (`interviewer_fake.LADDER_293` and its fallbacks, forms, second stem and headings held to the registry
export the stack runs; the composer's defaults, said-back slots and placeholders held to the cloud's sources; `compose`
on keel-cloud 293's own table of every line as filled for the payroll study, and on the Lullaby fixtures; the sense
check's reasons; the three mirrors beside it -- `three_surfaces`, `solution_surfaces`, `instructions.corpus`,
`instructions.spoken`); FR-2 the cards (section 7 on the nine rungs, byte for byte the cloud's, the digest); FR-3 the
judge's machinery (the people and what they are owed, the answers on the wire, code's reads, the prompt, the judge's
answer read back, the sheet written and read back on a canned sheet, the config, the leg and the make target); FR-4
these tests. The siblings' sources are read from the checkouts the stack runs (`stack.toml`); nothing paid.
"""

from __future__ import annotations

import hashlib
import json
import re
import tomllib
from pathlib import Path

import pytest
import yaml

from harness import follow_ups as fu
from harness import interviewer_fake as fake
from harness import solution_surfaces as sol
from harness import three_surfaces as ts
from instructions import corpus as corpus_mod
from instructions import registry as registry_mod
from instructions import spoken
from quality import cards
from stack.config import load_config

CONFIG = load_config(validate=False)
CLOUD = Path(CONFIG.keel_cloud)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"
REPO = Path(__file__).resolve().parent.parent


def _need(path: Path) -> Path:
    if not path.exists():
        pytest.skip(f"{path} is not in the sibling checkout")
    return path


def _text(path: Path) -> str:
    return _need(path).read_text(encoding="utf-8")


def _registry() -> dict:
    registry = json.loads(_text(CLOUD / "src/main/resources/keel/dimension-registry.json"))
    if int(registry.get("version") or 0) < registry_mod.REGISTRY_293:
        pytest.skip(f"keel-cloud's registry is at {registry.get('version')}, before 293's 10")
    return registry


def _blocks(registry: dict) -> dict[str, dict]:
    vectors = ("PROBLEM", "SOLUTION", "COMMERCIAL")
    entries = sorted(registry["dimensions"], key=lambda e: (vectors.index(e["vector"]), e["order"]))
    return {e["key"]: e["follow_up"] for e in entries if e.get("follow_up")}


#: keel-cloud 293's own table (its tasks.md, *Every line as filled for the payroll study*): the practitioner's values.
PAYROLL = {"{job}": "run an approved payroll without errors", "{task_ing}": "running an approved payroll without errors",
           "{name}": "Runcheck", "{own_short}": "an error-free payroll run", "{their_pick}": "chasing late timesheets",
           "{their_next}": "keeping tax rules current",
           "{the_setup}": fake.the_setup(["to connect the two hour systems", "an hour of training"])}
LINES = [
    ("problem.prevalence", {}, {},
     "How do you run an approved payroll without errors, and why doesn't this issue happen to you?",
     "How do you run an approved payroll without errors, and why doesn't this issue happen to you?"),
    ("problem.frequency", {"{their_answer}": "about half the time"}, {},
     "You said about half the time. What's different on the times it doesn't happen?",
     "What's different on the times it doesn't happen?"),
    ("problem.frequency", {"{their_answer}": "now and then"}, {},
     "You said now and then. What's different on the times it doesn't happen?",
     "What's different on the times it doesn't happen?"),
    ("problem.frequency", {}, {"also": True},
     "You said never. But it happened to you that time. What was different?",
     "It happened to you that time. What was different?"),
    ("problem.importance", {}, {"picks": 1},
     "Why does chasing late timesheets matter more to you than an error-free payroll run?",
     "Why did the ones you picked matter more to you?"),
    ("problem.importance", {}, {"picks": 2},
     "Why do chasing late timesheets and keeping tax rules current matter more to you than an error-free payroll run?",
     "Why did the ones you picked matter more to you?"),
    ("problem.importance", {}, {"picks": 0},
     "You said none of these. What would you most like made easier instead?",
     "Why did the ones you picked matter more to you?"),
    ("problem.importance", {"{own_short}": "running an approved payroll without errors"}, {"picks": 1},
     "Why does chasing late timesheets matter more to you than running an approved payroll without errors?",
     "Why did the ones you picked matter more to you?"),
    # two picks past the cap (23 words, the own row unnamed): the block's shorter form, *those two* -- spec 179 FR-3
    # re-pin (keel-cloud 295 FR-3: 293's one-pick form that dropped a pick is gone)
    ("problem.importance", {"{own_short}": "running an approved payroll without errors",
                            "{their_pick}": "getting sign-off from busy signers"}, {"picks": 2},
     "Why do those two matter more to you than running an approved payroll without errors?",
     "Why did the ones you picked matter more to you?"),
    ("solution.compatibility", {}, {},
     "You said no. What would get in the way of running an approved payroll without errors with Runcheck?",
     "What would get in the way of running an approved payroll without errors with Runcheck?"),
    ("solution.relative_advantage", {}, {},
     "You said no. What would Runcheck have to do better than the way you do it today?",
     "What would Runcheck have to do better than the way you do it today?"),
    ("solution.adoption_friction", {"{the_setup}": fake.the_setup(["to connect the two hour systems"])}, {},
     "You said no. What makes connecting the two hour systems a trouble to start?",
     "What makes starting with Runcheck a trouble?"),
    # the setup past 20 words / none named: the shorter form
    ("solution.adoption_friction", {"{the_setup}": None}, {},
     "You said no. What makes starting with Runcheck a trouble?",
     "What makes starting with Runcheck a trouble?"),
    ("commercial.price", {"{band}": "about $2 to $5 a month"}, {},
     "You said about $2 to $5 a month. What would make Runcheck worth more to you than that?",
     "What would make Runcheck worth more to you?"),
    ("commercial.price", {}, {"would_not_pay": True},
     "You said you wouldn't pay for Runcheck. What would change your mind?",
     "What would change your mind?"),
    ("commercial.buyer_payer_alignment", {"{their_answer}": "yes, someone else had to agree"}, {},
     "You said yes, someone else had to agree. Who, and what did they need to see?",
     "Who had to agree, and what did they need to see?"),
    ("commercial.purchase_friction", {"{their_answer}": "1 to 3 months"}, {},
     "You said 1 to 3 months. What would take that time when buying Runcheck?",
     "What would take the time when buying Runcheck?"),
]


# ------------------------------------------------------------------------------------------- FR-1 the lines

def test_the_ladder_of_record_is_registry_tens_own():
    """Every rung of registry 10, in the registry's order, with its `against` (or `lock_rule`), its `text` and its
    `spoken` -- the same words -- exactly; the two without a block `NO_FOLLOW_UP`; the `checks.9_follow_up` block."""
    registry = _registry()
    blocks = _blocks(registry)
    theirs = [(key, b["against"] if b["against"] == fake.LOCK_RULE else tuple(b["against"]), b["text"], b["spoken"])
              for key, b in blocks.items()]
    assert list(fake.LADDER_293) == theirs
    assert all(text == spoken for _, _, text, spoken in fake.LADDER_293)
    assert tuple(e["key"] for e in registry["dimensions"] if not e.get("follow_up")) == fake.NO_FOLLOW_UP
    checks = registry.get("checks", {}).get("9_follow_up") or {}
    assert tuple(checks.get("rungs") or ()) == fake.RUNGS_293 and tuple(checks.get("without") or ()) == fake.NO_FOLLOW_UP
    assert sorted(checks.get("lock_rule") or ()) == sorted(r[0] for r in fake.LADDER_293 if r[1] == fake.LOCK_RULE)
    assert tuple(checks.get("also") or ()) == tuple(fake.ALSO_293)
    assert int(registry["version"]) == registry_mod.REGISTRY_293 == 10


def test_the_fallbacks_forms_second_stem_and_headings_are_the_registrys():
    blocks = _blocks(_registry())
    assert {k: b["fallback"] for k, b in blocks.items()} == fake.FALLBACKS
    assert {k: b["heading"] for k, b in blocks.items()} == fake.RUNG_HEADINGS_293
    forms = {k: {f: b[f] for f in ("several", "none", "shorter") if b.get(f)} for k, b in blocks.items()
             if any(b.get(f) for f in ("several", "none", "shorter"))}
    assert forms == fake.FORMS
    for key, b in blocks.items():
        assert "named" not in b and "named" not in (b.get("also") or {}), key       # D1: the loader refuses it
        also = b.get("also")
        if also:
            assert (tuple(also["on"]), also["text"], also["spoken"], also["heading"]) == fake.ALSO_293[key]
            assert also["fallback"] == fake.ALSO_FALLBACKS[key]
    assert set(fake.ALSO_293) == set(fake.ALSO_FALLBACKS) == {k for k, b in blocks.items() if b.get("also")}


def test_every_placeholder_is_known_and_a_fallback_holds_the_projects_words_alone():
    blocks = _blocks(_registry())
    for key, b in blocks.items():
        assert fake.placeholders_in(b["text"]) == b["placeholders"], key
        assert set(b["placeholders"]) <= set(fake.PLACEHOLDERS) <= set(fake.FILL_DEFAULTS), key
        assert set(fake.placeholders_in(b["fallback"])) <= set(fake.SPOKEN_PLACEHOLDERS), key
        for form in ("several", "none", "shorter"):
            if b.get(form):
                assert set(fake.placeholders_in(b[form])) <= set(fake.PLACEHOLDERS), (key, form)
    block = _text(JAVA / "domain/vectors/FollowUpBlock.java")

    def java_list(name: str) -> tuple[str, ...]:
        m = re.search(rf"{name} = List\.of\((.*?)\);", block, re.S)
        assert m, name
        return tuple(re.findall(r'"(\{[a-z_]+\})"', m.group(1)))
    assert java_list("PLACEHOLDERS") == fake.PLACEHOLDERS
    assert java_list("SPOKEN_PLACEHOLDERS") == fake.SPOKEN_PLACEHOLDERS
    assert java_list("SAID_BACK") == fake.SAID_BACK


def test_the_composers_defaults_said_back_cap_budget_and_log_lines_are_the_clouds():
    composer = _text(JAVA / "application/FollowUpComposer.java")
    defaults = re.search(r"DEFAULTS = Map\.of(?:Entries)?\((.*?)\);", composer, re.S)
    assert defaults and "NO_NAME" in defaults.group(1)
    body = defaults.group(1).replace("NO_NAME", f'"{fake.NO_NAME}"')
    pairs = dict(re.findall(r'"(\{[a-z_]+\})",\s*"([^"]*)"', body))
    assert pairs == fake.FILL_DEFAULTS
    assert f'WOULD_NOT_PAY_FALLBACK = "{fake.WOULD_NOT_PAY_FALLBACK}"' in composer
    assert f'WOULD_NOT_PAY_BAND = "{fake.WOULD_NOT_PAY_BAND}"' in composer and f'NO_NAME = "{fake.NO_NAME}"' in composer
    assert "WORTH_MORE =" not in composer                       # 293 retired Price's said-back form
    assert "SAID_MAX_WORDS = com.keeldiscovery.cloud.domain.vectors.ShortName.MAX_WORDS + 1" in composer
    assert fake.SAID_MAX_WORDS == 6
    for reason in fake.SENSE_REASONS:
        assert f'"{reason}"' in composer, reason
    assert 'log.info("follow-up fallback: rung={} apart={} reason={}"' in composer
    service = _text(JAVA / "application/InterviewService.java")
    assert f"SPOKEN_BUDGET = java.time.Duration.ofSeconds({fake.SPOKEN_BUDGET_S})" in service
    assert 'log.info("follow-up spoken: project={} clip={} ms={}"' in service
    assert fake.SPOKEN_LOG == "follow-up spoken:" and fake.FALLBACK_LOG == "follow-up fallback:"


@pytest.mark.parametrize("dimension,values,kw,text,fallback", LINES, ids=[f"{r[0]}-{i}" for i, r in enumerate(LINES)])
def test_every_line_as_filled_for_the_payroll_study(dimension, values, kw, text, fallback):
    """keel-cloud 293's own table reproduced by `compose`: the text and the spoken line the same, the fallback the
    pre-made clip's."""
    got = fake.compose(dimension, {**PAYROLL, **values}, **kw)
    assert got["text"] == got["spoken"] == text, got
    assert got["fallback"] == fallback, got
    for sentence in fake.sentences(text):
        assert fake.words(sentence) <= fake.STEM_MAX_WORDS, sentence
    assert text.endswith("?") and text.count("?") == 1


def test_the_lullaby_compatibility_line_falls_to_its_fallback_and_passes_with_the_brand():
    """keel-cloud 293 judgement call 5: the filled line past the cap (23 words with a long name) is the fallback --
    itself 23 words, served unchecked; with the brand *Lullaby* the line passes whole (18 words)."""
    values = {"{task_ing}": "working out what the baby needs and settling the baby", "{name}": "a suggested reason for crying"}
    got = fake.compose("solution.compatibility", values)
    assert got["reason"] == "over_the_cap"
    assert got["text"] == got["fallback"] == ("What would get in the way of working out what the baby needs and settling "
                                              "the baby with a suggested reason for crying?")
    assert fake.words(got["text"]) == 23
    got = fake.compose("solution.compatibility", {**values, "{name}": "Lullaby"})
    assert got["reason"] is None and max(fake.words(x) for x in fake.sentences(got["text"])) <= fake.STEM_MAX_WORDS
    assert got["text"] == "You said no. What would get in the way of working out what the baby needs and settling the baby with Lullaby?"


def test_the_sense_checks_reasons_in_order():
    values = {"{their_pick}": "chasing late timesheets", "{own_short}": "an error-free payroll run"}
    assert fake.sense("Why does chasing late timesheets matter more to you than an error-free payroll run?",
                      ["{their_pick}", "{own_short}"], values) is None
    assert fake.sense("Why does {their_pick} matter?", ["{their_pick}"], {}) == "unfilled"
    assert fake.sense("Why does x matter more to you than y?", ["{their_pick}"], {"{their_pick}": " "}) == "unfilled"
    assert fake.sense("Why does {their_pick} matter?", [], values) == "unfilled"
    assert fake.sense("You said no. " + " ".join(["word"] * 20) + "?", [], values) is None      # within 20
    assert fake.sense("You said no. " + " ".join(["word"] * 21) + "?", [], values) == "over_the_cap"
    assert fake.sense("Why does a b c d e f g matter more to you?", ["{their_pick}"],
                      {"{their_pick}": "a b c d e f g"}) == "pasted_whole"
    assert fake.sense("You said no. What would get in the way", [], values) == "not_one_question"
    assert fake.sense("You said no? What would get in the way?", [], values) == "not_one_question"
    # the two-pick line past the cap falls to the one-pick form; a line with no shorter form falls to the fallback
    long_values = {**PAYROLL, "{own_short}": "running an approved payroll without errors",
                   "{their_pick}": "getting sign-off from busy signers"}
    # spec 179 FR-3 re-pin (keel-cloud 295 FR-3): the shorter form is the block's *those two*, never the one-pick form
    assert fake.shorter_of("problem.importance", 2) == fake.FORMS["problem.importance"]["shorter"]
    assert fake.shorter_of("problem.importance", 1) is None and fake.shorter_of("commercial.price", 0) is None
    assert fake.compose("problem.importance", long_values, picks=2)["reason"] is None
    over = fake.compose("commercial.price", {**PAYROLL, "{band}": " ".join(["one"] * 20)})
    assert over["reason"] == "over_the_cap" and over["text"] == "What would make Runcheck worth more to you?"
    assert fake.wording_of("solution.adoption_friction", 0, {"{the_setup}": None}) == fake.FORMS["solution.adoption_friction"]["shorter"]
    assert fake.wording_of("solution.adoption_friction", 0, {"{the_setup}": "an hour of training"}) == \
        fake.rung_293("solution.adoption_friction")[2]
    assert fake.the_setup([]) is None and fake.the_setup(["to connect the two hour systems", "an hour of training"]) == \
        "connecting the two hour systems and an hour of training"


def test_the_three_mirrors_beside_the_fake_say_the_same_lines():
    lines = spoken.follow_up_lines()
    assert list(lines) == list(fake.RUNGS_293)
    assert lines["problem.frequency"]["also"]["fallback"] == fake.ALSO_FALLBACKS["problem.frequency"]
    assert lines["problem.importance"]["forms"] == fake.FORMS["problem.importance"]
    assert ts.PREVALENCE_LINE == fake.FALLBACKS[ts.PREVALENCE] == fake.rung_293(ts.PREVALENCE)[2]
    assert ts.DIFFERENCE_LINE == fake.rung_293(ts.FREQUENCY)[2] and ts.DIFFERENCE_FALLBACK == fake.FALLBACKS[ts.FREQUENCY]
    assert ts.NEVER_LINE == fake.ALSO_293[ts.FREQUENCY][1] and ts.NEVER_FALLBACK == fake.ALSO_FALLBACKS[ts.FREQUENCY]
    assert (ts.IMPORTANCE_LINE, ts.IMPORTANCE_SEVERAL, ts.IMPORTANCE_NONE, ts.IMPORTANCE_FALLBACK) == (
        fake.rung_293(ts.IMPORTANCE)[2], fake.FORMS[ts.IMPORTANCE]["several"], fake.FORMS[ts.IMPORTANCE]["none"],
        fake.FALLBACKS[ts.IMPORTANCE])
    for key, (text, heading) in sol.WHYS.items():
        assert text == fake.rung_293(key)[2] and heading == fake.RUNG_HEADINGS_293[key], key
        assert sol.WHY_FALLBACKS[key] == fake.FALLBACKS[key]
    assert sol.ADOPTION_SHORTER == fake.FORMS[sol.ADOPTION_FRICTION]["shorter"]
    assert corpus_mod.FOLLOW_UP_RUNGS == fake.RUNGS_293
    assert set(corpus_mod.FOLLOW_UP_RUNGS_RETIRED) == {"problem.current_solution_satisfaction", "commercial.commitment"}
    # the walks read a why by its rung's phrase, 293's filled lines and the fallbacks alike (spec 176 DRIFT #165)
    assert ts.rung_of_why("How do you run the payroll, and why doesn't this issue happen to you?") == ts.PREVALENCE
    assert ts.rung_of_why("You said now and then. What's different on the times it doesn't happen?") == ts.FREQUENCY
    assert ts.rung_of_why(ts.NEVER_FALLBACK) == ts.FREQUENCY and ts.rung_of_why(ts.IMPORTANCE_FALLBACK) is None
    assert ts.why_said({"dimension": ts.FREQUENCY, "text": ts.NEVER_LINE}) == ts.NEVER_SAID
    assert ts.why_said({"dimension": ts.FREQUENCY, "text": "You said never. " + ts.NEVER_FALLBACK}) == ts.NEVER_SAID
    assert ts.why_said({"dimension": ts.FREQUENCY, "text": ts.DIFFERENCE_FALLBACK}) == ts.WHY_SAID[ts.FREQUENCY]
    assert sol.why_matches(sol.COMPATIBILITY, "You said no. What would get in the way of running the payroll with Runcheck?")
    assert sol.why_matches(sol.ADOPTION_FRICTION, "What makes starting with Runcheck a trouble?")
    assert sol.why_matches(sol.RELATIVE_ADVANTAGE, sol.WHYS_BEFORE_293[sol.RELATIVE_ADVANTAGE][0])
    assert not sol.why_matches(sol.COMPATIBILITY, ts.IMPORTANCE_FALLBACK)
    assert registry_mod.is_293(type("R", (), {"version": 10})()) and not registry_mod.is_293(type("R", (), {"version": 9})())
    assert fake.walks_293("COMMERCIAL_B2B", True) == tuple(fu.MONEY_DIMENSIONS)
    assert len(fake.walks_293("PRIMARY", True)) == 6 and fake.walks_293("PRIMARY", False) == fake.RUNGS_293


def test_the_pre_293_ladder_is_kept_whole_for_the_walks_records():
    """Spec 177 judgement call: the back-test walk's expectation table (`LADDER`, `ALSO`, `NAMED`, `RUNG_HEADINGS`) is
    keel-cloud 208's as before; the ladder of record is `LADDER_293`."""
    assert fake.LADDER_SHA == "7c96988d" and fake.LADDER_SHA_293 == "4a0caa30"
    assert len(fake.LADDER) == 9 and fake.LADDER[0][0] == "problem.importance"
    assert set(fake.NAMED) == set(fake.NAMED_RETIRED_293) and set(fake.ALSO_NAMED) == set(fake.ALSO_NAMED_RETIRED_293)
    assert set(fake.ALSO) == set(fake.ALSO_RETIRED_293)
    assert fake.RUNG_HEADINGS_293 != fake.RUNG_HEADINGS and "commercial.commitment" in fake.RUNG_HEADINGS


# ------------------------------------------------------------------------------------------- FR-2 the cards

def test_section_seven_is_on_the_nine_rungs_cards_byte_for_byte_the_clouds():
    theirs = _text(CLOUD / "src/main/resources/keel/dimension-cards.md")
    ours = cards.cards_text()
    assert hashlib.sha256(ours.encode("utf-8")).hexdigest() == cards.CARDS_SHA256
    for key in fake.RUNGS_293:
        mine = cards.section(cards.card(key), 7)
        assert mine.startswith("The follow-up") or "follow-up" in cards.card(key).split("#### 7.")[1].split("\n")[0]
        assert mine == cards.section(cards.card(key, theirs), 7), key
        assert "keel-cloud 293" in cards.card(key).split("#### 7.")[1].split("\n")[0]
    for key in fake.NO_FOLLOW_UP:
        with pytest.raises(cards.CardError):
            cards.section(cards.card(key), 7)
    # the cloud's copy differs in the moved cards alone and owes the re-vendor: 177's DRIFT #170 (keel-cloud 295 FR-6
    # re-vendored spec 178's file whole, `ae7f7b05...`), then spec 179 FR-4's two money cards (DRIFT #172)
    assert set(cards.differing_cards(theirs)) <= set(cards.CARDS_MOVED)
    assert "problem.prevalence" not in cards.differing_cards(theirs)
    review = _text(JAVA / "application/RespondentReview.java")
    sha = re.search(r'CARDS_SHA256 = "([0-9a-f]{64})"', review).group(1)
    assert sha == hashlib.sha256(theirs.encode("utf-8")).hexdigest()
    assert sha in ("a679faf01cfaafdaa93e4dae1e67ca6a712fc651552a46d9981a02b6c540c9a3",      # 293's vendoring
                   "ae7f7b05665e6e2b11edd27b87baf8be6ed52e3cace272c9772a5f435591b502",      # 295's (spec 178's file)
                   cards.CARDS_SHA256)                                                        # the re-vendor owed


# ------------------------------------------------------------------------------------------- FR-3 the judge

def _interview(**items) -> dict:
    parts = []
    for dimension, (question, labels) in items.items():
        parts.append({"items": [{"itemId": f"i-{dimension}", "dimension": dimension, "question": question,
                                 "options": [{"optionId": f"o-{dimension}-{i}", "label": l} for i, l in enumerate(labels)],
                                 "escape": {"code": "NONE_OF_THESE", "label": "None of these"}
                                 if dimension == ts.IMPORTANCE else None}]})
    return {"parts": parts, "gate": {"question": "In the last month, have you encountered this issue?"},
            "followUps": [{"dimension": ts.FREQUENCY, "spoken": ts.DIFFERENCE_FALLBACK},
                          {"dimension": fu.PRICE, "spoken": "What would make Runcheck worth more to you?"}]}


PROBLEM_WIRE = _interview(**{ts.FREQUENCY: ("When you run the payroll, how often does it happen?", list(ts.FREQUENCY_LABELS)),
                             ts.IMPORTANCE: ("Which would you most like made easier?",
                                             ["Running an approved payroll without errors", "Chasing late timesheets",
                                              "Keeping tax rules current"])})
MONEY_WIRE = _interview(**{fu.PRICE: ("What would Runcheck be worth to you a month?",
                                      ["Under $2", "$2 to $5", "$5 to $10", "$10 to $20", "$20 or more",
                                       "I wouldn't pay for this"]),
                           fu.BUYER: ("Who had to agree?", ["No, I decided on my own", "Yes, someone else had to agree",
                                                            "Someone else agreed", "Someone else decided"]),
                           fu.FRICTION: ("How long would buying take?", ["Under 6 weeks", "6 weeks to 3 months",
                                                                       "3 to 6 months", "6 months to a year",
                                                                       "Over a year", "It wouldn't be needed"])})


def test_the_people_are_owed_what_keel_cloud_owes_them():
    for person in fu.PROBLEM_PEOPLE:
        own = person["importance"] == "own"
        assert person["owed"] == ts.owed_whys(person["gate"], person["frequency"], own), person["who"]
    for person in fu.SOLUTION_PEOPLE:
        assert person["owed"] == sol.owed(person["picks"])[0], person["who"]
    heard = {r for p in fu.PROBLEM_PEOPLE + fu.SOLUTION_PEOPLE + fu.MONEY_PEOPLE for r in p["owed"]}
    assert heard == set(fake.RUNGS_293), "every rung of the three stages is heard by someone"
    assert [p["importance"] for p in fu.PROBLEM_PEOPLE] == ["none", "one", "two", "own"]
    assert [p["price"] for p in fu.MONEY_PEOPLE] == ["below", "at", "would_not_pay"]
    assert fu.ENTRIES == ("payroll", "03-lullaby") and fu.STAGES == ("problem", "solution", "money")


def test_the_answers_on_the_wire_by_label_and_place():
    tasks = ["Chasing late timesheets", "Keeping tax rules current"]
    own = "Running an approved payroll without errors"
    none = fu.problem_answers(fu.PROBLEM_PEOPLE[0], PROBLEM_WIRE, other_tasks=tasks, own_label=own)
    assert none == [{"itemId": f"i-{ts.IMPORTANCE}", "chip": fu.NONE_OF_THESE_CHIP}]
    one = fu.problem_answers(fu.PROBLEM_PEOPLE[1], PROBLEM_WIRE, other_tasks=tasks, own_label=own)
    assert one[0] == {"itemId": f"i-{ts.FREQUENCY}", "optionIds": [f"o-{ts.FREQUENCY}-2"]}
    assert one[1] == {"itemId": f"i-{ts.IMPORTANCE}", "optionIds": [f"o-{ts.IMPORTANCE}-1"], "chip": fu.NOTHING_ELSE_CHIP}
    two = fu.problem_answers(fu.PROBLEM_PEOPLE[2], PROBLEM_WIRE, other_tasks=tasks, own_label=own)
    assert two[1]["optionIds"] == [f"o-{ts.IMPORTANCE}-1", f"o-{ts.IMPORTANCE}-2"] and "chip" not in two[1]
    never = fu.problem_answers(fu.PROBLEM_PEOPLE[3], PROBLEM_WIRE, other_tasks=tasks, own_label=own)
    assert never[0]["optionIds"] == [f"o-{ts.FREQUENCY}-4"] and never[1]["optionIds"][0] == f"o-{ts.IMPORTANCE}-0"
    assert fu.answer_said(none[0], PROBLEM_WIRE) == ts.NONE_OF_THESE
    assert fu.answer_said(one[1], PROBLEM_WIRE) == "Chasing late timesheets"
    assert fu.answer_said(two[1], PROBLEM_WIRE) == "Chasing late timesheets + Keeping tax rules current"
    assert fu.item_question(one[0], PROBLEM_WIRE).startswith("When you run") and fu.dimension_of(one[0], PROBLEM_WIRE) == ts.FREQUENCY
    below = fu.money_answers(fu.MONEY_PEOPLE[0], MONEY_WIRE)
    assert [a["optionIds"][0] for a in below] == [f"o-{fu.PRICE}-0", f"o-{fu.BUYER}-1", f"o-{fu.FRICTION}-4"]
    at = fu.money_answers(fu.MONEY_PEOPLE[1], MONEY_WIRE)
    assert [a["optionIds"][0] for a in at] == [f"o-{fu.PRICE}-4", f"o-{fu.BUYER}-0", f"o-{fu.FRICTION}-4"]
    wont = fu.money_answers(fu.MONEY_PEOPLE[2], MONEY_WIRE)
    assert [a["optionIds"][0] for a in wont] == [f"o-{fu.PRICE}-5", f"o-{fu.BUYER}-0", f"o-{fu.FRICTION}-0"]
    assert fu.answer_said(wont[0], MONEY_WIRE) == "I wouldn't pay for this"
    assert fu.served_fallbacks(PROBLEM_WIRE)[ts.FREQUENCY] == ts.DIFFERENCE_FALLBACK


def test_codes_reads_beside_the_judge_and_the_faults_it_names():
    heard = {"dimension": ts.FREQUENCY, "text": "You said now and then. What's different on the times it doesn't happen?",
             "spoken": "You said now and then. What's different on the times it doesn't happen?",
             "clip": {"url": "/v2/clips/abc", "seconds": 4.2}}
    read = fu.code_reads(heard, answer="Now and then", fallback=ts.DIFFERENCE_FALLBACK, stored=heard["text"])
    assert read == {"same_words": True, "one_question_mark": True, "longest_sentence": 8, "within_cap": True,
                    "answer_said_back": True, "is_fallback": False, "clip": True, "stored_question": True}
    assert fu.code_faults(read, ts.FREQUENCY) == []
    bad = fu.code_reads({"text": ts.DIFFERENCE_FALLBACK, "spoken": "other words", "clip": None},
                        answer="Now and then", fallback=ts.DIFFERENCE_FALLBACK, stored="something else")
    assert bad["is_fallback"] and not bad["answer_said_back"] and bad["stored_question"] is False
    faults = fu.code_faults(bad, ts.FREQUENCY)
    assert len(faults) == 3 and "293 FR-1" in faults[0] and "293 FR-2" in faults[1] and "293 FR-5" in faults[2]
    assert fu.code_reads({"text": "Why? And why?", "spoken": "Why? And why?"}, answer=None, fallback=None,
                         stored=None)["one_question_mark"] is False
    assert fu.log_lines_of("x follow-up spoken: project=p clip=c ms=5\nnoise\nz follow-up fallback: rung=r apart=false "
                           "reason=grammar\n") == ["follow-up spoken: project=p clip=c ms=5",
                                                   "follow-up fallback: rung=r apart=false reason=grammar"]


ROWS = [
    {"id": "pay-problem-1a", "entry": "payroll", "stage": "problem", "rung": ts.PREVALENCE,
     "context": ["the gate (In the last month, have you encountered this issue?): No"],
     "asked": "In the last month, have you encountered this issue?", "answer": "No",
     "heard": "How do you run an approved payroll without errors, and why doesn't this issue happen to you?",
     "code": {"is_fallback": True, "same_words": True, "one_question_mark": True, "longest_sentence": 17,
              "answer_said_back": False, "clip": True, "stored_question": True}},
    {"id": "pay-money-1a", "entry": "payroll", "stage": "money", "rung": fu.PRICE,
     "asked": "What would Runcheck be worth to you a month?", "answer": "$2 to $5",
     "heard": "You said about $2 to $5 a month. What would make Runcheck worth more to you than that?",
     "code": {"is_fallback": False, "same_words": True, "one_question_mark": True, "longest_sentence": 11,
              "answer_said_back": True, "clip": True, "stored_question": True}},
    {"id": "lul-solution-2a", "entry": "03-lullaby", "stage": "solution", "rung": sol.ADOPTION_FRICTION,
     "asked": "Could you start without much trouble?", "answer": "No",
     "heard": "You said no. What makes the setup a trouble to start?",
     "code": {"is_fallback": False, "same_words": True, "one_question_mark": True, "longest_sentence": 9,
              "answer_said_back": True, "clip": True, "stored_question": True}},
]
ANSWER = """Here is the array.
[
 {"id": "pay-problem-1a", "one_question": "pass", "says_answer_back": "pass", "under_20_words": "pass", "makes_sense": "pass", "verdict": "pass", "reason": "One question that names the job after the No."},
 {"id": "pay-money-1a", "one_question": "pass", "says_answer_back": "pass", "under_20_words": "pass", "makes_sense": "pass", "verdict": "pass", "reason": "The band is said back and one question follows."},
 {"id": "lul-solution-2a", "one_question": "pass", "says_answer_back": "pass", "under_20_words": "pass", "makes_sense": "fail", "verdict": "pass", "reason": "'the setup' is a placeholder's default, not the person's setup: they would wonder what setup is meant."}
]
Done."""


def test_the_prompt_the_judges_answer_and_the_sheet_read_back_on_a_canned_run(tmp_path):
    prompt = fu.judge_prompt(ROWS)
    assert "There are 3 follow-ups below" in prompt and prompt.count("### ") == 3
    assert ROWS[1]["heard"] in prompt and "the person answered: $2 to $5" in prompt
    assert "- earlier in this conversation: the gate (In the last month, have you encountered this issue?): No" in prompt
    assert prompt.count("- earlier in this conversation:") == 1 and "earlier in it is given" in prompt
    for rule in fu.RULES:
        assert f"`{rule}`" in prompt
    assert "{{lines}}" not in prompt and "Do not propose rewordings" in prompt
    judged = fu.parse_judgement(ANSWER)
    assert list(judged) == [r["id"] for r in ROWS]
    assert judged["pay-problem-1a"]["verdict"] == fu.PASS
    # a rule marked fail makes the verdict fail whatever the judge wrote on the verdict
    assert judged["lul-solution-2a"]["verdict"] == fu.FAIL and judged["lul-solution-2a"]["makes_sense"] == fu.FAIL
    with pytest.raises(ValueError):
        fu.parse_judgement("no array here")
    partial = fu.parse_judgement('[{"id": "x", "verdict": "fail"}]')
    assert partial["x"]["one_question"] == fu.FAIL and partial["x"]["reason"]
    cfg = tomllib.loads((REPO / "quality" / "readers.toml").read_text(encoding="utf-8"))[fu.READER_KEY]
    assert (cfg["model"], cfg["effort"], cfg["door"]) == ("claude-sonnet-5-5", "medium", "anthropic api")
    assert (cfg["usd_per_mtok_in"], cfg["usd_per_mtok_out"], cfg["usd_per_mtok_cache_read"]) == (2.0, 10.0, 0.2)
    body = fu.judge_body(cfg, prompt)
    assert body["model"] == "claude-sonnet-5-5" and body["output_config"] == {"effort": "medium"}
    assert body["thinking"] == {"type": "adaptive"} and body["fallbacks"] == "default"
    assert body["messages"][0]["content"][0]["text"] == prompt
    meta = {"started": "20261129T170000Z", "cloud": "4a0caa30", "web": "4ea4dacb", "eval": "abc1234", "contract": 105,
            "profile": "eval", "seconds": 900, "bundle": "runs/x", "model": cfg["model"], "effort": cfg["effort"],
            "door": cfg["door"]}
    sheet = fu.sheet_markdown(meta, ROWS, judged, log_lines=["follow-up fallback: rung=problem.prevalence apart=false "
                                                               "reason=grammar"], faults=[], notes=["a note"],
                              cost={"cost_usd": 0.0412, "input_tokens": 5100, "output_tokens": 900, "seconds": 31.0})
    (tmp_path / fu.SHEET_NAME).write_text(sheet, encoding="utf-8")
    assert "**A fail is a defect of keel-cloud 293**" in sheet and "$0.0412" in sheet and "claude-sonnet-5-5" in sheet
    assert "### Defects of keel-cloud 293 (the judge's fails)" in sheet
    assert "- **lul-solution-2a** (03-lullaby · solution · solution.adoption_friction)" in sheet
    assert "fails makes sense as the next thing:" in sheet
    back = fu.read_sheet(sheet)
    assert [r["id"] for r in back["rows"]] == [r["id"] for r in ROWS]
    assert back["passed"] == 2 and [d["id"] for d in back["defects"]] == ["lul-solution-2a"]
    assert back["named"] == ["lul-solution-2a"] and back["not_judged"] == 0
    assert back["rows"][0]["fallback"] is True and back["rows"][1]["fallback"] is False
    assert back["rows"][1]["heard"] == ROWS[1]["heard"] and back["rows"][2]["makes_sense"] == fu.FAIL
    dry = fu.sheet_markdown(meta, ROWS, {}, log_lines=[], faults=["pay-money-1a: no clip"], notes=[], cost=None)
    assert "not run (no key, or DRY)" in dry and "### Defects code names" in dry
    assert fu.read_sheet(dry)["not_judged"] == 3 and fu.read_sheet(dry)["defects"] == []


def test_the_leg_the_runner_and_the_make_target():
    import evals.e2e_177_follow_ups as leg       # noqa: PLC0415

    assert leg.CONTRACT_177 == 104 and len(leg.LEGS) == 2 and all("177" in i for i, _ in leg.LEGS)
    canon = yaml.safe_load(_text(CLOUD / "canon" / "openapi-v2.yaml"))
    assert int(canon["info"]["x-keel-contract"]) >= leg.CONTRACT_177
    # the contract's own examples pass the sense check as lines heard (one question, within the cap)
    examples = canon["components"]["schemas"]["FollowUpQuestion"]["examples"]
    assert len(examples) >= 7
    for example in examples:
        assert example["text"] == example["spoken"]
        assert fake.sense(example["text"], [], {}) is None, example["text"]
    assert "the rung's fallback where the filled line failed the sense check" in \
        canon["components"]["schemas"]["FollowUpQuestion"]["properties"]["text"]["description"]
    makefile = (REPO / "Makefile").read_text(encoding="utf-8")
    assert re.search(r"^follow-ups-judge: venv\n\t.*KEEL_FOLLOW_UPS_DRY=1.*evals/e2e_177_follow_ups\.py", makefile, re.M)
    assert "follow-ups-judge" in makefile.split(".PHONY:")[1].split("\n\n")[0]
    assert leg.DRY_VAR == "KEEL_FOLLOW_UPS_DRY"
    cfg = leg.judge_config()
    assert cfg["model"] == "claude-sonnet-5-5" and cfg["effort"] == "medium"
    assert fu.PROMPT_PATH.is_file() and fu.SPEC_SHEET.name == "judge-sheet.md"
    assert (REPO / "quality" / "readers" / "follow-ups-judge.md").read_text(encoding="utf-8").count("{{") == 2
