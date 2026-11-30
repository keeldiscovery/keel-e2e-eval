"""Spec 177 FR-3 (keel-cloud 293 FR-6): the judge of every follow-up heard -- the people, the answers on the wire, the
reads of each line, the judge's prompt and sheet.

The founder, 2026-11-29: *"ensure that we put a check to ensure that the follow-up question makes sense."* A scripted
walk on the local stack (the fake interviewer, the fake voice) puts a person against on every rung of the three stages
-- the problem (No at the gate; Yes with About half the time, Now and then, Never; one pick, two picks, None of these),
the solution (No on Compatibility, Relative advantage, Adoption friction) and the money (a band below the price, I
wouldn't pay, Someone else had to agree, a long time) -- over the payroll entry (keel-cloud's own fake readings) and one
more (03-lullaby, told on the wire in the entry's words, the fakes echoing them). Every follow-up the person heard
(`FollowUpQuestion.text`, the same words as `spoken`; the clip a `/v2/clips/{id}` of the fake voice, which keeps no
words) is read by the judge -- Keel's AI, Sonnet 5.5 at medium, one call, about $1 -- against the answer just given,
on four rules: one question; says the answer back; every sentence under 20 words; makes sense as the next thing a
person would ask. Pass / fail with the reason, one sheet (`runs/<stamp>-follow-ups-judge/follow-ups-judge.md`, a copy
in the spec folder) the founder reads. **A fail is a defect of keel-cloud 293**, named in the sheet and in the hand-back,
never scored around: the leg goes red on it.

Code reads each line too (`code_reads`: the question mark, the cap, the answer's words, `text` = `spoken`, the clip,
the stored `question` on the detail) -- the founder's four rules are the judge's to mark; code's reads stand beside
them on the sheet and name a defect of their own where the wire breaks the contract.

The judge's door is the film reader's (`quality.film_reader.FilmDoor`: the Messages API, the key from the shell's
`KEEL_ANTHROPIC_API_KEY`, read into the header alone, never logged or written); its model and prices are
`quality/readers.toml` `[follow_ups_judge]`; the prompt is `quality/readers/follow-ups-judge.md`. Nothing here calls a
model: `evals/e2e_177_follow_ups.py` does, once.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable

from harness import interviewer_fake as fake
from harness import solution_surfaces as sol
from harness import three_surfaces as ts

REPO = Path(__file__).resolve().parent.parent
PROMPT_PATH = REPO / "quality" / "readers" / "follow-ups-judge.md"
SHEET_NAME = "follow-ups-judge.md"
#: The sheet's copy the founder reads in the repository (committed with the run of record).
SPEC_SHEET = REPO / "specs" / "177-the-follow-ups-judged" / "judge-sheet.md"
#: `quality/readers.toml`'s block for the judge.
READER_KEY = "follow_ups_judge"
#: The founder's four rules, in the sheet's order (keel-cloud 293 FR-6).
RULES = ("one_question", "says_answer_back", "under_20_words", "makes_sense")
RULE_WORDS = {"one_question": "one question", "says_answer_back": "says the answer back",
              "under_20_words": "every sentence under 20 words", "makes_sense": "makes sense as the next thing"}
PASS, FAIL = "pass", "fail"
#: The two entries walked: keel-cloud's own fake readings (the prototype's payroll room, told as 176 tells it) and the
#: corpus's 03-lullaby told in its own words (`film_frames.entry_beats`), the fakes echoing them.
ENTRIES = ("payroll", "03-lullaby")
STAGES = ("problem", "solution", "money")
PRICE, BUYER, FRICTION = "commercial.price", "commercial.buyer_payer_alignment", "commercial.purchase_friction"
MONEY_DIMENSIONS = (PRICE, BUYER, FRICTION)
#: Importance's escape and its second ask's chip on the wire (`ItemAnswer.chip`: the item's `escape.code`; spec 158's
#: `NOTHING_ELSE` on the first pick alone).
NONE_OF_THESE_CHIP = "NONE_OF_THESE"
NOTHING_ELSE_CHIP = "NOTHING_ELSE"
#: The people of the problem stage -- every rung's answer the founder reviewed (keel-cloud 293's spec): the gate's No
#: (Prevalence) with None of these; About half the time with one other row; Now and then with two; Never after a Yes
#: (the second stem) with the own row (owed nothing more).
PROBLEM_PEOPLE: tuple[dict, ...] = (
    {"who": "No at the gate, None of these on Importance", "gate": False, "frequency": None, "importance": "none",
     "owed": [ts.PREVALENCE, ts.IMPORTANCE]},
    {"who": "Yes, About half the time, one other row", "gate": True, "frequency": "about_half", "importance": "one",
     "owed": [ts.FREQUENCY, ts.IMPORTANCE]},
    {"who": "Yes, Now and then, two other rows", "gate": True, "frequency": "now_and_then", "importance": "two",
     "owed": [ts.FREQUENCY, ts.IMPORTANCE]},
    {"who": "Yes, then Never, the own row picked", "gate": True, "frequency": "never", "importance": "own",
     "owed": [ts.FREQUENCY]},
)
#: The solution stage: two people, so every one of the three Nos is heard under the cap of two.
SOLUTION_PEOPLE: tuple[dict, ...] = (
    {"who": "No on Compatibility and on Relative advantage",
     "picks": {sol.COMPATIBILITY: "no", sol.RELATIVE_ADVANTAGE: "no", sol.ADOPTION_FRICTION: "yes"},
     "owed": [sol.COMPATIBILITY, sol.RELATIVE_ADVANTAGE]},
    {"who": "No on Adoption friction alone",
     "picks": {sol.COMPATIBILITY: "yes", sol.RELATIVE_ADVANTAGE: "yes", sol.ADOPTION_FRICTION: "no"},
     "owed": [sol.ADOPTION_FRICTION]},
)
#: The money stage (the decision-maker's link): a band below the founder's price with Someone else had to agree (the
#: cap of two takes Price and Buyer and payer); the price with the purchase a long time (Purchase friction alone); I
#: wouldn't pay (Price's would-not-pay line).
MONEY_PEOPLE: tuple[dict, ...] = (
    {"who": "a band below the price, someone else had to agree, a long time", "price": "below",
     "buyer": "had_to_agree", "friction": "long", "owed": [PRICE, BUYER]},
    {"who": "the price or more, decided alone, a long time", "price": "at", "buyer": "decided_alone",
     "friction": "long", "owed": [FRICTION]},
    {"who": "I wouldn't pay for this, decided alone, quick", "price": "would_not_pay", "buyer": "decided_alone",
     "friction": "short", "owed": [PRICE]},
)
#: What each person says to a why on the money rungs (any words; the fake transcriber hears them as said).
MONEY_WHY_SAID = {PRICE: "It would have to save us a whole day a month before that price made sense.",
                  BUYER: "The finance lead, and she wanted to see it on one real run first.",
                  FRICTION: "Security review and a vendor form that goes round three desks."}
#: Buyer and payer's four answers in their served order (`interviewer_fake.BUYER_ANSWERS`): the index of each code.
BUYER_INDEX = {code: i for i, code in enumerate(fake.BUYER_ANSWERS)}
#: keel-cloud 293's log lines (`InterviewService.asked`, `FollowUpComposer.compose`), never the words.
SPOKEN_LOG, FALLBACK_LOG = fake.SPOKEN_LOG, fake.FALLBACK_LOG


# ------------------------------------------------------------------------------------------------ the answers

def _labels_of(item: dict) -> list[str]:
    return [str(o.get("label") or "") for o in item.get("options") or []]


def _option_at(item: dict, index: int) -> str | None:
    options = item.get("options") or []
    return options[index].get("optionId") if 0 <= index < len(options) else None


def problem_answers(person: dict, interview: dict, *, other_tasks: Iterable[str] = (),
                    own_label: str | None = None) -> list[dict]:
    """The problem link's items as one of `PROBLEM_PEOPLE` answers them, as `ItemAnswer`s: Frequency's code after a
    yes; Importance *None of these* (the escape's chip, no id), one other row (one id with `NOTHING_ELSE` on the second
    ask), two other rows, or the own row and another."""
    importance = ts.item_of(interview, ts.IMPORTANCE)
    how = person.get("importance")
    if how == "none":
        answer = {"itemId": importance.get("itemId"), "chip": NONE_OF_THESE_CHIP}
    elif how == "one":
        others = ts.importance_picks(importance, own=False, other_tasks=other_tasks, own_label=own_label)
        answer = {"itemId": importance.get("itemId"), "optionIds": others[:1], "chip": NOTHING_ELSE_CHIP}
    else:
        answer = {"itemId": importance.get("itemId"),
                  "optionIds": ts.importance_picks(importance, own=(how == "own"), other_tasks=other_tasks,
                                                   own_label=own_label)}
    answers = [answer]
    if person["gate"]:
        answers.insert(0, ts.frequency_answer(ts.item_of(interview, ts.FREQUENCY), person["frequency"]))
    return answers


def _index_by(labels: list[str], *, any_of: tuple[str, ...], default: int) -> int:
    """The first option whose label holds one of the words (lower-cased), else `default`."""
    for i, label in enumerate(labels):
        low = label.lower()
        if any(w in low for w in any_of):
            return i
    return default


def money_answers(person: dict, interview: dict) -> list[dict]:
    """The decision-maker's three items as one of `MONEY_PEOPLE` answers them, by the served options' labels and places
    (the wire's `ItemOption` carries no code): Price's ladder is bands then *I wouldn't pay for this* -- `below` the first
    band (under the founder's), `at` the top band (*or more*), `would_not_pay` the one whose label says so; Buyer and
    payer's four in registry order (`BUYER_INDEX`); Purchase friction's bands (`duration_bands`: five then *It wouldn't
    be needed*) or its three fixed answers (a list saved before 182) -- `long` the label that says *long* / *over* /
    *or more* (else the last band), `short` the one that says *quick* / *under* (else the first)."""
    out = []
    price = ts.item_of(interview, PRICE)
    if price:
        labels = _labels_of(price)
        bands = [i for i, l in enumerate(labels) if not ("wouldn" in l.lower() and "pay" in l.lower())]
        if person["price"] == "would_not_pay":
            index = _index_by(labels, any_of=("wouldn't pay", "wouldn’t pay", "would not pay"), default=len(labels) - 1)
        elif person["price"] == "at":
            index = _index_by(labels, any_of=("or more", "over "), default=bands[-1] if bands else 0)
        else:
            index = bands[0] if bands else 0
        out.append({"itemId": price.get("itemId"), "optionIds": [_option_at(price, index)]})
    buyer = ts.item_of(interview, BUYER)
    if buyer:
        out.append({"itemId": buyer.get("itemId"),
                    "optionIds": [_option_at(buyer, BUYER_INDEX.get(person["buyer"], 0))]})
    friction = ts.item_of(interview, FRICTION)
    if friction:
        labels = _labels_of(friction)
        bands = [i for i, l in enumerate(labels) if "needed" not in l.lower()]
        if person["friction"] == "long":
            index = _index_by(labels, any_of=("long time", "over ", "or more"), default=bands[-1] if bands else 0)
        else:
            index = _index_by(labels, any_of=("quick", "under "), default=bands[0] if bands else 0)
        out.append({"itemId": friction.get("itemId"), "optionIds": [_option_at(friction, index)]})
    return out


def answer_said(answer: dict, interview: dict) -> str:
    """What the person answered on one item, in words: the picked labels (the chip's word where a chip)."""
    item = next((i for p in interview.get("parts") or [] for i in p.get("items") or []
                 if i.get("itemId") == answer.get("itemId")), {})
    by_id = {o.get("optionId"): str(o.get("label") or "") for o in item.get("options") or []}
    labels = [by_id.get(i, "?") for i in answer.get("optionIds") or []]
    chip = answer.get("chip")
    if chip == NONE_OF_THESE_CHIP:
        return ts.NONE_OF_THESE
    if chip and chip != NOTHING_ELSE_CHIP:
        labels.append(str(((item.get("escape") or {}).get("label")) or chip))
    return " + ".join(labels) if labels else "(nothing)"


def item_question(answer: dict, interview: dict) -> str | None:
    item = next((i for p in interview.get("parts") or [] for i in p.get("items") or []
                 if i.get("itemId") == answer.get("itemId")), {})
    return item.get("question")


def dimension_of(answer: dict, interview: dict) -> str | None:
    item = next((i for p in interview.get("parts") or [] for i in p.get("items") or []
                 if i.get("itemId") == answer.get("itemId")), {})
    return item.get("dimension")


def served_fallbacks(interview: dict) -> dict[str, str]:
    """`Interview.followUps[].spoken` by dimension (keel-cloud 293 FR-3: the pre-made clip's fallback)."""
    return {str(f.get("dimension")): str(f.get("spoken") or "") for f in interview.get("followUps") or []
            if f.get("dimension")}


# ------------------------------------------------------------------------------------------------ the reads

_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def code_reads(heard: dict, *, answer: str | None, fallback: str | None, stored: str | None) -> dict:
    """What code reads off one follow-up heard (beside the judge, never in its place): `text` = `spoken`; exactly one
    question mark, at the end; every sentence within 20 words; the answer's words said back (the picked label, bare,
    inside the line -- or the line the gate's No form, which names the job instead); whether the line is the served
    fallback (the sense check fell back on the cloud); the clip a `/v2/clips/{id}`; the stored `question` on the detail
    the line heard."""
    text = str(heard.get("text") or "")
    spoken = str(heard.get("spoken") or "")
    sentences = [s for s in _SENTENCE_END.split(text.strip()) if s]
    longest = max((fake.words(s) for s in sentences), default=0)
    bare_answer = ts._bare(answer)
    # spec 179 FR-3 (keel-cloud 295 FR-3): a picked option said back by its short form (*a long time* for *Yes, and
    # it would take a long time*, `fake.said_back`), and two picks past the cap said back as *those two*
    short = ts._bare(fake.said_back(None, answer)) if answer else ""
    said_back = bool(bare_answer) and (bare_answer in ts._bare(text)
                                       or (bool(short) and short in ts._bare(text))
                                       or ("those two" in ts._bare(text) and " + " in str(answer))
                                       or ts._bare(text).startswith("you said " + bare_answer.split(" ")[0]))
    if fake.WAY_FRAME.match(" ".join(text.split())):
        # spec 180 FR-4 (keel-cloud 298 FR-2): the story's way question says THEIR WAY back -- the frame's subject
        # names what they told (its content words in the answer, the story)
        said_back = way_said_back(text, answer)
    clip = (heard.get("clip") or {}).get("url")
    return {"same_words": ts._words(text) == ts._words(spoken),
            "one_question_mark": text.endswith("?") and text.count("?") == 1,
            "longest_sentence": longest, "within_cap": 0 < longest <= fake.STEM_MAX_WORDS,
            "answer_said_back": said_back,
            "is_fallback": bool(fallback) and ts._bare(text) == ts._bare(fallback),
            "clip": bool(clip) and "/v2/clips/" in str(clip),
            "stored_question": None if stored is None else (ts._words(stored) == ts._words(text))}


_WAY_STOP = frozenset("the a an and or of to in on at by for with from it its that this then when you your we our "
                      "they their them just".split())


def way_said_back(question: str, answer: str | None) -> bool:
    """Spec 180 FR-4 (keel-cloud 298): whether the way question (*When you {their way}, what gets in your way?*) says
    the way the person told back -- at least two of the frame's content words (one where it has only one) are in what
    they said. The judge's rule 2 on the way question; code's read beside it."""
    m = fake.WAY_FRAME.match(" ".join(str(question or "").split()))
    if not m:
        return False
    content = [w for w in ts._bare(m.group("subject")).split() if len(w) > 2 and w not in _WAY_STOP]
    said = set(ts._bare(answer).split()) if answer else set()
    hits = sum(1 for w in content if w in said or w.rstrip("s") in said or w + "s" in said)
    return bool(content) and hits >= min(2, len(content))


def code_faults(read: dict, dimension: str) -> list[str]:
    """The contract breaks code names on its own (keel-cloud 293 FR-1 / FR-2 / FR-5): `text` not `spoken`; no
    `/v2/clips/` clip; the stored `question` not the line heard. The founder's four rules are the judge's."""
    out = []
    if not read.get("same_words"):
        out.append(f"{dimension}: `text` and `spoken` differ (293 FR-1: the same words)")
    if not read.get("clip"):
        out.append(f"{dimension}: no `/v2/clips/{{id}}` clip (293 FR-2: Keel's voice on the spot, or the fallback clip)")
    if read.get("stored_question") is False:
        out.append(f"{dimension}: the detail's `followUps[].question` is not the line heard (293 FR-5)")
    return out


# ------------------------------------------------------------------------------------------------ the judge

def prompt_template(path: Path | None = None) -> str:
    return (path or PROMPT_PATH).read_text(encoding="utf-8")


def judge_prompt(rows: list[dict], *, template: str | None = None) -> str:
    """The one prompt: the four rules, then every follow-up heard as a numbered block -- the stage, the rung, what the
    person said earlier in the conversation (`context`: the gate's answer, the story told, the earlier items' answers --
    the run of record of 2026-11-29 12:19 ET carried none, and the judge read Frequency's Never line, which refers to
    the gate's Yes, as asserting an incident never mentioned), the question the person was asked, what they answered,
    the line they then heard (the caption, the same words the clip says). The answer is asked for as one JSON array,
    one object a line."""
    template = template if template is not None else prompt_template()
    blocks = []
    for r in rows:
        lines = [f"### {r['id']}",
                 f"- entry: {r.get('entry')}; stage: {r.get('stage')}; rung: {r.get('rung')}"]
        if r.get("context"):
            lines.append("- earlier in this conversation: " + "; ".join(str(c) for c in r["context"]))
        lines += [f"- the person was asked: {r.get('asked') or '(the gate: did this happen to you in the window?)'}",
                  f"- the person answered: {r.get('answer')}",
                  f"- the follow-up they then heard: {r.get('heard')}"]
        blocks.append("\n".join(lines))
    return template.replace("{{lines}}", "\n\n".join(blocks)).replace("{{count}}", str(len(rows)))


def parse_judgement(text: str | None) -> dict[str, dict]:
    """The judge's JSON array read back, by line id -- each object's four rules (`pass` / `fail`), its `verdict` and
    `reason`; a value code cannot read is `fail` with the reason naming it. Raises `ValueError` where no array is in
    the answer."""
    raw = str(text or "")
    start, end = raw.find("["), raw.rfind("]")
    if start < 0 or end <= start:
        raise ValueError("the judge's answer holds no JSON array")
    try:
        items = json.loads(raw[start:end + 1])
    except json.JSONDecodeError as exc:
        raise ValueError(f"the judge's JSON array could not be read: {exc}") from exc
    out: dict[str, dict] = {}
    for item in items if isinstance(items, list) else []:
        if not isinstance(item, dict) or not item.get("id"):
            continue
        row = {"id": str(item["id"]), "reason": str(item.get("reason") or "").strip()}
        for rule in RULES:
            value = str(item.get(rule) or "").strip().lower()
            row[rule] = PASS if value == PASS else FAIL
        verdict = str(item.get("verdict") or "").strip().lower()
        row["verdict"] = PASS if verdict == PASS and all(row[r] == PASS for r in RULES) else FAIL
        if row["verdict"] == FAIL and not row["reason"]:
            row["reason"] = "the judge marked a rule fail without a reason"
        out[row["id"]] = row
    return out


def judge_body(config: dict, prompt: str) -> dict:
    """The Messages request for the one call (the film reader's shape: adaptive thinking, the effort from the config,
    the server-side fallback by default)."""
    return {"model": config["model"], "max_tokens": int(config.get("max_tokens") or 8000),
            "output_config": {"effort": config["effort"]}, "thinking": {"type": "adaptive"}, "fallbacks": "default",
            "messages": [{"role": "user", "content": [{"type": "text", "text": prompt}]}]}


# ------------------------------------------------------------------------------------------------ the sheet

def _cell(text: Any, n: int = 220) -> str:
    s = " ".join(str("" if text is None else text).split()).replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def _mark(value) -> str:
    return "pass" if value == PASS or value is True else "FAIL" if value == FAIL or value is False else "—"


def sheet_markdown(meta: dict, rows: list[dict], judged: dict[str, dict] | None, *, log_lines: list[str],
                   faults: list[str], notes: list[str], cost: dict | None) -> str:
    """The founder's sheet: every follow-up heard, one row each, with the judge's four marks, its verdict and reason;
    the fails named as defects of keel-cloud 293 at the top; code's reads and the cloud's log lines after."""
    judged = judged or {}
    defects = [(r, judged[r["id"]]) for r in rows if judged.get(r["id"], {}).get("verdict") == FAIL]
    unjudged = [r for r in rows if r["id"] not in judged]
    out = [f"# The follow-ups judged -- spec 177 (keel-cloud 293), {meta.get('started')}", "",
           f"Stack: keel-cloud `{meta.get('cloud')}`, keel-web `{meta.get('web')}`, keel-e2e-eval `{meta.get('eval')}` "
           f"(contract {meta.get('contract')}); profile `{meta.get('profile')}`; {meta.get('seconds')} s; "
           f"bundle `{meta.get('bundle')}`.", "",
           f"The judge: `{meta.get('model')}` at `{meta.get('effort')}` through {meta.get('door')}; "
           + (f"one call, ${cost.get('cost_usd')} ({cost.get('input_tokens')} in / {cost.get('output_tokens')} out"
              + (f", {cost.get('cache_read_input_tokens')} cached" if cost.get('cache_read_input_tokens') else "")
              + f"; {cost.get('seconds')} s)" if cost else "not run (no key, or DRY): nothing judged, nothing paid")
           + ".", "",
           "The four rules (the founder's, keel-cloud 293 FR-6), marked by the judge on every follow-up a person heard "
           "against the answer just given: one question; says the answer back; every sentence under 20 words; makes "
           "sense as the next thing a person would ask. **A fail is a defect of keel-cloud 293** -- named here, never "
           "scored around.", ""]
    out.append("## Verdict")
    out.append("")
    out.append(f"- Follow-ups heard: **{len(rows)}** over {len({r.get('entry') for r in rows})} entries, "
               f"{len({(r.get('entry'), r.get('stage')) for r in rows})} stage walks.")
    out.append(f"- Judged pass: **{sum(1 for r in rows if judged.get(r['id'], {}).get('verdict') == PASS)}**; judged "
               f"fail: **{len(defects)}**; not judged: {len(unjudged)}.")
    if defects:
        out.append("")
        out.append("### Defects of keel-cloud 293 (the judge's fails)")
        out.append("")
        for r, j in defects:
            failed = ", ".join(RULE_WORDS[k] for k in RULES if j.get(k) == FAIL) or "the verdict"
            out.append(f"- **{r['id']}** ({r.get('entry')} · {r.get('stage')} · {r.get('rung')}): *{_cell(r.get('heard'))}* "
                       f"-- after *{_cell(r.get('answer'))}* -- fails {failed}: {_cell(j.get('reason'), 400)}")
    if faults:
        out.append("")
        out.append("### Defects code names (the contract on the wire)")
        out.append("")
        out.extend(f"- {f}" for f in faults)
    out.append("")
    out.append("## Every follow-up heard")
    out.append("")
    out.append("| # | entry | stage | rung | they were asked | they answered | the follow-up heard | fallback? | "
               "one question | says it back | under 20 | makes sense | verdict | the judge's reason |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        j = judged.get(r["id"], {})
        read = r.get("code") or {}
        out.append("| " + " | ".join([
            r["id"], _cell(r.get("entry")), _cell(r.get("stage")), _cell(r.get("rung")), _cell(r.get("asked"), 120),
            _cell(r.get("answer"), 80), _cell(r.get("heard")), "yes" if read.get("is_fallback") else "no",
            _mark(j.get("one_question")) if j else "—", _mark(j.get("says_answer_back")) if j else "—",
            _mark(j.get("under_20_words")) if j else "—", _mark(j.get("makes_sense")) if j else "—",
            _mark(j.get("verdict")) if j else "not judged", _cell(j.get("reason"), 400)]) + " |")
    out.append("")
    out.append("## Code's reads beside the judge")
    out.append("")
    out.append("| # | text = spoken | one ? at the end | longest sentence | answer's words in the line | clip | "
               "stored question = heard |")
    out.append("|---|---|---|---|---|---|---|")
    for r in rows:
        read = r.get("code") or {}
        out.append("| " + " | ".join([
            r["id"], _mark(read.get("same_words")), _mark(read.get("one_question_mark")),
            f"{read.get('longest_sentence')} words", _mark(read.get("answer_said_back")), _mark(read.get("clip")),
            _mark(read.get("stored_question"))]) + " |")
    out.append("")
    out.append("## The cloud's log (`follow-up spoken:` / `follow-up fallback:`, never the words)")
    out.append("")
    out.extend(f"- `{line}`" for line in log_lines) if log_lines else out.append("- (none read: the remote profile, "
                                                                                  "or no line written)")
    if notes:
        out.append("")
        out.append("## Notes")
        out.append("")
        out.extend(f"- {n}" for n in notes)
    out.append("")
    return "\n".join(out)


def read_sheet(text: str) -> dict:
    """The sheet read back (the founder's eye, and the test on a canned sheet): every follow-up row's id, rung, the
    line heard, the judge's four marks and verdict; the defects named at the top; the counts. No model."""
    rows: list[dict] = []
    in_table = False
    for line in text.splitlines():
        if line.startswith("| # | entry |"):
            in_table = True
            continue
        if in_table and line.startswith("|---"):
            continue
        if in_table and not line.startswith("|"):
            in_table = False
            continue
        if in_table:
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            if len(cells) < 14:
                continue
            rows.append({"id": cells[0], "entry": cells[1], "stage": cells[2], "rung": cells[3], "asked": cells[4],
                         "answer": cells[5], "heard": cells[6], "fallback": cells[7] == "yes",
                         "one_question": cells[8].lower(), "says_answer_back": cells[9].lower(),
                         "under_20_words": cells[10].lower(), "makes_sense": cells[11].lower(),
                         "verdict": cells[12].lower(), "reason": cells[13]})
    defects = [r for r in rows if r["verdict"] == FAIL]
    named = re.findall(r"^- \*\*([A-Za-z0-9.-]+)\*\* \(", text, re.M)
    return {"rows": rows, "defects": defects, "named": named,
            "passed": sum(1 for r in rows if r["verdict"] == PASS),
            "not_judged": sum(1 for r in rows if r["verdict"] not in (PASS, FAIL))}


def log_lines_of(text: str | None) -> list[str]:
    """keel-cloud 293's two log lines, from the cloud's log text (the project id and the reason, never the words)."""
    out = []
    for raw in (text or "").splitlines():
        for mark in (SPOKEN_LOG, FALLBACK_LOG):
            if mark in raw:
                out.append(raw[raw.index(mark):].strip())
    return out
