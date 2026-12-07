"""keel-cloud 339 / keel-web 337 (the price card as a wizard) and keel-cloud 338 (the sign-off read before it is asked):
the pure half of `evals/e2e_339_price_wizard.py` -- the three money studies' plans, the chain each is started on
(keel-cloud 340: a problem, a solution on it, the money study on the solution; spec 182 FR-9), the walk of the wizard by
its served steps, the checks on what it served (one amount, never a range; the comparing number exactly where 339 FR-3
puts it), the sign-off as code composes it (`ItemFrames.buyerPayerAtPrice`, to tell a composed sentence from one the 338
check mended) and keel-web 337's test ids (the eval's mirror of the card; spec 332's `price-told` ids are gone).

No stack, no model, no network: `tests/test_price_wizard_339.py` holds it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# ------------------------------------------------------------------------------------------------ keel-web 337's ids

#: keel-web 337's test ids (spec 337 *Test ids*), by the source file that draws them. The Overview's price line is
#: `dimension-price-words` (*Your price: {priceWords}*, `PRICE_WORDS_LINE`).
WEB_IDS: dict[str, tuple[str, ...]] = {
    "src/components/calibration/PriceWizard.tsx": (
        "price-wizard", "price-question", "price-choices", "price-choice-other", "price-words", "price-words-rule",
        "price-amount", "price-note", "price-reading", "price-sentence", "price-typical", "price-typical-note"),
    "src/components/calibration/MoneyCard.tsx": ("money-back", "money-continue", "money-change", "money-yes"),
    "src/components/answers/DimensionStagePage.tsx": ("dimension-price-words",),
}
#: `price-choice-{value}`: the value in lower case, its spaces as `-` (keel-web `lib/priceWizard.ts` `choiceTestId`).
CHOICE_ID_SOURCE = "src/lib/priceWizard.ts"
#: The card's `data-state`: `reading`, the step's part in lower case, or `finish`.
CARD_STATES = ("reading", "way", "amount", "percent", "base", "period", "unit", "upfront", "upfront_amount", "typical",
               "finish")
#: Spec 332's open answer, removed by 337 FR-9 (one path): no source under `src/` draws these any more.
GONE_IDS = ("price-told", "price-heard", "price-prompts", "price-sum")
#: The Overview line's words around the served sentence (keel-web `translate.ts` `PRICE_WORDS_LINE`).
OVERVIEW_PREFIX = "Your price: "


def choice_test_id(value: str) -> str:
    """keel-web 337's `price-choice-{value}`."""
    return "price-choice-" + re.sub(r"\s+", "-", value.strip().lower())


# ------------------------------------------------------------------------------------------------ the wire's fields

#: keel-cloud 339's step -> the `PriceTold` field that answers it.
ANSWER_FIELD = {"WAY": "way", "AMOUNT": "amount", "PERCENT": "percent", "BASE": "base", "PERIOD": "period",
                "UNIT": "unit", "UPFRONT": "upfront", "UPFRONT_AMOUNT": "upfrontAmount", "TYPICAL": "typical"}


@dataclass(frozen=True)
class Study:
    """One money study: its key, what the founder answers to each part the wizard may serve, and what the walk owes.
    `told` is every answer the founder holds (sent whole on each Continue, as the web sends it); `typical` the comparing
    number where it is asked (None: the step must not appear); `own_unit` the unit is the founder's words, not a served
    choice."""
    key: str
    what: str
    told: dict
    typical: float | None
    typical_owed: bool
    finish: str
    own_unit: bool = False
    parts: tuple = field(default_factory=tuple)


#: The cost every study saves first (the cost card, spec 330): money, about $3,000 a month per terminal. The Transload
#: story says the cost in words only (*billed short ... gives up the trailer space*), so the founder types the number.
COST = {"mode": "MONEY", "low": 3000, "high": 3000, "period": "month", "measure": "$", "unit": "terminal"}
COST_UNIT = "terminal"
#: Who decides (the persona) and who else would have to agree (Buyer and payer, read by keel-cloud 288's roles read).
DECIDER_TITLE = "Operations director"
WHO_SAYS_YES = "The operations director signs off, but the terminal manager would have to agree too."

STUDIES: tuple[Study, ...] = (
    Study("fee-upfront", "a regular fee of $1,000 a month per terminal (the cost's own unit), $10,000 up front",
          {"way": "FEE", "amount": 1000, "period": "month", "unit": "terminal", "upfront": True,
           "upfrontAmount": 10000},
          typical=None, typical_owed=False,
          finish="They pay about $1,000 every month, per terminal, plus about $10,000 up front.",
          parts=("WAY", "AMOUNT", "PERIOD", "UNIT", "UPFRONT", "UPFRONT_AMOUNT")),
    Study("fee-camera", "a regular fee of $40 a month per camera (another unit: the comparing number, $800), nothing up "
                        "front",
          {"way": "FEE", "amount": 40, "period": "month", "unit": "camera", "upfront": False, "typical": 800},
          typical=800, typical_owed=True, own_unit=True,
          finish="They pay about $40 every month, per camera.",
          parts=("WAY", "AMOUNT", "PERIOD", "UNIT", "UPFRONT", "TYPICAL")),
    Study("one-price", "one price paid once, $12,000 per terminal",
          {"way": "ONE_TIME", "amount": 12000, "unit": "terminal"},
          typical=None, typical_owed=False,
          finish="They pay about $12,000 once, per terminal.",
          parts=("WAY", "AMOUNT", "UNIT")),
)


# ------------------------------------------------------------------------------------------------ the chain (340)

MARKET = {"country": "US"}


def solution_create(name: str, problem_id: str) -> dict:
    """`POST /v2/projects` for the solution: scope SOLUTION on the problem (keel-cloud 260 FR-1, 271)."""
    return {"name": name, "scope": "SOLUTION", "parentProjectId": problem_id, "market": dict(MARKET)}


def money_create(name: str, solution_id: str) -> dict:
    """`POST /v2/projects` for the money study: scope COMMERCIAL on an agreed solution project (keel-cloud 261 FR-1,
    340 FR-1). No `offerName`: the name-only start is gone (340 FR-2, contract 127)."""
    return {"name": name, "scope": "COMMERCIAL", "parentProjectId": solution_id, "market": dict(MARKET)}


def lineage_faults(lineage: dict | None, *, problem: str, solution: str | None = None) -> list[dict]:
    """The lineage a create answers (`ProjectCreated.lineage`), held to the chain: a solution names its problem; a money
    study names its solution and that solution's problem."""
    got = lineage or {}
    faults = []
    if got.get("problemProjectId") != problem:
        faults.append({"what": "the lineage does not name the problem", "lineage": got, "problem": problem})
    if solution is not None and got.get("solutionProjectId") != solution:
        faults.append({"what": "the lineage does not name the solution", "lineage": got, "solution": solution})
    return faults


def idea_name(view: dict | None) -> str | None:
    """The idea's name as the money study reads it (`GET idea`), by keel-cloud's `VectorCorridor.ideaName`: the
    mechanism's short name where it holds one, else the idea's lines' name. None where neither is there."""
    for key in ("shortName", "name"):
        value = str((view or {}).get(key) or "").strip()
        if value:
            return value
    return None


def held_after(study: Study, steps: list[dict]) -> dict:
    """The answers the founder holds after answering every step served so far: each served step's field, from the
    study's plan (the comparing number only once its step is served)."""
    held: dict = {}
    for step in steps:
        name = ANSWER_FIELD.get(str(step.get("part")))
        if name is None:
            continue
        if name == "typical":
            held["typical"] = study.typical if study.typical is not None else fallback_typical(study)
        elif name in study.told:
            held[name] = study.told[name]
    return held


def fallback_typical(study: Study) -> float:
    """A comparing number served where 339 FR-3 says it must not be (a product fault, recorded): the founder's honest
    one -- the fee a month for one terminal, the upfront spread over a year, or the one price -- so the walk reaches
    the finish and the rest is still read."""
    t = study.told
    if t.get("way") == "ONE_TIME":
        return float(t.get("amount") or 0)
    return float(t.get("amount") or 0) + float(t.get("upfrontAmount") or 0) / 12.0


def unanswered(steps: list[dict], held: dict) -> list[str]:
    """The served steps whose field the founder does not hold yet, in order."""
    return [str(s.get("part")) for s in steps if ANSWER_FIELD.get(str(s.get("part"))) not in held]


# ------------------------------------------------------------------------------------------------ what was served

RANGE_WORDS = re.compile(r"\b(between|range|lowest|highest|at least|at most|from \$[\d,]+ to)\b", re.I)
#: A money range said as one: *$600 to $1,000*, *5% to 10%*.
SAID_RANGE = re.compile(r"[$€£]\s?[\d,.]+\s+to\s+[$€£]?\s?[\d,.]+|\d+(?:\.\d+)?%\s+to\s+\d+(?:\.\d+)?%")


def range_faults(steps: list[dict], finish: dict | None) -> list[dict]:
    """339 FR-4: every amount one number. A step whose control is not CHOICE / MONEY / PERCENT, a question that asks
    for a range or says one, or a finish sentence / typical line that says one."""
    faults = []
    for s in steps or []:
        q = str(s.get("question") or "")
        if s.get("control") not in ("CHOICE", "MONEY", "PERCENT"):
            faults.append({"part": s.get("part"), "what": "a control that is not one tap or one number",
                           "control": s.get("control")})
        if RANGE_WORDS.search(q) or SAID_RANGE.search(q):
            faults.append({"part": s.get("part"), "what": "the question asks for or says a range", "question": q})
    for name in ("sentence", "typical", "typicalNote"):
        said = str((finish or {}).get(name) or "")
        if SAID_RANGE.search(said):
            faults.append({"part": "FINISH", "what": f"the finish's {name} says a range", "said": said})
    return faults


def typical_steps(steps: list[dict]) -> list[dict]:
    return [s for s in steps or [] if s.get("part") == "TYPICAL"]


def stored_low_equals_high(answer: dict | None) -> list[dict]:
    """339 FR-4: the stored price's amounts are one figure each (low = high; the upfront's low = high)."""
    price = (answer or {}).get("price") or {}
    faults = []
    for lo, hi in (("low", "high"), ("upfrontLow", "upfrontHigh")):
        if price.get(lo) is not None and price.get(hi) is not None and float(price[lo]) != float(price[hi]):
            faults.append({"what": f"{lo} != {hi}", "low": price.get(lo), "high": price.get(hi)})
    return faults


def step_row(step: dict) -> dict:
    """One served step as the report keeps it: part, question, choices (values), picked, note, blank, control."""
    return {"part": step.get("part"), "question": step.get("question"), "control": step.get("control"),
            "blank": step.get("blank"), "choices": [c.get("value") for c in step.get("choices") or []],
            "other": step.get("other"), "picked": step.get("picked"), "note": step.get("note")}


# ------------------------------------------------------------------------------------------------ the sign-off

STEM_MAX_WORDS = 20                                 # keel-cloud SpokenForm.STEM_MAX_WORDS
SIGN_OFF_FIXED = "Could you sign off on it yourself, or would someone else have to agree?"


def words(text: str) -> int:
    return len(str(text or "").split())


def money(amount: float, symbol: str = "$") -> str:
    """keel-cloud's money form for a whole amount: *$1,000*, *$12,000*, *$40*."""
    value = float(amount)
    return f"{symbol}{value:,.0f}" if value == int(value) else f"{symbol}{value:,.2f}"


def the_role(role: str | None) -> str:
    """`BeliefSentence.theRole` for a role as the roles read gives it (*the terminal manager*, *terminal manager*)."""
    if not role:
        return "someone else"
    r = role.strip()
    if re.match(r"^(the|a|an|their|your|my)\s", r, re.I):
        return r[0].lower() + r[1:]
    return "the " + (r[0].lower() + r[1:] if not re.match(r"^[A-Z]{2}", r) else r)


def composed_sign_off(told: dict, role: str | None, *, name: str, cost_unit: str = COST_UNIT,
                      symbol: str = "$") -> str:
    """The sign-off as code composes it at the lock (keel-cloud `ItemFrames.buyerPayerAtPrice` with spec 339's
    `PriceTold.words` and spec 128's `priceAsked`), for the three ways these studies take: a fee with something up
    front (two sentences), a fee alone (one), one price (spec 128's words, *, once* dropped). `name` is the idea's name
    the money study serves (`idea_name`, from its solution: keel-cloud 340)."""
    who = the_role(role)
    way = told.get("way")
    if way == "FEE":
        period = told.get("period")
        rate = " each time" if period == "each" else f" a {period}" if period else ""
        fee = f"about {money(told['amount'], symbol)}" + (f" per {told['unit']}" if told.get("unit") else "") + rate
        if told.get("upfront") and told.get("upfrontAmount") is not None:
            ask = f"Could you sign off on that yourself, or would {who} have to agree?"
            if words(ask) > STEM_MAX_WORDS:
                ask = "Could you sign off on that yourself, or would someone else have to agree?"
            up = f"about {money(told['upfrontAmount'], symbol)} up front"
            for lead in (name[:1].upper() + name[1:], "It"):
                priced = f"{lead} would be {fee}, plus {up}."
                if words(priced) <= STEM_MAX_WORDS:
                    return f"{priced} {ask}"
        said = fee
    elif way == "ONE_TIME":
        said = f"about {money(told['amount'], symbol)} per {cost_unit}"
    else:
        said = None
    for what in (said, name, "it"):
        if not what:
            continue
        asked = f"Could you sign off on {what} yourself, or would {who} have to agree?"
        if words(asked) <= STEM_MAX_WORDS:
            return asked
    return SIGN_OFF_FIXED


def _norm(text: str) -> str:
    return " ".join(str(text or "").split())


def sign_off_verdict(stored: str | None, composed: str) -> str:
    """`composed` where the stored sentence is code's own word for word (338 FR-2: *sound*, or a refused / failed
    check); `corrected` where it differs (only a mended sentence that kept every fact replaces it); `missing`."""
    if not stored:
        return "missing"
    return "composed" if _norm(stored) == _norm(composed) else "corrected"


def sign_off_faults(sentence: str | None, told: dict, role: str | None) -> list[dict]:
    """The spoken-form rules 338 holds a sign-off to (FR-2 K1-K5), read on what is stored: every sentence at most 20
    words, one question asked last, no bracket / slash / semicolon / quotation mark, every amount once and said with
    *about*, the unit, *up front* where an upfront cost is said, the role, the two-part choice."""
    s = _norm(sentence)
    if not s:
        return [{"what": "no sign-off stored"}]
    faults = []
    for one in re.split(r"(?<=[.?])\s+", s):
        if words(one) > STEM_MAX_WORDS:
            faults.append({"what": "a sentence past 20 words", "sentence": one, "words": words(one)})
    if s.count("?") != 1 or not s.endswith("?"):
        faults.append({"what": "not one question asked last"})
    if re.search(r"[()\[\]/;\"“”]", s):
        faults.append({"what": "a bracket, slash, semicolon or quotation mark"})
    for k in ("sign off", "yourself", "agree"):
        if k not in s:
            faults.append({"what": f"the two-part choice lost {k!r}"})
    amounts = [told.get("amount")] + ([told.get("upfrontAmount")] if told.get("upfront") else [])
    if told.get("way") in ("FEE", "ONE_TIME"):
        for a in [x for x in amounts if x is not None]:
            m = money(a)
            if s.count(m) != 1:
                faults.append({"what": f"{m} not said once", "count": s.count(m)})
            elif f"about {m}" not in s:
                faults.append({"what": f"{m} said without 'about'"})
        if "about about" in s:
            faults.append({"what": "'about about'"})
    if told.get("way") == "FEE" and told.get("upfront") and "up front" not in s:
        faults.append({"what": "the upfront cost said without 'up front'"})
    if role and the_role(role).split(" ", 1)[-1].lower() not in s.lower() and "someone else" not in s:
        faults.append({"what": "the role dropped", "role": role})
    return faults
