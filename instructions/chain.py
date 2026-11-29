"""The commercial chain's words, ladder and reading (spec 064 FR-1; keel-cloud 115 / 124), read-only ports.

keel-cloud 115 put the commercial chain on the wire -- a founder's cost today in three modes (MONEY, HOURS, RATE, over
one of six periods, `each` among them, per the founder's own unit), a price in four shapes (an amount a period, a share,
up front then a plan, free to them) that takes the cost's unit and period, and an Ability to pay that is a *reading* of
the two, never a ratio derived from money that does not compare. Corpus revision 13 (keel-cloud 124) lets an entry state
it, and its checker's rule C holds every word of it to the engine.

Nothing here is the eval's own arithmetic: every function is a port of keel-cloud's `CommercialChain` as
`canon/designs/measured-beliefs/sim/check_corpus_r13.py` ports it (the "as built" FR-1a names), so the loader's
refusals say what the checker says and the harness's read-backs (the equation line, the locked words) are the
engine's. A cost with no `unit` (and of mode AMOUNT or HOURS) and a price with no `shape` are *not* the chain's -- they
are read exactly as revision 12 reads them (`cost_in_chain`, `price_in_chain`).

Judgement call (064): keel-cloud 122 T017 ran the money ladder on to 100,000,000; the r13 checker's points stop at a
million and its refusal says "under 1,000,000". This module follows the checker (FR-1a), which serves the same codes for
every founder's low under 250,000 -- every entry's.
"""

from __future__ import annotations

import math
import re
from decimal import ROUND_HALF_UP
from decimal import Decimal as D

#: keel-cloud `Period.wires()` since 115: the five periods and `each` (no length, never normalised).
CHAIN_PERIODS = ("day", "week", "month", "quarter", "year", "each")
CHAIN_PERIOD_WORDS = {"day": "a day", "week": "a week", "month": "a month", "quarter": "a quarter",
                      "year": "a year", "each": "each"}
#: `CalibrationAnswer.Cost` modes: the chain's three, and AMOUNT still taken (read as money).
CHAIN_COST_MODES = ("MONEY", "HOURS", "RATE", "AMOUNT")
CHAIN_MODES = ("MONEY", "HOURS", "RATE")
PRICE_SHAPES = ("AMOUNT_PERIOD", "SHARE", "UPFRONT_THEN", "FREE")
SHARE_BASES = ("COST_BASE", "RECOVERED")
#: `CommercialChain.MONEY_POINTS`: 1-2-5 from a cent to a hundred million -- spec 179 FR-2 re-read: the six points
#: above a million (keel-cloud 122 FR-4) were missing here; no founder low under 250,000 moves a rung.
MONEY_POINTS = tuple(D(x) for x in (
    "0.01", "0.02", "0.05", "0.1", "0.2", "0.5", "1", "2", "5", "10", "20", "50", "100", "250", "500", "1000", "2500",
    "5000", "10000", "25000", "50000", "100000", "250000", "500000", "1000000", "2500000", "5000000", "10000000",
    "25000000", "50000000", "100000000"))
PERCENT_POINTS = tuple(D(x) for x in ("0.01", "0.02", "0.05", "0.1", "0.25", "0.5", "1", "2", "5", "10", "25", "50",
                                      "100"))
UPFRONT = "upfront."
WOULD_NOT_PAY = "would_not_pay"
#: `CommercialChain.CONSUMER_BUDGET` (keel-cloud 124 FR-1a: the engine's, not the spec's first spelling), escape cant_say.
CONSUMER_BUDGET = ("from_spend", "new_money", "could_not")
CONSUMER_BUDGET_ESCAPE = "cant_say"
#: What supports on a budget reading: money already there (keel-cloud 115 judgement call 12).
BUDGET_SUPPORTS = ("from_spend", "existing_line", "charged_to_users", "taken_from_other_spend")  # + keel-cloud 198 FR-5
READINGS = ("compare", "out_of_gain", "from_what_comes_back", "free", "budget")
CHAIN_FIELDS_COST = frozenset({"mode", "low", "high", "rate", "period", "currency", "measure", "base", "unit",
                               "lossPhrase"})
CHAIN_FIELDS_PRICE = frozenset({"shape", "low", "high", "upfrontLow", "upfrontHigh", "thenNothing", "shareBase",
                                "currency", "optional"})  # + keel-cloud 213 FR-1c (contract 59): `optional`
#: The value box's row (keel-cloud 115 FR-2): the registry's one escape, and the chips code adds.
VALUE_BOX_CONTROL = "value_box"
VALUE_BOX_ESCAPE = "dont_know"
VALUE_BOX_CHIPS = ("dont_know", "rather_not_say")
#: A price's amount bounds (the r13 checker's): a share 0.01 to under 100, an amount 0.01 to under 1,000,000.
SHARE_TOP = 100
AMOUNT_TOP = 1_000_000
_SYMBOL = {"GBP": "£", "USD": "$", "EUR": "€"}


def dec(x):
    return None if x is None else D(str(x))


def plain(d) -> str:
    """BigDecimal.stripTrailingZeros().toPlainString()."""
    return format(D(d).normalize(), "f")


def grouped(d) -> str:
    s = D(d).normalize()
    return f"{int(s):,}" if s == s.to_integral_value() else f"{s:,.2f}"


def cnumber(d) -> str:
    """CommercialChain.number: the founder's number as typed, thousands grouped."""
    s = D(d).normalize()
    if s == s.to_integral_value():
        return f"{int(s):,}"
    p = format(s, "f")
    return f"{int(s):,}" + p[p.index("."):]


def cmoney(d, currency) -> str:
    """CostEstimate.amount: the symbol, then PriceLadder.money of the value rounded to cents."""
    d = D(d)
    s = d.normalize()
    rounded = s if s == s.to_integral_value() else d.quantize(D("0.01"), ROUND_HALF_UP)
    return _SYMBOL.get(currency, (currency or "") + " ") + grouped(rounded)


def _range(low, high, lo, hi) -> str:
    return low if lo == hi else f"{low} to {high}"


def the(role: str) -> str:
    """"the {decider}" unless the role already carries an article, a possessive or a capital."""
    r = role.lower()
    if r.startswith(("the ", "a ", "an ", "their ", "your ", "my ")):
        return role
    if len(role) > 1 and role[0].isupper() and not role[1].isupper():
        return role
    return "the " + role


#: keel-cloud 145 FR-2 (`BeliefSentence.ACRONYM`): an all-caps token of two to four letters (CEO, CFO, HR, IT) is an
#: acronym, which takes *the* -- never a person's name.
ACRONYM = re.compile(r"^[A-Z]{2,4}s?$")
_ROLE_LEADS = ("the ", "a ", "an ", "their ", "your ", "my ")


def _lower_first(label: str) -> str:
    """`BeliefSentence.lower`: the first letter lowered unless the second is a capital (an acronym)."""
    return label if len(label) > 1 and label[1].isupper() else label[:1].lower() + label[1:]


def _a_name(role: str) -> bool:
    """`BeliefSentence.name` (keel-cloud 145 FR-2): capitalised, its first word no acronym, its second letter lower."""
    first = role.split()[0] if role.split() else ""
    return len(role) > 1 and role[0].isupper() and not ACRONYM.match(first) and not role[1].isupper()


def the_role(role: str) -> str:
    """keel-cloud 145 FR-2 (`BeliefSentence.theRole`): the role with its *the* -- *the CEO*, *the HR director*, *the
    restaurant owner* -- an article of its own lower-cased (*The CFO* -> *the CFO*), a person's name (every word
    capitalised: *Priya*) kept bare. What the four buyer frames, the labels, the belief and the brief's line use."""
    stripped = str(role or "").strip()
    if stripped.lower().startswith(_ROLE_LEADS):
        return _lower_first(stripped)
    if _a_name(stripped) and all(w[:1].isupper() for w in stripped.split()):
        return stripped
    lowered = _lower_first(stripped)
    return _lower_first(lowered if _a_name(lowered) else "the " + lowered)


def is_money(cost: dict) -> bool:
    return cost.get("mode") in ("MONEY", "AMOUNT")


def measure_of(cost: dict):
    m = cost.get("measure")
    if isinstance(m, str) and m.strip():
        return m.strip()
    return "hours" if cost.get("mode") == "HOURS" else "$" if is_money(cost) else None


def is_percent(cost: dict) -> bool:
    return cost.get("mode") == "RATE" and measure_of(cost) == "%"


def cost_in_chain(cost) -> bool:
    """CalibrationAnswer.Cost.chain: a unit, or a mode only the chain has."""
    return isinstance(cost, dict) and (cost.get("unit") is not None or cost.get("mode") in ("MONEY", "RATE"))


def price_in_chain(price) -> bool:
    return isinstance(price, dict) and price.get("shape") is not None


def figure(cost: dict, lo, hi) -> str:
    if is_money(cost):
        return _range(cmoney(lo, cost.get("currency")), cmoney(hi, cost.get("currency")), lo, hi)
    m = measure_of(cost)
    if m == "%":
        return _range(cnumber(lo) + "%", cnumber(hi) + "%", lo, hi)
    return _range(cnumber(lo), cnumber(hi), lo, hi) + ("" if m is None else " " + m)


def per(unit, period) -> str:
    words = CHAIN_PERIOD_WORDS.get(period, "")
    if not unit or not str(unit).strip():
        return words
    return "per " + unit.strip() + ("" if not words else (", " if period == "each" else " ") + words)


def base_of(cost, occasion):
    b = cost.get("base") if cost else None
    return b.strip() if isinstance(b, str) and b.strip() else (occasion.strip() if occasion else None)


def unit_of(cost, role_word):
    u = cost.get("unit") if cost else None
    return u.strip() if isinstance(u, str) and u.strip() else (role_word.strip() if role_word else None)


def unit_beside(unit, base, period):
    """keel-cloud 199 FR-10 (`CommercialChain.unitBeside`): the founder's unit, or None where the base already names it
    (the unit's word, or its plural or possessive, in the base), so the sentence says it once -- *the cluster's GPU hours
    a month*, never *... per cluster a month*. A unit of two words or more, and a cost *each* time, keep their unit."""
    if not unit or not str(unit).strip() or not base or not str(base).strip() or " " in str(unit).strip() \
            or period == "each":
        return unit
    pattern = r"(?i)\b" + re.escape(str(unit).strip()) + r"(?:'s|s|es)?\b"
    return None if re.search(pattern, str(base)) else unit


def percent_of_base(cost, base) -> bool:
    """keel-cloud 213 FR-2b (`CommercialChain.percentOfBase`): a rate said as a percent of a named base -- the line
    carries one measure, so no *per {unit}* stands beside it (*about 2% of the balance a year*)."""
    return isinstance(cost, dict) and is_percent(cost) and base is not None and bool(str(base).strip())


def typed_unit(cost) -> str | None:
    """keel-cloud 227 FR-3 (`CommercialChain.typedUnit`; spec 141 FR-7): the founder's sentences' unit -- the cost's
    `unit` as typed, else none: no *per* clause, never a guessed noun (the role word `unit_of` stands in with is the
    stranger's, not the founder's belief)."""
    u = cost.get("unit") if isinstance(cost, dict) else None
    return u.strip() if isinstance(u, str) and u.strip() else None


def count_rate(cost) -> bool:
    """keel-cloud 227 FR-2 (`CommercialChain.countRate`): a rate the founder counts in a count word, never a percent."""
    return isinstance(cost, dict) and cost.get("mode") == "RATE" and not is_percent(cost)


def cost_said(cost: dict, occasion, role_word=None) -> str:
    """CommercialChain.costSaid: the phrase the drift clause quotes (the belief phrase). Since keel-cloud 199 FR-10 a
    rate's unit is dropped where its base names it (`unit_beside`). Spec 141 FR-7 (keel-cloud 227 FR-2, FR-3): the unit
    as the founder typed it (`typed_unit`), never the role word -- `role_word` is read no more; a count is a count,
    *about 12 conversations per person a month*, no *of {base}*; a percent of a named base keeps the typed unit beside
    it (213 FR-2b's drop retired: *about 30% to 59% of the reserved GPU hours per cluster a month*)."""
    unit, lo, hi = typed_unit(cost), dec(cost["low"]), dec(cost["high"])
    if count_rate(cost):
        return ("about " + figure(cost, lo, hi) + " " + per(unit, cost["period"])).strip()
    if cost["mode"] == "RATE":
        of = base_of(cost, occasion)
        unit = unit_beside(unit, of, cost["period"])
        return ("about " + figure(cost, lo, hi) + ("" if of is None else " of " + of) + " "
                + per(unit, cost["period"])).strip()
    return (("about " if is_money(cost) else "") + figure(cost, lo, hi) + " " + per(unit, cost["period"])).strip()


def cost_said_before227(cost: dict, occasion, role_word) -> str:
    """`CommercialChain.costSaid` from 213 to 226 (the role word as the unit, a percent of a named base with none, a count
    *of {base}*) -- read only where a test names the frame before 227."""
    unit, lo, hi = unit_of(cost, role_word), dec(cost["low"]), dec(cost["high"])
    if cost["mode"] == "RATE":
        of = base_of(cost, occasion)
        unit = None if percent_of_base(cost, of) else unit_beside(unit, of, cost["period"])
        return "about " + figure(cost, lo, hi) + ("" if of is None else " of " + of) + " " + per(unit, cost["period"])
    return ("about " if is_money(cost) else "") + figure(cost, lo, hi) + " " + per(unit, cost["period"])


# ------------------------------------------------- spec 118 FR-1 (keel-cloud 180 FR-2, 181 FR-4): who pays, in words

def plural_of(role: str) -> str:
    """keel-cloud `PersonaModel.pluralOf`: *payroll manager* -> *payroll managers*, lower-cased; a plural kept."""
    lower = str(role).lower()
    if lower.endswith("s"):
        return lower
    if lower.endswith("y") and not lower.endswith(("ay", "ey", "oy")):
        return lower[:-1] + "ies"
    return lower + "s"


def plural_words(words: str) -> str:
    """keel-cloud `PersonaModel.pluralWords` (spec 123 FR-10): a title's plural with its case kept -- *Contractor
    operations lead* -> *Contractor operations leads*, *CFO* -> *CFOs*, *head of finance* -> *heads of finance*."""
    text = str(words).strip()
    of = text.lower().find(" of ")
    if of > 0:
        return plural_words(text[:of]) + text[of:]
    space = text.rfind(" ")
    head, last = (text[:space + 1], text[space + 1:]) if space >= 0 else ("", text)
    if len(last) > 1 and last == last.upper():
        return head + last + "s"
    lower = last.lower()
    if lower.endswith("s"):
        return head + last
    if lower.endswith("y") and not lower.endswith(("ay", "ey", "oy")):
        return head + last[:-1] + "ies"
    return head + last + "s"


#: `CommercialChain.AT_ORG` (keel-cloud 216 FR-4): the words after *at*, an article first kept apart.
AT_ORG = re.compile(r"(?i)(?<![^\W\d_])at\s+(?:(a|an)\s+|the\s+)?([^\W\d_][\w'-]*(?:,?\s+[^\W\d_][\w'-]*){0,8})")
#: `CommercialChain.QUALIFIER` (216 FR-4): the words that end the organisation's noun and open its qualifier.
ORG_QUALIFIER = frozenset({"in", "that", "who", "whose", "which", "with", "within", "where", "when", "on", "using",
                           "across", "from", "for", "of", "by", "near", "around", "under", "over", "after", "before",
                           "while", "if", "than"})
#: `CommercialChain.NO_ORG` (216 FR-4): the words after *at* that open a time, a place or a measure.
NO_ORG = frozenset({"night", "nights", "home", "work", "least", "most", "once", "peak", "weekends", "weekend", "times",
                    "first", "last", "all", "any", "scale", "risk"})


def organisation(text) -> str | None:
    """`CommercialChain.organisation` (keel-cloud 216 FR-4): the organisation after *at*, in the plural, or None -- the
    qualifier cut off (*in*, *that*, *who*, ...), a comma list kept whole, a singular after *a* / *an* in the plural;
    *at night*, *at least* and the like are no organisation."""
    if text is None or not str(text).strip():
        return None
    for at in AT_ORG.finditer(str(text)):
        kept = []
        for word in at.group(2).split():
            if word.lower().replace(",", "") in ORG_QUALIFIER:
                break
            kept.append(word)
        if not kept or kept[0].lower() in NO_ORG:
            continue
        org = re.sub(r",+$", "", " ".join(kept))
        # a comma that opens a clause, not a list: the words after it carry an -ing first
        org = re.sub(r",\s+[\w'-]+ing\b.*$", "", org)
        return plural_words(org) if at.group(1) is not None else org
    return None


def paying_unit(segment, condition, actor_plural, b2b: bool) -> str | None:
    """`CommercialChain.payingUnit(slots, b2b)` (keel-cloud 216 FR-4; spec 139 FR-2): the unit that pays -- on a B2B
    study the organisation after *at* in the context's segment core, else in its condition (*work at a startup that ...*
    -> *startups*), else in `actor_plural`; where the user pays, `actor_plural`. None where the context names no
    organisation: the caller keeps 213's word, the decider's plural (216 judgement call 4)."""
    if not b2b:
        return str(actor_plural).strip() if actor_plural and str(actor_plural).strip() else None
    for text in (segment, condition, actor_plural):
        org = organisation(text)
        if org is not None:
            return org
    return None


def deciders(decider_words, actor_plural, b2b: bool):
    """keel-cloud 180 `CommercialChain.deciders(deciderWords, slots, b2b)`: who pays in the founder's word -- the
    decider's title (else role) in the plural where someone else decides, else the people's own plural; None with
    neither. The corpus hands it the decider's `title`, else its `role` (`BacktestCorpusTest.theChainsWordsAreTheEngines`)."""
    if b2b and decider_words and str(decider_words).strip():
        return plural_words(str(decider_words))
    return str(actor_plural).strip() if actor_plural and str(actor_plural).strip() else None


def _upper(text: str) -> str:
    return text[:1].upper() + text[1:] if text else text


def _same_words(a, b) -> bool:
    """`CommercialChain.sameWords` (vectors_script's port): case, articles and person aside, the same words. Spec 125
    FR-1 (keel-cloud 195 FR-2): word by word through `spelling.same_word`, the same count of words -- the founder's loss
    line typed *late shipmnts* is the base *late shipments*; a different word is a different phrase."""
    if a is None or b is None:
        return False
    from harness import loss_line as ll                                # noqa: PLC0415 - the harness's grammar
    from instructions import spelling as spelling_mod                  # noqa: PLC0415

    def norm(t):
        t = ll.second_person(t, False).lower()
        t = re.sub(r"\b(the|a|an)\b", "", t)
        return re.sub(r"[^a-z0-9%]+", " ", t).strip()
    x, y = norm(a), norm(b)
    if x == y:
        return True
    xs, ys = x.split(" "), y.split(" ")
    if not x or not y or len(xs) != len(ys):
        return False
    return all(spelling_mod.same_word(p, q) for p, q in zip(xs, ys))


#: keel-cloud 193 FR-1c (`CommercialChain.LACK`): a base that is the lack itself -- *go without*, *lack*, *miss* --
#: drops *on {base}* on an hours cost (nobody spends time on what they go without).
LACK = re.compile(r"(?i)\b(?:go|goes|went|going) without\b|\black(?:s|ing)?\b|\bmiss(?:es|ed|ing)?\b")

#: keel-cloud 193 FR-1b (`CommercialChain.LOSS_VERBS`): the words a loss phrase opens with when it is a verb phrase the
#: base can carry as its predicate (*carry a dimension error*) -- finite verbs and the auxiliaries only; a noun-led
#: phrase or a participle (*billed as declared*) keeps the colon.
LOSS_VERBS = frozenset({
    "are", "is", "were", "was", "have", "has", "had", "carry", "carries", "get", "gets", "go", "goes", "come", "comes",
    "fail", "fails", "miss", "misses", "need", "needs", "arrive", "arrives", "lack", "lacks", "lose", "loses", "slip",
    "slips", "sit", "sits", "stay", "stays", "end", "wait", "waits", "bounce", "bounces", "never", "can", "cannot",
    "could", "will", "would", "must", "do", "does", "did", "don't", "doesn't", "didn't", "leave", "take", "contain",
    "contains", "include", "includes", "require", "requires", "ship", "cross", "pass", "reach", "sell", "bring", "hold",
    "hit"})

#: keel-cloud `CommercialChain.BASE_ENDS`: the words that end the head of the people's plural (*officers* of *patrol
#: officers at small and mid-sized police departments*).
BASE_ENDS = frozenset({
    "they", "that", "which", "who", "whom", "of", "for", "in", "on", "at", "to", "from", "with", "by", "due", "when",
    "where", "while", "after", "before", "per", "across", "into", "over", "under", "about", "through", "during"})


def loss_predicate(loss) -> bool:
    """keel-cloud 193 FR-1b (`CommercialChain.lossPredicate`): whether the (lowered) loss phrase opens with a verb, so
    the base can carry it as its predicate."""
    if not loss or not str(loss).strip():
        return False
    first = re.sub(r"[^a-z']", "", str(loss).strip().split()[0].lower().replace("\u2019", "'"))
    return first in LOSS_VERBS


def own_noun(unit, actor, actor_plural) -> bool:
    """keel-cloud 193 FR-1a (`CommercialChain.ownNoun`): whether the cost's unit is the subject's own noun -- the actor's
    head word (*officer* of *patrol officer*), or the head of the people's plural (*officers* of *patrol officers at
    small and mid-sized police departments*), singular or plural -- so *per officer* beside patrol officers says the
    people twice."""
    if not unit or not str(unit).strip():
        return False
    u = str(unit).strip().lower()
    a = str(actor or "").strip().lower()
    if a and (a == u or a.endswith(" " + u)):
        return True
    head = None
    for word in re.split(r"[\s,;:]+", str(actor_plural or "").strip().lower()):
        w = re.sub(r"[^a-z-]", "", word)
        if not w:
            continue
        if w in BASE_ENDS:
            break
        head = w
    return head is not None and " " not in u and (head == u or head == plural_of(u))


def extra_hours(cost: dict, lo, hi) -> str:
    """`CommercialChain.extraHours` (keel-cloud 295 FR-10): the hours figure as the extra -- *4 to 10 extra hours*,
    *30 extra hours*; a figure not in hours as it is."""
    said = figure(cost, lo, hi)
    return said[:-len(" hours")] + " extra hours" if said.endswith(" hours") else said


#: keel-cloud 295 FR-10 (`CommercialChain.DEALING_WITH_THIS_ISSUE` / `ON_THIS_ISSUE`): the belief's words for an hours
#: or a money cost with no typed base -- never the occasion.
DEALING_WITH_THIS_ISSUE = "dealing with this issue"
ON_THIS_ISSUE = "on this issue"


def cost_belief(cost: dict, occasion, role_word, deciders_words=None, b2b: bool = True, *, actor=None,
                actor_plural=None, paying=None) -> str:
    """keel-cloud 180 FR-2 (`CommercialChain.costBelief(cost, slots, roleWord, deciders, b2b)`, corpus revision 20):
    the belief names who pays in the founder's word, never *the payer*; *They* with no word; no unit where the user
    pays (`b2b` False); a period of *each* closes its own clause, so the base goes before it.

    Spec 123 FR-1 (keel-cloud 193 FR-1, revision 22 amended in place): **hours** are spent by the context's
    `actor_plural` (capitalised; *They* with none), the *per {unit}* dropped where the unit is their own noun
    (`own_noun`), and a base that is the lack itself (`LACK`) drops *on {base}*; **a rate with a loss phrase** is said
    of its base, by nobody -- *About {figure} of {base} {per} {loss}.* where the loss opens with a verb
    (`loss_predicate`), else *About {figure} of {base} {per}: {loss}.*. Spec 141 FR-7 (keel-cloud 227 FR-2, FR-3): a
    count is a count -- *... already lose about {n} {measure} per {unit} {period}: {loss}.* (no *of {base}*, never a
    %); the unit is the founder's (`typed_unit`), kept beside a percent of a named base and where the user pays,
    dropped where it is the people's own noun when they are the subject.

    **Spec 179 FR-1 (keel-cloud 295 FR-10; spec 216's call reversed):** the people doing the task (`actor_plural`)
    bear the cost on every path -- money and a share with no loss line too, never the paying organisation (`paying`
    and `deciders_words` are kept for the callers and no longer read) -- and the cost is the EXTRA the issue causes:
    hours *{Actors} already spend 4 to 10 extra hours per company a week dealing with this issue.* (`extra_hours`),
    money *{Actors} already spend an extra $500 to $900 per site a month on this issue.*; with no typed base the
    belief says *dealing with this issue* / *on this issue*, never the occasion (the typed base still goes in as
    today: *... 30 to 60 extra hours per site a month on the daily log*); a share unchanged."""
    actors = "They" if not actor_plural or not str(actor_plural).strip() else _upper(str(actor_plural).strip())
    of = base_of(cost, occasion)
    # keel-cloud 199 FR-10: the base said once -- no *per cluster* after *the cluster's GPU hours*; keel-cloud 227
    # FR-3: the unit as the founder typed it, the people's own noun no unit where they are the subject
    unit = unit_beside(typed_unit(cost), of, cost["period"])
    people_unit = None if own_noun(unit, actor, actor_plural) else unit
    lo, hi = dec(cost["low"]), dec(cost["high"])
    words = per(unit if b2b else people_unit, cost["period"])
    tail = "" if not words else " " + words
    if cost["mode"] == "RATE":
        loss_text = cost.get("lossPhrase")
        loss = None
        if loss_text and str(loss_text).strip() and not _same_words(loss_text, of):
            loss = str(loss_text).strip()
            while loss.endswith("."):
                loss = loss[:-1].strip()
            loss = _lower_first(loss)
        if count_rate(cost):
            # keel-cloud 227 FR-2: a count is a count -- the people lose the count itself, per the founder's unit, no
            # *of {base}* and never a %; the loss line after a colon
            count_unit = typed_unit(cost)
            count_per = per(count_unit if b2b or not own_noun(count_unit, actor, actor_plural) else None,
                            cost["period"])
            return (actors + " already lose about " + figure(cost, lo, hi)
                    + ("" if not count_per else " " + count_per) + ("" if loss is None else ": " + loss) + ".")
        said = "about " + figure(cost, lo, hi) + ("" if of is None else " of " + of) + tail
        if loss is None:
            # keel-cloud 295 FR-10 (216's call reversed): the people doing the task lose the share, on every study
            return actors + " already lose " + said + "."
        return _upper(said) + (" " + loss if loss_predicate(loss) else ": " + loss) + "."
    each = cost.get("period") == "each"
    # keel-cloud 295 FR-10: the base the founder typed, else the issue itself -- never the occasion
    typed_base = None if not isinstance(cost.get("base"), str) or not cost["base"].strip() else cost["base"].strip()
    if cost["mode"] == "HOURS":
        hours_words = per(people_unit, cost["period"])
        hours_tail = "" if not hours_words else " " + hours_words
        on = " " + DEALING_WITH_THIS_ISSUE if typed_base is None else "" if LACK.search(typed_base) \
            else " on " + typed_base
        return actors + " already spend " + extra_hours(cost, lo, hi) + (on + hours_tail if each else hours_tail + on) \
            + "."
    on = " " + ON_THIS_ISSUE if typed_base is None else " on " + typed_base
    spent = on + tail if each else tail + on
    return actors + " already spend an extra " + figure(cost, lo, hi) + spent + "."


def price_figure(price: dict, lo, hi) -> str:
    if price.get("shape") == "SHARE":
        return _range(cnumber(lo) + "%", cnumber(hi) + "%", lo, hi)
    return _range(cmoney(lo, price.get("currency")), cmoney(hi, price.get("currency")), lo, hi)


def recovered(price: dict) -> bool:
    return price.get("shape") == "SHARE" and price.get("shareBase") == "RECOVERED"


def once(price: dict) -> bool:
    return price.get("shape") == "UPFRONT_THEN" and price.get("thenNothing") is True


def two_steps(price: dict) -> bool:
    """Up front, then a plan: two ladders, a pick `[<one-off>, <plan>]` (115 judgement call 8)."""
    return price.get("shape") == "UPFRONT_THEN" and not once(price)


def optional_plan(price) -> bool:
    """keel-cloud 213 FR-1c (`CalibrationAnswer.Price.optionalPlan`): up front, then a plan the person may leave out."""
    return isinstance(price, dict) and two_steps(price) and price.get("optional") is True


def price_said(price: dict, cost, occasion, role_word):
    """CommercialChain.priceSaid (the period is the cost's). keel-cloud 213 FR-1: every term the founder typed, none
    added -- the plan's range whole (*€3,000 up front, then €1,000 to €1,500 per hotel a month*), an optional plan said
    optional (*$599 up front, then an optional $20 a month plan*); FR-2b: a share of the cost's named base says one
    measure (*0.25% of the balance a year*), a share of what it gets back keeps its unit."""
    unit, period = unit_of(cost, role_word), (cost or {}).get("period")
    shape = price.get("shape")
    if shape == "FREE":
        return None
    if shape == "SHARE":
        of = "of what it gets back, only when it does" if recovered(price) else (
            "" if base_of(cost, occasion) is None else "of " + base_of(cost, occasion))
        named = bool(of) and not recovered(price)
        return (price_figure(price, dec(price["low"]), dec(price["high"]))
                + ("" if not of else " " + of + ("," if recovered(price) else "")) + " "
                + per(None if named else unit, period)).strip()
    if shape == "UPFRONT_THEN":
        up = price_figure(price, dec(price["upfrontLow"]), dec(price["upfrontHigh"])) + " up front"
        if once(price):
            return up + ", then nothing"
        plan = price_figure(price, dec(price["low"]), dec(price["high"])) + " " + per(unit, period)
        return up + ", then an optional " + plan + " plan" if optional_plan(price) else up + ", then " + plan
    return price_figure(price, dec(price["low"]), dec(price["high"])) + " " + per(unit, period)


def free_line(actor_plural, decider) -> str:
    return "Free to " + (actor_plural.strip() if actor_plural else "them") + "; paid by " + (
        the(decider) if decider else "someone else")


def price_belief(price: dict, cost, actor_plural, occasion, role_word, decider, deciders_words=None, name=None,
                 b2b: bool = True) -> str:
    """keel-cloud 180 FR-2 (`CommercialChain.priceBelief(..., deciders, name, b2b)`): *{Deciders} would think {name}
    worth {price}.*; a share *{Deciders} would think a fee of {share} fair for {name}.*; the idea *it* with no name, no
    unit where the user pays; free to them as before (*Free to {actor plural}; paid by {the decider}.*)."""
    if price.get("shape") == "FREE":
        return free_line(actor_plural, decider) + "."
    who = "They" if not deciders_words or not str(deciders_words).strip() else _upper(str(deciders_words).strip())
    idea = "it" if not name or not str(name).strip() else str(name).strip()
    read = cost if b2b else _without_unit(cost)
    said = price_said(price, read, occasion, role_word if b2b else None)
    if price.get("shape") == "SHARE":
        return f"{who} would think a fee of {said} fair for {idea}."
    return f"{who} would think {idea} worth {said}."


def _without_unit(cost):
    """`CommercialChain.withoutUnit`: the cost with no unit (the person who pays is no unit)."""
    return None if cost is None else {**cost, "unit": None}


def reading(cost, price):
    """CommercialChain.reading (115 FR-6): compare, out_of_gain, from_what_comes_back, free or budget."""
    if price is None:
        return None
    if price.get("shape") == "FREE":
        return "free"
    if recovered(price):
        return "from_what_comes_back"
    if cost is None:
        return "budget"
    if price.get("shape") == "SHARE":
        return "out_of_gain" if is_percent(cost) else "budget"
    plan_amount = price.get("shape") != "UPFRONT_THEN" or not once(price)
    return "compare" if is_money(cost) and plan_amount else "budget"


def derive(cost, price) -> dict:
    """CommercialChain.derive: the reading as the band; the ratio only where the founder's own numbers compare."""
    read = reading(cost, price)
    lo = hi = None
    if read in ("compare", "out_of_gain") and dec(cost["low"]) > 0 and price.get("low") is not None:
        lo = int((dec(price["low"]) * 100 / dec(cost["high"])).quantize(D(1), ROUND_HALF_UP))
        hi = int((dec(price["high"]) * 100 / dec(cost["low"])).quantize(D(1), ROUND_HALF_UP))
    return {"ratio_low": lo, "ratio_high": hi, "band": read}


def ability_belief(derived: dict, actor_plural, decider, price=None, cost=None, occasion=None, role_word=None,
                   deciders_words=None, b2b: bool = True) -> str:
    """keel-cloud 181 FR-4 (`CommercialChain.abilityBelief(derived, price, cost, slots, roleWord, deciderRole, deciders,
    b2b)`, corpus revision 20): one sentence per reading over the people who would pay the founder's price, in the
    founder's word for them -- BUDGET *{Deciders} who would pay {price} could find the money for it.* (where the user
    pays *... could find it in money they already spend on this.*); OUT_OF_GAIN *{Deciders} who would pay the {share} fee
    lose at least that much {of base} today, so it is paid out of the gain.*; COMPARE *{Deciders} who would pay {price}
    already lose at least that much to the problem.*; FROM_WHAT_COMES_BACK *... lose something to the problem today, so
    it is paid only from what comes back.*; FREE the founder's own line. Never *Your price is read ...* (spec 141's
    frame), never the ratio. *Those* with no word; *Of {them}, those* where the word carries its own relative clause."""
    band = derived.get("band")
    if band == "free":
        return free_line(actor_plural, decider) + "."
    if not deciders_words or not str(deciders_words).strip():
        who = "Those"
    elif re.search(r"(?i)\b(who|whose|that|which)\b", str(deciders_words)):
        who = "Of " + str(deciders_words).strip() + ", those"
    else:
        who = _upper(str(deciders_words).strip())
    read = cost if b2b else _without_unit(cost)
    if price is None or price.get("shape") == "FREE":
        said = "your price"
    else:
        said = re.sub(r",? (each|then nothing)$", "", price_said(price, read, occasion, role_word if b2b else None),
                      count=1)
    fee = "your fee" if price is None or price.get("shape") != "SHARE" else \
        "the " + price_figure(price, dec(price["low"]), dec(price["high"])) + " fee"
    if band == "out_of_gain":
        of = "" if price is None else _share_of(price, cost, occasion)
        return f"{who} who would pay {fee} lose at least that much" + ("" if not of else " " + of) + \
            " today, so it is paid out of the gain."
    if band == "compare":
        return f"{who} who would pay {said} already lose at least that much to the problem."
    if band == "from_what_comes_back":
        return f"{who} who would pay {fee if price is not None and price.get('shape') == 'SHARE' else said} lose " \
               "something to the problem today, so it is paid only from what comes back."
    return f"{who} who would pay {said} could find the money for it." if b2b else \
        f"{who} who would pay {said} could find it in money they already spend on this."


def _share_of(price: dict, cost, occasion) -> str:
    """`CommercialChain.shareOf`: *of the balance*, or *of what it gets back, only when it does*."""
    if recovered(price):
        return "of what it gets back, only when it does"
    base = base_of(cost, occasion)
    return "" if base is None else "of " + base


def ability_phrase(derived: dict, actor_plural, decider, price=None, cost=None, occasion=None, role_word=None) -> str:
    """keel-cloud 181 FR-4 (`CommercialChain.phrase` on Ability to pay): the belief lowered, its full stop gone -- over
    the decider's ROLE in the plural (`deciders(deciderRole, slots, deciderRole != null)`), not the title the sentence
    reads: Fresco's sentence says *Contractor operations leads*, its phrase *contractors*."""
    b2b = decider is not None
    s = ability_belief(derived, actor_plural, decider, price, cost, occasion, role_word,
                       deciders(decider, actor_plural, b2b), b2b)
    s = s[:-1] if s.endswith(".") else s
    return _lower_first(s)


#: keel-cloud 181 FR-2 (`CommercialChain.POINTS_BACK`): Ability to pay's stored and spoken question on a chain study
#: with a price -- asked only of a Price answer at or above the founder's price (`InterviewItem.askedAfter`).
POINTS_BACK = "Think of the price you just gave. If you went ahead at that, where would the money come from?"
#: keel-cloud 181 FR-2 (T007): its escape on every link, *I can't say* (the decision-maker's *I can't recall one* gone).
POINTS_BACK_ESCAPE = "cant_say"


def asks_back(price) -> bool:
    """Whether Ability to pay points back to the price (`CommercialChain.pointsBack`): a chain price, not free."""
    return price_in_chain(price) and price.get("shape") != "FREE"


def at_or_above(code, low) -> bool:
    """`CommercialChain.atOrAbove`: a band (or *over*) whose low edge is at or above the founder's low on its step."""
    floor = floor_of(code)
    return floor is not None and low is not None and floor >= dec(low) and not str(code).endswith(WOULD_NOT_PAY)


def reached(price: dict, pick, cost=None) -> bool:
    """keel-cloud 181 FR-1 (`Compare.reach` is REACHED): a person's Price pick at or above the founder's price -- spec
    179 FR-2 (keel-cloud 296 FR-2b): read against the one amortized fee's floor (`fee_floor`); a two-pick answer (a
    study locked before 296) as spec 128 read it -- the one-off's against its own low and the plan's against the
    price's; any other answer (a lower band, *would not pay*, the escape, none) is not reached, and the interview
    never asks them Ability to pay (`askedAfter`)."""
    if not isinstance(price, dict) or pick is None or isinstance(pick, dict):
        return False
    if isinstance(pick, list) and len(pick) == 2 and two_steps(price):
        return at_or_above(pick[0], price.get("upfrontLow")) and at_or_above(pick[1], price.get("low"))
    if isinstance(pick, list):
        pick = pick[0] if len(pick) == 1 else None
    if not isinstance(pick, str):
        return False
    if pick.startswith(UPFRONT) or pick.endswith(WOULD_NOT_PAY):
        # the closed up-front of a lock before 296 (spec 128 FR-21), or a refusal: never reached
        return False
    return fee_at_or_above(amortized(price, cost), pick)


def _with_founder(low, percent: bool) -> list:
    points = list(PERCENT_POINTS if percent else MONEY_POINTS)
    if any(p == low for p in points):
        return points
    nearest, best = 0, float("inf")
    for i, p in enumerate(points):
        r = abs(math.log(float(p) / float(low)))
        if r < best:
            best, nearest = r, i
    points[nearest] = D(low).normalize()
    return points


def bands(low, percent: bool, prefix: str = "") -> list:
    """CommercialChain.bands: the six rungs around the founder's low, as `(code, low edge, high edge)` -- 1-2-5 points,
    the point nearest the founder's low giving way to it (115 judgement call 6), then `would_not_pay`."""
    low = D(str(low))
    points = _with_founder(low, percent)
    f = max(i for i, p in enumerate(points) if p == low)
    k = max(0, min(f - 1, len(points) - 4))
    out = [(f"{prefix}under_{plain(points[k])}", None, points[k])]
    for i in range(k, k + 3):
        out.append((f"{prefix}band_{plain(points[i])}_{plain(points[i + 1])}", points[i], points[i + 1]))
    out.append((f"{prefix}over_{plain(points[k + 3])}", points[k + 3], None))
    out.append((f"{prefix}{WOULD_NOT_PAY}", None, None))
    return out


def recorded_codes(price: dict) -> list:
    """The ladder codes a chain price was served with until keel-cloud 296 -- one ladder, or on UPFRONT_THEN the
    thing's six (`upfront.`) then the plan's six; FREE none. The corpus (revision 25) still records an up-front-then
    person's pick as `[<one-off code>, <plan code>]` of these two ladders (spec 179 judgement call), and a study
    locked before 296 serves them."""
    shape = price.get("shape")
    if shape == "FREE":
        return []
    if shape == "UPFRONT_THEN":
        thing = [c for c, _, _ in bands(price["upfrontLow"], False, UPFRONT)]
        return thing if once(price) else thing + [c for c, _, _ in bands(price["low"], False)]
    return [c for c, _, _ in bands(price["low"], shape == "SHARE")]


def codes(price: dict, cost=None) -> list:
    """The ladder codes a chain price is served with -- spec 179 FR-2 (keel-cloud 296 FR-2): ONE ladder on every
    shape, the one amortized fee's (`fee_bands`: the ladder's own points around a spread figure, the founder's low an
    edge elsewhere); FREE asks no price item (none). `cost` gives an up-front-then price its plan's period; without
    it a plan is read over a month. The two ladders of a lock before 296 are `recorded_codes`."""
    if price.get("shape") == "FREE":
        return []
    return [c for c, _, _ in fee_bands(amortized(price, cost))]


def floor_of(code):
    """CommercialChain.floorOf: 0 for under, the low for a band or over, else None (the prefix dropped)."""
    c = str(code)
    c = c[len(UPFRONT):] if c.startswith(UPFRONT) else c
    p = c.split("_")
    return D(0) if p[0] == "under" else dec(p[1]) if p[0] in ("band", "over") and len(p) > 1 else None


def words_fault(field: str, text, required: bool, most: int):
    """VectorCalibration.requireWords: present where required, 1 to `most` words, no digits (lossPhrase may), 120 chars."""
    if not isinstance(text, str) or not text.strip():
        return f"needs its {field} in the founder's own words" if required else None
    count = len(text.split())
    if count > most:
        return f"takes its {field} in at most {most} words; '{text}' has {count}"
    if field != "lossPhrase" and re.search(r"\d", text):
        return f"takes its {field} in words with no digits ('{text}')"
    if len(text.strip()) > 120:
        return f"takes its {field} in at most 120 characters"
    return None


def equation_words(cost: dict, occasion=None, role_word=None) -> str:
    """keel-web 094's equation read back, as keel-cloud words it: the phrase the cost's belief carries (`costSaid`) --
    what the harness holds the founder's drawn equation line against."""
    return cost_said(cost, occasion, role_word)


def locked_words(cost: dict, occasion=None, role_word=None, b2b: bool = True) -> dict:
    """The price's locked words (`CalibrationQuestion.price.locked`, keel-cloud 115 FR-3): the cost's base, unit and
    period -- `CommercialChain.baseOf` / `unitOf` -- which every chain price takes and never sends. keel-cloud 213 FR-1b
    (`VectorsController.priceSpec`): no unit where the user pays (`b2b` False, the persona's)."""
    return {"base": base_of(cost, occasion), "unit": unit_of(cost, role_word) if b2b else None,
            "period": cost.get("period")}


def locked_drawn(locked: dict | None, share: bool) -> str:
    """keel-web 173 FR-2c (`lockedWords`): the words after the price's box as the page draws the served `locked` --
    *per site · a month*, a share of a named base *of the balance · a year* (no *per {unit}* beside it), no unit where
    `locked.unit` is null (the user pays)."""
    if not locked:
        return ""
    parts = []
    base = str(locked.get("base") or "").strip()
    of_base = share and bool(base)
    if of_base:
        parts.append("of " + base)
    unit = str(locked.get("unit") or "").strip()
    if unit and not of_base:
        parts.append("per " + unit)
    if locked.get("period"):
        parts.append(CHAIN_PERIOD_WORDS.get(locked["period"], locked["period"]))
    return " · ".join(parts)


def equation_per_drawn(cost: dict, occasion=None) -> str:
    """keel-web 173 FR-3 (`ChainCost`'s `chain-per`) as keel-cloud 227 FR-3 owes it (`CostDto.unit`'s description; spec
    141 FR-7): the equation's words after the boxes -- *· per site · a month*, and beside a percent of a named base too
    (*· per cluster · a month*: 213 FR-2b's drop retired). keel-web 178 draws it; a web before draws
    `equation_per_drawn_173`, and the walk bans neither (`corpus_scenario.chain_words_owed`)."""
    period = CHAIN_PERIOD_WORDS.get(cost.get("period"), "")
    return f"· per {str(cost.get('unit') or '').strip()} · {period}"


def equation_per_drawn_173(cost: dict, occasion=None) -> str:
    """keel-web 173 FR-3 to 177: on a rate said as a percent of a named base the period alone (*· a year*)."""
    period = CHAIN_PERIOD_WORDS.get(cost.get("period"), "")
    if percent_of_base(cost, base_of(cost, occasion)):
        return "· " + period
    return equation_per_drawn(cost, occasion)


# -------------------------------------------- spec 179 FR-2: keel-cloud 296, one fee if it fixed this issue

#: `CommercialChain.PERSON_UNITS` (keel-cloud 295 FR-2): a unit that is the person answering, never said to them --
#: on the price stem's own link (296: `stemUnit`) and the sacrifice question on both.
PERSON_UNITS = frozenset(("person", "people", "user", "users", "individual", "individuals", "employee", "employees",
                          "respondent", "respondents", "you", "yourself", "member", "members"))
#: `CommercialChain.BUYER_UNITS` (keel-cloud 185 FR-3): the units that name the buyer alone, so a stem says none.
BUYER_UNITS = frozenset(("company", "business", "organisation", "organization", "firm", "enterprise", "buyer"))
#: `CommercialChain.FEE_PERIODS` (keel-cloud 198 FR-2): a fee's period as the stem's opening says it.
FEE_PERIODS = {"day": "daily", "week": "weekly", "month": "monthly", "quarter": "quarterly", "year": "yearly"}
#: `AmortizedPrice.PERIODS_A_YEAR` (keel-cloud 296 FR-2): how many of a period a year holds, the divisor a one-off
#: is spread by.
PERIODS_A_YEAR = {"day": 365, "week": 52, "month": 12, "quarter": 4, "year": 1}
#: `CommercialChain.LEANING_WORDS` (keel-cloud 198 FR-2, FR-11): no price stem says one (the lock guard's S14).
LEANING_WORDS = ("small", "only", "just", "tiny", "cheap")
#: `PriceLadder.WOULD_NOT_PAY_LABEL`, and keel-cloud 129 FR-5's on a fee (a share's ladder).
WOULD_NOT_PAY_LABEL = "I wouldn't pay for this"
WOULD_NOT_PAY_FEE_LABEL = "I wouldn't pay a fee"
#: `AmortizedPrice.Kind`.
FIXED, SHARE, SPREAD_PLAN, SPREAD_ONCE, ONE_OFF, FREE = "FIXED", "SHARE", "SPREAD_PLAN", "SPREAD_ONCE", "ONE_OFF", "FREE"
#: `CommercialChain.Step`: the step a brief line or a suffix is said for (UPFRONT and PLAN on a lock before 296).
STEP_ONE, STEP_UPFRONT, STEP_PLAN = "ONE", "UPFRONT", "PLAN"
STEM_MAX_WORDS = 20


def person_unit(unit) -> bool:
    """`CommercialChain.personUnit` (keel-cloud 295 FR-2): whether a unit names the person answering."""
    for word in re.split(r"[^a-z'-]+", str(unit or "").lower()):
        if re.sub(r"'s$", "", word) in PERSON_UNITS:
            return True
    return False


def leaning_word(stem) -> str | None:
    """`CommercialChain.leaningWord` (keel-cloud 198 FR-2): the first word of `LEANING_WORDS` a stem says, or None."""
    for word in re.split(r"[^a-z']+", str(stem or "").lower()):
        if word in LEANING_WORDS:
            return word
    return None


def served_unit(unit) -> str | None:
    """`CommercialChain.servedUnit` (keel-cloud 185 FR-3): the unit a stem names, or None where it is only the buyer."""
    if not unit or not str(unit).strip():
        return None
    return None if str(unit).strip().lower() in BUYER_UNITS else str(unit).strip()


def stem_unit(cost, role_word, team: bool) -> str | None:
    """`CommercialChain.stemUnit` (keel-cloud 296 FR-1): the unit a price stem names -- the founder's unit as entered
    (`unit_of`), on both links, dropped where it names the buyer itself (`served_unit`) or, on the person's own link
    (`team` False), the person answering (`person_unit`)."""
    unit = served_unit(unit_of(cost, role_word))
    if unit is not None and not team and person_unit(unit):
        return None
    return unit


def _spread(amount, divisor: int):
    return D(0) if amount is None else (dec(amount) / D(divisor)).quantize(D("0.01"), ROUND_HALF_UP)


def _plain_dec(value):
    """A figure with no exponent and no more than two decimals (`AmortizedPrice.plain`)."""
    if value is None:
        return None
    s = D(value).normalize()
    return s.quantize(D(1)) if s == s.to_integral_value() else s


def amortized(price: dict | None, cost: dict | None = None) -> dict | None:
    """`AmortizedPrice.of(price, cost)` (keel-cloud 296 FR-2, FR-3): every shape the founder can price, read as ONE
    fee over ONE period -- `{kind, period, low, high, asked, price, cost}`; None with no price. On the founder's lows:
    FIXED (an amount a period, and a price stated before the chain) the low as entered, its period (the price's, else
    the cost's); SHARE one fee already, as entered; SPREAD_PLAN the up-front low over a year (the plan's periods in a
    year) plus the plan's low, over the plan's period ($1,000 then $100 a month is $183.33 a month; two decimals
    HALF_UP); SPREAD_ONCE the one-off over 12 as a monthly fee ($599 once is $49.92 a month); ONE_OFF (a fee each time
    cannot be spread over a year: the one price asked once, the plan not asked -- 296's judgement call 2); FREE nothing
    asked. `asked` is the price the stem and the ladder are built from."""
    if not isinstance(price, dict):
        return None
    period = price.get("period") if price.get("period") else (cost or {}).get("period")
    shape = price.get("shape")
    out = {"price": price, "cost": cost}
    if shape == "FREE":
        return {**out, "kind": FREE, "period": None, "low": None, "high": None, "asked": None}
    if shape == "SHARE":
        return {**out, "kind": SHARE, "period": period, "low": dec(price.get("low")), "high": dec(price.get("high")),
                "asked": price}
    if shape != "UPFRONT_THEN":
        return {**out, "kind": FIXED, "period": period, "low": dec(price.get("low")), "high": dec(price.get("high")),
                "asked": price}
    up_low, up_high = price.get("upfrontLow"), price.get("upfrontHigh")
    if once(price):
        low = _spread(up_low, 12)
        high = _spread(up_low if up_high is None else up_high, 12)
        return {**out, "kind": SPREAD_ONCE, "period": "month", "low": low, "high": high,
                "asked": {"shape": "AMOUNT_PERIOD", "low": low, "high": high, "period": "month",
                          "currency": price.get("currency")}}
    plan_period = period or "month"
    divisor = PERIODS_A_YEAR.get(plan_period)
    if divisor is None:
        # a fee each time: no count of times in a year to spread the one price over -- the one price, once
        asked = {"shape": "UPFRONT_THEN", "upfrontLow": up_low, "upfrontHigh": up_high, "thenNothing": True,
                 "period": plan_period, "currency": price.get("currency")}
        return {**out, "kind": ONE_OFF, "period": plan_period, "low": dec(up_low), "high": dec(up_high), "asked": asked}
    low = _plain_dec(_spread(up_low, divisor) + dec(price.get("low")))
    high = _plain_dec(_spread(up_low if up_high is None else up_high, divisor)
                      + dec(price.get("low") if price.get("high") is None else price.get("high")))
    return {**out, "kind": SPREAD_PLAN, "period": plan_period, "low": low, "high": high,
            "asked": {"shape": "AMOUNT_PERIOD", "low": low, "high": high, "period": plan_period,
                      "currency": price.get("currency")}}


def fee_spread(fee: dict) -> bool:
    """`AmortizedPrice.spread`: whether the figure is code's (spread over a year), never a rung edge."""
    return fee["kind"] in (SPREAD_PLAN, SPREAD_ONCE)


def fee_top(fee: dict):
    """`AmortizedPrice.top`: the founder's top as one fee; the figure where one number filled both."""
    return fee["low"] if fee["high"] is None else fee["high"]


def ladder_index(figure) -> int:
    f = 0
    for i in range(len(MONEY_POINTS) - 1):
        if figure is not None and dec(figure) >= MONEY_POINTS[i]:
            f = i
    return f


def ladder_floor(figure):
    """`CommercialChain.ladderFloor` (keel-cloud 296 FR-2): the money ladder's point at or below a figure -- the
    floor of the band that holds it."""
    return MONEY_POINTS[ladder_index(figure)]


def ladder_bands(figure, prefix: str = "") -> list:
    """`CommercialChain.ladderBands` (keel-cloud 296 FR-2): the six rungs around a figure that is code's, never shown
    -- the money ladder's own points, no point giving way to the figure; the band holding it the middle one, its
    floor `ladder_floor`; a figure under the first point sits in the lowest band, one past the last in the highest."""
    points = list(MONEY_POINTS)
    f = ladder_index(figure)
    k = max(0, min(f - 1, len(points) - 4))
    out = [(f"{prefix}under_{plain(points[k])}", None, points[k])]
    for i in range(k, k + 3):
        out.append((f"{prefix}band_{plain(points[i])}_{plain(points[i + 1])}", points[i], points[i + 1]))
    out.append((f"{prefix}over_{plain(points[k + 3])}", points[k + 3], None))
    out.append((f"{prefix}{WOULD_NOT_PAY}", None, None))
    return out


def before_the_chain(price) -> bool:
    """A price stated before the chain (spec 073's shape: no `shape`, its own period): spec 073's ladder and floor."""
    return isinstance(price, dict) and price.get("shape") is None


def fee_floor(fee: dict | None):
    """`AmortizedPrice.floor` (keel-cloud 296 FR-2b): the rung edge every answer is read against -- the ladder point
    at or below a spread figure (its band's floor), the founder's low itself on every other chain shape; on a price
    before the chain the founder's band's floor on spec 073's ladder (`PriceLadder.inside`, as today); None on free."""
    if fee is None or fee["low"] is None:
        return None
    if before_the_chain(fee["price"]):
        from . import corpus as corpus_mod                               # noqa: PLC0415
        return dec(corpus_mod.price_floor(float(fee["low"])))
    return ladder_floor(fee["low"]) if fee_spread(fee) else fee["low"]


def fee_bands(fee: dict | None, prefix: str = "") -> list:
    """`AmortizedPrice.bands` (keel-cloud 296 FR-2): the six rungs around the figure -- a spread figure's the
    ladder's own points (`ladder_bands`), every other chain shape spec 115's (`bands`: the low an edge); a price before
    the chain spec 073's ladder as today (`corpus.price_ladder_codes`)."""
    if fee is None or fee["kind"] == FREE:
        return []
    if before_the_chain(fee["price"]):
        from . import corpus as corpus_mod                               # noqa: PLC0415
        out = []
        for code in corpus_mod.price_ladder_codes(float(fee["low"])):
            parts = code.split("_")
            if parts[0] == "under":
                out.append((prefix + code, None, dec(parts[1])))
            elif parts[0] == "band":
                out.append((prefix + code, dec(parts[1]), dec(parts[2])))
            elif parts[0] == "over":
                out.append((prefix + code, dec(parts[1]), None))
            else:
                out.append((prefix + code, None, None))
        return out
    if fee_spread(fee):
        return ladder_bands(fee["low"], prefix)
    return bands(fee["low"], fee["kind"] == SHARE, prefix)


def fee_at_or_above(fee: dict | None, code) -> bool:
    """`AmortizedPrice.atOrAbove` (FR-2b): a pick at the figure or more -- its lower edge at `fee_floor` or above."""
    edge, at = floor_of(code), fee_floor(fee)
    return edge is not None and at is not None and edge >= at and not str(code).endswith(WOULD_NOT_PAY)


def fee_beyond(fee: dict | None, code) -> bool:
    """`AmortizedPrice.beyond`: a pick above the founder's top -- the supporting side beyond the range."""
    edge = floor_of(code)
    return fee is not None and edge is not None and fee_top(fee) is not None and edge > fee_top(fee)


def served_as_before(fee: dict | None, served_codes) -> bool:
    """`AmortizedPrice.servedAsBefore`: whether the rungs served (a stored item's) are not this fee's -- a study locked
    before 296 on an up-front-then price (two ladders, or one around the one-off): read as served, never re-read."""
    if fee is None or fee["price"].get("shape") != "UPFRONT_THEN" or not served_codes:
        return False
    return set(served_codes) != {c for c, _, _ in fee_bands(fee)}


def band_label(band: tuple, currency) -> str:
    """`PriceLadder.label`: *Under $50*, *$50 to under $100*, *$500 or more*, *I wouldn't pay for this*; a percent
    ladder's as *0.1% to under 0.25%*."""
    code, low, high = band
    if code.endswith(WOULD_NOT_PAY):
        return WOULD_NOT_PAY_LABEL
    return _band_words(code, low, high, currency)


def _band_words(code: str, low, high, currency) -> str:
    def one(v):
        return cmoney(v, currency)
    if low is None:
        return "Under " + one(high)
    if high is None:
        return one(low) + " or more"
    return one(low) + " to under " + one(high)


def fee_labels(fee: dict | None, currency, team: bool = True) -> list[str]:
    """The six rungs' labels around the figure, as the wire serves them (a share's in percent); keel-cloud 129 FR-5:
    on the person's own link (`team` False) a fee's would-not-pay rung reads *I wouldn't pay a fee*."""
    out = []
    for code, low, high in fee_bands(fee):
        if code.endswith(WOULD_NOT_PAY):
            out.append(WOULD_NOT_PAY_FEE_LABEL if fee["kind"] == SHARE and not team else WOULD_NOT_PAY_LABEL)
        elif fee["kind"] == SHARE:
            out.append("Under " + cnumber(high) + "%" if low is None else cnumber(low) + "% or more" if high is None
                       else cnumber(low) + "% to under " + cnumber(high) + "%")
        else:
            out.append(_band_words(code, low, high, currency))
    return out


# ----------------------------------------------------------------------------------------------- the words

def rounded(value):
    """`AmortizedPrice.rounded`: the figure rounded for the founder's eye -- whole money from 10 up, two decimals
    under."""
    if value is None:
        return None
    v = dec(value)
    return v.quantize(D(1), ROUND_HALF_UP) if v >= 10 else v.quantize(D("0.01"), ROUND_HALF_UP).normalize()


def _tail(fee: dict, b2b: bool) -> str:
    """`AmortizedPrice.tail`: the stem's tail on the link that exists: * a month, per site*, * per pole*, * each time*."""
    unit = stem_unit(fee["cost"], None, b2b)
    if fee["kind"] == ONE_OFF:
        return " once" + ("" if unit is None else ", per " + unit)
    if fee["period"] == "each":
        return " each time" if unit is None else " per " + unit
    when = CHAIN_PERIOD_WORDS.get(fee["period"] or "", "")
    return ("" if not when else " " + when) + ("" if unit is None else ", per " + unit)


def _stated(fee: dict, lo, hi) -> str:
    return price_figure(fee["price"], dec(lo), dec(lo if hi is None else hi))


def figure_said(fee: dict | None, b2b: bool, occasion=None) -> str | None:
    """`AmortizedPrice.figureSaid` (FR-3b): the one figure in words -- *about $183 a month, per site*, *$100 a
    week*, *6.5% of the practice's collections a month*, *$3,000 once*; None on free."""
    if fee is None or fee["kind"] == FREE:
        return None
    price, cost = fee["price"], fee["cost"]
    currency = price.get("currency")
    if fee["kind"] == SHARE:
        of = " of what it gets back" if recovered(price) else "" if base_of(cost, occasion) is None \
            else " of " + base_of(cost, occasion)
        when = CHAIN_PERIOD_WORDS.get(fee["period"] or "", "")
        return cnumber(fee["low"]) + "%" + of + ("" if not when else " " + when)
    if fee["kind"] in (FIXED, ONE_OFF):
        return cmoney(fee["low"], currency) + _tail(fee, b2b)
    r = rounded(fee["low"])
    return ("" if r == fee["low"] else "about ") + cmoney(r, currency) + _tail(fee, b2b)


def _your_clause(fee: dict) -> str:
    price = fee["price"]
    kind = fee["kind"]
    if kind in (FREE, SHARE):
        return ""
    if kind == FIXED:
        return " (your " + _stated(fee, price.get("low"), price.get("high")) + ")"
    if kind == SPREAD_PLAN:
        return (" (your " + _stated(fee, price.get("upfrontLow"), price.get("upfrontLow")) + " up front over a year, plus "
                + _stated(fee, price.get("low"), price.get("low")) + " " + CHAIN_PERIOD_WORDS.get(fee["period"], "") + ")")
    if kind == SPREAD_ONCE:
        return " (your " + _stated(fee, price.get("upfrontLow"), price.get("upfrontLow")) + " once, over a year)"
    return (" (your " + _stated(fee, price.get("upfrontLow"), price.get("upfrontLow"))
            + " once; a fee each time cannot be spread over a year)")


def tile(fee: dict | None, b2b: bool, occasion=None) -> str | None:
    """`AmortizedPrice.tile` (FR-3b, `PriceMedian.askedAs`): the figure, then how it was worked out in brackets."""
    said = figure_said(fee, b2b, occasion)
    return None if said is None else said + _your_clause(fee)


def beside(fee: dict | None, b2b: bool, occasion=None) -> str | None:
    """`AmortizedPrice.beside` (FR-3; `askedAsLine`, `BeliefRow.askedAs`, `DimensionStanding.askedAs`): *Asked as
    about $183 a month, per site*."""
    said = figure_said(fee, b2b, occasion)
    return None if said is None else "Asked as " + said


def founder_line(fee: dict | None, b2b: bool, occasion=None) -> str | None:
    """`AmortizedPrice.founderLine` (FR-3, `CalibrationQuestion.price.askedAs`): the founder told, on the Price
    screen, per shape; None on free."""
    if fee is None or fee["kind"] == FREE:
        return None
    price, cost, kind = fee["price"], fee["cost"], fee["kind"]
    currency = price.get("currency")
    if kind == FIXED:
        return ("Strangers are asked what they would pay" + _tail(fee, b2b) + "; your "
                + _stated(fee, price.get("low"), price.get("high")) + " is where their bands sit.")
    if kind == SHARE:
        every = FEE_PERIODS.get(fee["period"] or "")
        of = " on what it gets back" if recovered(price) else "" if base_of(cost, occasion) is None \
            else " on " + base_of(cost, occasion)
        return ("Strangers are asked what " + ("" if every is None else every + " ") + "fee" + of
                + " would feel fair; your " + _stated(fee, price.get("low"), price.get("high"))
                + " is where their bands sit.")
    if kind == ONE_OFF:
        return ("Strangers are asked your one price, once; a fee each time cannot be spread over a year, so the plan is "
                "not asked. Your " + _stated(fee, price.get("upfrontLow"), price.get("upfrontHigh"))
                + " is where their bands sit.")
    r = rounded(fee["low"])
    about = "" if r == fee["low"] else "about "
    if kind == SPREAD_PLAN:
        when = CHAIN_PERIOD_WORDS.get(fee["period"], "")
        return ("Strangers are asked one " + FEE_PERIODS[fee["period"]] + " figure, not two. Your "
                + _stated(fee, price.get("upfrontLow"), price.get("upfrontLow")) + " up front spread over a year, plus "
                + _stated(fee, price.get("low"), price.get("low")) + " " + when + ", is " + about + cmoney(r, currency)
                + " " + when + ". That is what their answers are read against.")
    return ("Strangers are asked one monthly figure. Your " + _stated(fee, price.get("upfrontLow"), price.get("upfrontLow"))
            + " once, spread over a year, is " + about + cmoney(r, currency)
            + " a month. That is what their answers are read against.")


def floor_said(fee: dict | None) -> str | None:
    """`AmortizedPrice.floorSaid`: the floor as one figure -- *$100*, *0.25%*, *$599*."""
    at = fee_floor(fee)
    if at is None:
        return None
    return cnumber(at) + "%" if fee["kind"] == SHARE else cmoney(at, fee["price"].get("currency"))


def suffix(price: dict, cost, step: str, occasion, role_word) -> str:
    """`CommercialChain.suffix`: the words after a rung's figure -- *of the balance per company a year*, *per site a
    month*, *per household, once*."""
    unit = unit_of(cost, role_word)
    period = price.get("period") if price.get("period") else (cost or {}).get("period")
    if step == STEP_UPFRONT or once(price):
        return "once" if unit is None else f"per {unit}, once"
    if price.get("shape") == "SHARE":
        of = _share_of(price, cost, occasion)
        named = bool(of) and not recovered(price)
        return (("" if not of else of + (", " if recovered(price) else " ")) + per(None if named else unit, period)).strip()
    return per(unit, period)


def founder_low_or_more(price: dict, cost, step: str, occasion, role_word) -> str:
    """`CommercialChain.founderLowOrMore`: the founder's lowest price at a step and the words after it, as the brief
    counted against it until 296 (and still on a lock before it): *$800 or more per site a month*, *$599 or more per
    person, once*."""
    low = price.get("upfrontLow") if step == STEP_UPFRONT or once(price) else price.get("low")
    one = cnumber(low) + "%" if price.get("shape") == "SHARE" and step == STEP_ONE else cmoney(low, price.get("currency"))
    return one + " or more " + suffix(price, cost, step, occasion, role_word)


def low_or_more(fee: dict | None, occasion=None, role_word=None) -> str | None:
    """`AmortizedPrice.lowOrMore` (FR-2b): the brief's edge and the words after it, as the status line counts at it --
    *$800 or more per site a month*, *$100 or more per site a month* on a spread fee (the floor)."""
    if fee is None or fee["asked"] is None:
        return None
    return floor_said(fee) + " or more " + suffix(fee["asked"], fee["cost"], STEP_ONE, occasion, role_word)


def price_line(at: int, n: int, low_or_more_words: str) -> str:
    """`CommercialChain.priceLine`: *6 of 8 at $100 or more per site a month*."""
    return f"{at} of {n} at {low_or_more_words}"


def founder_range(fee: dict | None, b2b: bool, occasion=None) -> str | None:
    """`AmortizedPrice.founderRange` (`MoneyCards.priced`): the words under the founder's band on the chart -- on a
    spread fee *asked as about $183 a month, per site: it sits here*; else the founder's range as before (not
    mirrored: `CommercialChain.founderRange`)."""
    if fee is None or fee["asked"] is None:
        return None
    return "asked as " + figure_said(fee, b2b, occasion) + ": it sits here" if fee_spread(fee) else None


def stranger_price_question(name, price: dict, cost, role_word, occasion, team: bool) -> str:
    """`CommercialChain.priceQuestion(name, price, cost, roleWord, occasion, team)` (keel-cloud 296 FR-1; the founder,
    2026-11-29: *"Can we say simply how much are we willing to pay the product if it fixes the issue?"*): ONE stem on
    every link, whatever the founder's shape -- *If {name} fixed this issue, how much would you pay for it {a month}{,
    per site}?* (*it* where the study holds no name; on EACH *per {pole}*, or *each time* with no unit); a share asks
    the fee -- *If {name} fixed this issue, what {yearly} fee on {the long-term reserve}{, per site} would feel fair
    to you?* (*on what it gets back* for RECOVERED; the base in the second person on the own link; held under the
    spoken cap: the base dropped first, then the unit). An up-front-then price asks the one amortized fee over the
    plan's period (`amortized`: then-nothing a month) -- one item, no plan item; a fee each time asks the one price
    once. The unit as entered on BOTH links (`stem_unit`). Until 296: *What would Fresco be worth to you a month, per
    site?*, a share *Palus takes a yearly fee on the balance. What fee a year would feel fair to you?*."""
    from harness import loss_line as ll                                  # noqa: PLC0415
    subject = "it" if not name or not str(name).strip() else str(name).strip()
    fee = amortized(price, cost)
    asked = price if fee is None or fee["asked"] is None else fee["asked"]
    unit = stem_unit(cost, role_word, team)
    per_unit = "" if unit is None else ", per " + unit
    opening = f"If {subject} fixed this issue, "
    period = price.get("period") if fee is None else fee["period"]
    ladder = []
    if asked.get("shape") == "SHARE":
        every = FEE_PERIODS.get(period or "")
        what = "what " + ("" if every is None else every + " ") + "fee"
        on = ""
        if recovered(asked):
            on = " on what it gets back"
        else:
            base = base_of(cost, occasion)
            if base is not None:
                on = " on " + (base if team else ll.second_person(base, False))
        ladder += [opening + what + on + per_unit + " would feel fair to you?",
                   opening + what + per_unit + " would feel fair to you?",
                   opening + what + " would feel fair to you?"]
    else:
        if asked.get("shape") == "UPFRONT_THEN":
            when = " once" if once(asked) else " up front"
        elif period == "each":
            when = None
        else:
            words = CHAIN_PERIOD_WORDS.get(period or "", "")
            when = "" if not words else " " + words
        tail = (" each time" if unit is None else " per " + unit) if when is None else when + per_unit
        ladder += [opening + "how much would you pay for it" + tail + "?",
                   opening + "how much would you pay for it" + ("" if when is None else when) + "?"]
    return next((line for line in ladder if ll.words(line) <= STEM_MAX_WORDS), ladder[-1])


def one_fee_pick(price: dict, cost, codes: list) -> str | None:
    """Spec 179 FR-2 (the eval's reading of keel-cloud 296 judgement call 10, the chain fixtures' mocks re-read): a
    pick recorded on the two ladders of an up-front-then price -- `[upfront.<one-off code>, <plan code>]` -- read as
    the one fee it implies on a lock from 296: the one-off band's floor over the plan's periods in a year plus the
    plan band's floor, placed on the one fee's ladder; *I wouldn't pay for this* on either step is would-not-pay. None
    where the pick is not of that shape."""
    if not isinstance(price, dict) or price.get("shape") != "UPFRONT_THEN" or not isinstance(codes, list) \
            or len(codes) != 2:
        return None
    fee = amortized(price, cost)
    if fee is None or fee["kind"] not in (SPREAD_PLAN, SPREAD_ONCE):
        return None
    served = [c for c, _, _ in fee_bands(fee)]
    if any(str(c).endswith(WOULD_NOT_PAY) for c in codes):
        return served[-1]
    up, plan = floor_of(codes[0]), floor_of(codes[1])
    if up is None or plan is None:
        return None
    implied = _spread(up, PERIODS_A_YEAR.get(fee["period"], 12)) + plan
    for code, low, high in fee_bands(fee):
        if code.endswith(WOULD_NOT_PAY):
            continue
        if (low is None or implied >= low) and (high is None or implied < high):
            return code
    return served[-2]
