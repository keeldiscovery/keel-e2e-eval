"""Spec 157 FR-3: the one run's report -- `runs/157/<cloud sha>-<web sha>/report.md`, every leg with every named check,
a failure naming its screen and its view, and the stack's log scan (no HeyGen, no OpenAI, no Anthropic host contacted).
Spec 158 FR-6: *The beats* -- every conversation the founder's legs told, beat by beat: the question Keel asked, how
much was said, what Keel read back, the red crosses (or the ticks and crosses), the orb's states and where it went.
Spec 158b: *The drawn story* -- every story measured while it played (the founder's on a desktop and a phone, the
stranger's story card on a phone): the three verdicts, the numbers, and every text found on a drawn element.
Spec 158c: *The turn* -- every conversation's hand-overs as keel-web 249 makes them plain: the chime counted once per
hand-over, the state line in the frame the orb first listens, the microphone open, and the guide sheets met (one film).

Spec 159: *The orb* -- every link the stranger's legs walked on the one player (keel-web 253 on keel-cloud 267): the
orb's links (by voice, the story's chip said, the microphone refused) and the face's: what the stage did in order (the
film first, then the opening), the orb's states through each answer, how each question was answered and what the sheet
held, what an orb link must never draw (a typed box, the voice bar, *Read and tap*), and the response.

Spec 160: *The orb* becomes *The two speakers* -- one row a study a speaker (the orb's voice link, the face's link, walked
alike): the walk's steps in order, the speaker's size at each, and the same-walk verdict (where the two part, by step);
then each link walked, as 159 kept it.

Spec 161: *The two speakers* becomes *The three surfaces* -- one row a study a surface (the orb, the face, the Copilot
card): where its record came from (the link as served, the call's script, or keel-web 258's walk), the steps in order,
the gate's words, and the one-script verdict (where the three part, by step and surface); spec 160's two-speaker rows
stay under it. And *The founder's seven beats* -- every story told: how (on the screens, or on the wire where keel-web
257 is not in the checkout), the board's seven rows as served, the verdict line served and heard, the film's pain scene.

Pure functions over the legs and a log's text, so `tests/test_three_views_157.py` holds them with no stack.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

#: The vendors a paid run would reach: their hosts, and the adapters keel-cloud logs when one is used.
VENDOR_HOSTS = ("api.heygen.com", "api.openai.com", "api.anthropic.com")
VENDOR_MARKS = ("HeyGenRenderer", "OpenAiTranscriber", "OpenAiSpeech", "AnthropicMessagesExecutor", "KeelsAiClassifier")
#: keel-cloud 259 `KeelVoice`: every clip made carries its measured cost -- the fake's is 0.
SPEECH_LINE = re.compile(r"speech clip made: .*?cost_micro_usd=(\d+)")


def log_scan(text: str | None) -> dict:
    """The cloud log of the run's window, read for a vendor reached: any vendor host or paid adapter named, and the
    speech clips' measured cost (FakeSpeech: 0 each). `None` text (the remote profile: no log here) is not measured."""
    if text is None:
        return {"measured": False, "why": "no keel-cloud log on this profile (the remote twin's is the coordinator's)"}
    hosts = {h: text.count(h) for h in VENDOR_HOSTS}
    marks = {m: text.count(m) for m in VENDOR_MARKS}
    costs = [int(c) for c in SPEECH_LINE.findall(text)]
    return {"measured": True, "hosts": hosts, "adapters": marks, "speech_clips": len(costs),
            "speech_cost_micro_usd": sum(costs),
            "clean": not any(hosts.values()) and not any(marks.values()) and sum(costs) == 0}


def scan_line(scan: dict) -> str:
    if not scan.get("measured"):
        return f"Log scan: not measured -- {scan.get('why')}."
    if scan.get("clean"):
        return (f"Log scan: no HeyGen, no OpenAI, no Anthropic host contacted (0 of {', '.join(VENDOR_HOSTS)}; no paid "
                f"adapter named); {scan.get('speech_clips', 0)} Keel AI clips made, every one FakeSpeech at 0 µUSD.")
    return ("Log scan: A VENDOR WAS REACHED -- hosts " + json.dumps(scan.get("hosts")) + ", adapters "
            + json.dumps(scan.get("adapters")) + f", speech cost {scan.get('speech_cost_micro_usd')} µUSD.")


def leg_line(leg) -> str:
    why = f" -- {leg.why}" if leg.why and leg.status != "green" else ""
    return f"| {leg.id} | {leg.title} | **{leg.status}**{why} | {leg.seconds:g} s |"


def _cell(text, n: int = 160) -> str:
    words = " ".join(str(text if text is not None else "").split()).replace("|", "/")
    return words if len(words) <= n else words[: n - 3] + "..."


def beats_markdown(told: list[dict] | None) -> list[str]:
    """Spec 158 FR-6: one table a conversation -- beat, question, said (characters), readback, crosses (or ticks and
    crosses), the orb's states, where the beat went."""
    if not told:
        return []
    out = ["## The beats (spec 158)", ""]
    for one in told:
        out += [f"### {one.get('label')} -- `{str(one.get('project') or '')[:8]}`", "",
                "| Beat | Question | Said | Readback | Crosses | Orb | Next |", "|---|---|---|---|---|---|---|"]
        for b in one.get("beats") or []:
            put = b.get("put") or {}
            said = (put.get("sent") or {}).get("text") or ""
            body = put.get("body") or {}
            readback = body.get("readback")
            marks = (b.get("readback") or {}).get("marks") or []
            crosses = ("; ".join(f"{'✓' if m.get('mark') == 'tick' else '×'} {m.get('text')}" for m in marks) if marks
                       else "; ".join((b.get("readback") or {}).get("limits") or []))
            if b.get("correction"):
                readback = f"{readback} -- then *{((b['correction'].get('sent') or {}).get('text'))}*: " \
                           f"{(b['correction'].get('body') or {}).get('readback')}"
            out.append(f"| {b.get('turn')} | {_cell((b.get('asked') or {}).get('question'), 70)} | "
                       f"{len(said)} chars | {_cell(readback, 200)} | {_cell(crosses, 200)} | "
                       f"{' > '.join(b.get('orb') or [])} | {b.get('next') or '-'} |")
        out.append("")
    return out


def _yes(ok) -> str:
    return "-" if ok is None else ("yes" if ok else "**no**")


def _box(b) -> str:
    return f"{b.get('w')}x{b.get('h')}" if isinstance(b, dict) and b.get("w") is not None else "-"


def drawn_story_markdown(fits: list[dict] | None) -> list[str]:
    """Spec 158b: one row a story measured -- where and on what, the three verdicts, the frame, the person's height
    over the frame's, the pictograms, the longest spoken line in rows; then every overlap, and every moment it did not
    fit, by name."""
    if not fits:
        return []
    out = ["## The drawn story (spec 158b)", "",
           "| Story | Where | View | No text on the drawing | Fits on a phone | Line at most 3 rows | Frame | Person / frame "
           "| Pictograms | Line (rows, font / line height) | Reads |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for f in fits:
        m = f.get("measured") or {}
        v = f.get("verdicts") or {}
        n = m.get("numbers") or {}
        lines = m.get("lines") or {}
        most = max(lines.values(), key=lambda line: line.get("rows") or 0) if lines else {}
        pictos = ", ".join(_box(p) for p in (n.get("pictograms") or [])[:6]) or "-"
        line = f"{most.get('rows')} rows, {most.get('font')} / {most.get('line_height')}" if most else "-"
        out.append(f"| {_cell(f.get('label'), 60)} | {_cell(f.get('where'), 50)} | {f.get('view')} | "
                   f"{_yes(v.get('drawn'))} | {_yes(v.get('fits')) if f.get('phone') else '-'} | {_yes(v.get('rows'))} | "
                   f"{_box(n.get('frame'))} | {n.get('person_ratio') if n.get('person_ratio') is not None else '-'} | "
                   f"{pictos} | {line} | {m.get('samples', 0)}{'' if m.get('played') else ' (never seen playing)'} |")
    out.append("")
    for f in fits:
        m = f.get("measured") or {}
        overlaps = m.get("overlaps") or []
        unfit = (m.get("unfit") or []) if f.get("phone") else []
        long = {t: line for t, line in (m.get("lines") or {}).items() if (line.get("rows") or 0) > 3}
        if f.get("phone") and m.get("page_scrolls"):
            out_vp = ((m.get("numbers") or {}).get("viewport") or {}).get("h")
            footer = f"- the page is {m['page_scrolls']} px tall on a {out_vp} px screen: the site's footer under the story " \
                     "(the story itself fits)"
        else:
            footer = None
        if not (overlaps or unfit or long or footer):
            continue
        out += [f"### {f.get('label')} -- {f.get('view')}", ""]
        for o in overlaps:
            out.append(f"- text on the drawing: *{_cell(o.get('text'), 80)}* over `{o.get('drawn')}` ({o.get('kind')}); "
                       f"text {json.dumps(o.get('text_box'))}, drawn {json.dumps(o.get('drawn_box'))}")
        for u in unfit:
            out.append(f"- does not fit: {', '.join(u.get('what') or [])}; band {json.dumps(u.get('band'))}, frame "
                       f"{json.dumps(u.get('frame'))}, line {json.dumps(u.get('line'))}, document {json.dumps(u.get('doc'))}")
        for text, line in long.items():
            out.append(f"- {line.get('rows')} rows: *{_cell(text, 120)}*")
        if footer:
            out.append(footer)
        out.append("")
    return out


def turn_markdown(turns: list[dict] | None) -> list[str]:
    """Spec 158c: one row a conversation -- the hand-overs, the chimes, one each, the state lines at the hand-over, the
    microphone open; the sheets met on the conversation's routes, the most at once, the guide seen after."""
    if not turns:
        return []
    out = ["## The turn (spec 158c, keel-web 249)", "",
           "| Conversation | Hand-overs | Chimes | One each | *Your turn.* at the hand-over | Mic open | Opener on | "
           "Welcome on | Sheets at once | Guide seen after |", "|---|---|---|---|---|---|---|---|---|---|"]
    for t in turns:
        v = t.get("chime") or {}
        sh = t.get("sheets") or {}
        lines = sorted({str(x.get("line")) for x in v.get("lines") or []})
        guide = t.get("guide")
        seen = (f"welcome {_yes(guide.get('welcomeSeen'))}, openers {', '.join(guide.get('openersSeen') or []) or '-'}"
                if guide else "-")
        out.append(f"| {_cell(t.get('label'), 50)} | {v.get('hand_overs', '-')} | {v.get('chimes', '-')} | "
                   f"{_yes(v.get('one_each'))} | {_yes(v.get('your_turn'))} ({_cell('; '.join(lines), 90)}) | "
                   f"{_yes(v.get('mic_open'))} | {len(sh.get('opener_on') or [])} | {len(sh.get('welcome_on') or [])} | "
                   f"{sh.get('most_at_once', '-')} | {seen} |")
    out.append("")
    for t in turns:
        v = t.get("chime") or {}
        if v.get("stray") or v.get("listening_without_mic") or (v.get("got") != v.get("want")):
            out += [f"### {t.get('label')}", "",
                    f"- chimes at the hand-overs {v.get('got')}, wanted {v.get('want')}",
                    f"- counted off a hand-over: `{json.dumps(v.get('stray'))[:400]}`",
                    f"- listening with the microphone shut: `{json.dumps(v.get('listening_without_mic'))[:400]}`", ""]
    return out


def speaker_rows(walks: dict | None, verdicts: dict | None) -> list[dict]:
    """Spec 160 FR-8: one row a study a speaker -- `{study, speaker, steps, verdict}` -- from the run's walks
    (`{study: {ORB | AVATAR: steps}}`) and verdicts (`{study: verdict}`)."""
    rows = []
    for study, by in (walks or {}).items():
        for speaker in ("ORB", "AVATAR"):
            if speaker in by:
                rows.append({"study": study, "speaker": speaker, "steps": by[speaker],
                             "verdict": (verdicts or {}).get(study)})
    return rows


def _verdict(v: dict | None) -> str:
    if not v or v.get("same") is None:
        return "not compared" + (f" ({v.get('why')})" if v and v.get("why") else "")
    if v.get("same"):
        return f"**same** ({v.get('steps')} steps)"
    return (f"**parts at step {int(v.get('at') or 0) + 1}**: orb `{(v.get('orb') or {}).get('step')}`, face "
            f"`{(v.get('face') or {}).get('step')}` ({', '.join(v.get('differs') or [])})")


def surface_rows(surfaces: dict | None, verdicts: dict | None) -> list[dict]:
    """Spec 161 FR-12: one row a study a surface a kind (`wire` / `walked`) -- `{study, kind, surface, source, steps,
    gate, verdict}` -- from the run's records (`{study: {kind: {surface: {record, source}}}}`) and verdicts
    (`{study: {kind: verdict}}`)."""
    rows = []
    for study, kinds in (surfaces or {}).items():
        for kind in ("wire", "walked"):
            for surface in ("orb", "face", "card"):
                kept = ((kinds or {}).get(kind) or {}).get(surface)
                if not kept:
                    continue
                record = kept.get("record") or []
                rows.append({"study": study, "kind": kind, "surface": surface, "source": kept.get("source"),
                             "steps": [r.get("step") for r in record],
                             "gate": next((r.get("words") for r in record if r.get("step") in ("gate", "check")), None),
                             "verdict": ((verdicts or {}).get(study) or {}).get(kind)})
    return rows


def _script_verdict(v: dict | None) -> str:
    if not v or v.get("same") is None:
        return "not compared" + (f" ({', '.join(v.get('missing') or [])} missing)" if v and v.get("missing") else "")
    if v.get("same"):
        return f"**one script** ({v.get('steps')} steps)"
    return (f"**parts at step {int(v.get('at') or 0) + 1}** (`{v.get('step')}`) on the {v.get('surface')}: "
            f"{', '.join(v.get('differs') or [])}")


def surfaces_markdown(rows: list[dict] | None) -> list[str]:
    """Spec 161 FR-12: *The three surfaces* -- one row a study a surface: the record's source, the steps, the gate's
    words, the verdict; where they part, both records at that step."""
    if not rows:
        return []
    out = ["## The three surfaces (spec 161, 162; keel-cloud 269 FR-8, 270 FR-6, 272 FR-5; keel-web 258, 260)", "",
           "| Study | Read | Surface | Source | Steps, in order | The gate's (the check's) words | One script |",
           "|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['study']} | {r['kind']} | {r['surface']} | {_cell(r.get('source'), 40)} | "
                   f"{_cell(' > '.join(str(x) for x in r.get('steps') or []), 200)} | {_cell(r.get('gate'), 60) or '-'} | "
                   f"{_script_verdict(r.get('verdict'))} |")
    out.append("")
    seen = set()
    for r in rows:
        v = r.get("verdict") or {}
        key = (r["study"], r["kind"])
        if v.get("same") is False and key not in seen:
            seen.add(key)
            surface = v.get("surface")
            out += [f"### {r['study']} ({r['kind']}): where the surfaces part", "",
                    f"- step {int(v.get('at') or 0) + 1} (`{v.get('step')}`), {', '.join(v.get('differs') or [])}",
                    f"- orb: `{json.dumps(v.get('orb'), default=str)[:600]}`",
                    f"- {surface}: `{json.dumps(v.get(f'{surface}_record'), default=str)[:600]}`", ""]
    return out


def founder_beats_markdown(founder: list[dict] | None) -> list[str]:
    """Spec 161 FR-12: *The founder's seven beats* -- one block a story told: how it was told, the beats answered, the
    board's seven rows as served, the verdict line served, the film's question heard (spec 170), the film's seven
    scenes."""
    if not founder:
        return []
    out = ["## The founder's seven beats (spec 161; keel-cloud 268-269, keel-web 257)", ""]
    for f in founder:
        board = f.get("board") or {}
        heard = f.get("film_heard") or {}
        scenes = f.get("scenes") or {}
        out += [f"### {f.get('label')} -- `{str(f.get('project') or '')[:8]}` ({'on the wire' if f.get('wire') else 'on the screens'})",
                "", f"- beats: {', '.join(str(b) for b in f.get('beats') or [])}" +
                (f"; beat 3 {f.get('telling')}" if f.get('telling') else "")]
        for row in ("who", "job", "when", "today", "limits", "cost", "otherTasks"):
            value = board.get(row)
            out.append(f"- {row}: {_cell('; '.join(value) if isinstance(value, list) else value, 160) or '-'}")
        out.append(f"- verdict line served: {_cell(f.get('verdictLine'), 200) or '-'}")
        out.append("- the film's question heard: " + (f"*{_cell(heard.get('asked'), 200)}*, answered {heard.get('answered')}"
                                                      if heard.get("asked") else "not on the screens"
                                                      if f.get("wire") else "**not drawn**"))
        if scenes:
            out.append(f"- the film: {scenes.get('scenes')} scenes, the pain at {scenes.get('pain_at')}, costLine "
                       f"{'= the seventh line' if (scenes.get('parts') or {}).get('costLine is its line') else '**differs**'}, "
                       f"{scenes.get('clips')} clips")
        out.append("")
    return out


def founders_solution_markdown(solution: dict | None, films: list[dict] | None = None,
                                first_question: dict | None = None) -> list[str]:
    """Spec 162 FR-11: *The founder's solution* -- the board's six rows as served, the film's chapters (each film
    built), the verdict line and the pilot answer heard; then the time to the first question on the solution link."""
    if not solution and not films and not first_question:
        return []
    out = ["## The founder's solution (spec 162; keel-cloud 271-273, keel-web 259)", ""]
    if solution:
        idea = solution.get("idea") or {}
        after = solution.get("after") or {}
        brand = idea.get("brand") or {}
        out += [f"### {solution.get('label')} -- `{str(solution.get('project') or '')[:8]}`", "",
                f"- product: {brand.get('name')} -- {_cell(brand.get('tagline'), 80) or '-'} ({brand.get('colour')})",
                "- with it: " + _cell("; ".join(f"{w.get('step')} ({'they' if w.get('by') == 'PERSON' else brand.get('name')})"
                                                for w in idea.get("workflow") or []), 240),
                "- before that: " + (_cell("; ".join(idea.get("setup") or []), 160) if idea.get("setup")
                                     else "Nothing to set up." if idea.get("setupNone") else "-"),
                f"- what it does: {_cell(idea.get('statement'), 240) or '-'}",
                "- in the way: " + _cell("; ".join(f"{'✓' if a.get('solved') else '×'} {a.get('limit')}"
                                                   for a in idea.get("limitAnswers") or []), 240),
                f"- what they get: {_cell(idea.get('joy'), 120) or '-'}",
                f"- verdict line served: {_cell(idea.get('verdictLine'), 200) or '-'}",
                "- the film's question heard: " + (f"*{_cell((after.get('film') or {}).get('asked'), 200)}*"
                                                   if (after.get("film") or {}).get("asked") else "**not drawn**"),
                f"- pilot ask heard: *{_cell((after.get('pilot') or {}).get('ask'), 160) or '-'}* -- answered yes, "
                f"`PUT idea/pilot` {((after.get('pilot') or {}).get('put') or {}).get('status')}, pilot now "
                f"{idea.get('pilot')}", ""]
    for f in films or []:
        v = f.get("verdict") or {}
        bad = [k for k, ok in (v.get("parts") or {}).items() if not ok]
        out.append(f"- the film ({f.get('label')}): {v.get('scenes')} scenes, chapters {' > '.join(v.get('chapters') or [])}"
                   f", {v.get('clips')} clips" + (f"; **not held: {', '.join(bad)}**" if bad else "; every part held"))
    if films:
        out.append("")
    if first_question:
        out += ["### The time to the first question on the solution link (D6: recorded, never asserted)", ""]
        for view, t in first_question.items():
            how = t.get("parts") if isinstance(t.get("parts"), str) else f"by the cloud's count, {t.get('parts')}"
            out.append(f"- {view}: {t.get('seconds')} s ({how}; `minutes` served {t.get('minutes served')})")
        out.append("")
    return out


def orb_markdown(orbs: list[dict] | None, speakers: list[dict] | None = None) -> list[str]:
    """Spec 160 FR-8 (it was 159's *The orb*): *The two speakers* -- one row a study a speaker: the walk's steps, the
    sizes, the same-walk verdict; where the two part, both records at that step. Then each link walked on the one player
    (159's blocks): the stage in order, the orb's runs, the answers, what was never to be drawn, the response."""
    if not orbs and not speakers:
        return []
    out = ["## The two speakers (spec 160, keel-web 256 on keel-cloud 267; under the three surfaces since spec 161)", ""]
    if speakers:
        from harness import story_screens as ss    # noqa: PLC0415
        out += ["| Study | Speaker | Steps, in order | Sizes (L large, S small) | Words lit (asked steps) | Same walk |",
                "|---|---|---|---|---|---|"]
        for r in speakers:
            steps = r.get("steps") or []
            worded = [s for s in steps if s.get("words")]
            lit = sum(1 for s in worded if s.get("lit_first"))
            out.append(f"| {r.get('study')} | {r.get('speaker')} | {_cell(' > '.join(s.get('step') for s in steps), 400)} | "
                       f"{_cell(ss.sizes_line(steps), 200)} | {lit} of {len(worded)} lit from the first word"
                       f"{'; all lit at the end on ' + str(sum(1 for s in worded if s.get('lit_max') == len(str(s.get('words')).split()))) if worded else ''} | "
                       f"{_verdict(r.get('verdict'))} |")
        out.append("")
        parted = {r.get("study"): r.get("verdict") for r in speakers
                  if r.get("verdict") and r["verdict"].get("same") is False}
        for study, v in parted.items():
            out += [f"### {study}: where the two speakers part", "",
                    f"- step {int(v.get('at') or 0) + 1} (orb {v.get('orb_steps')} steps, face {v.get('face_steps')})",
                    f"- orb: `{json.dumps(v.get('orb'), default=str)[:600]}`",
                    f"- face: `{json.dumps(v.get('face'), default=str)[:600]}`", ""]
    if not orbs:
        return out
    out += ["### The links walked", "",
            "| Study | Link | Stage, in order | Orb through the answers | Typed boxes | Voice bar / Read and tap | Response |",
            "|---|---|---|---|---|---|---|"]
    for o in orbs:
        never = o.get("never") or {}
        r = o.get("response") or {}
        out.append(f"| {o.get('study')} | {_cell(o.get('link'), 40)} | {_cell(' > '.join(o.get('stage') or []), 120)} | "
                   f"{_cell('; '.join((o.get('orb') or [])[:4]), 140)} | {len(never.get('typed') or [])} | "
                   f"{'**drawn**' if never.get('voice_bar') else 'none'} / {'**drawn**' if never.get('read_and_tap') else 'none'} | "
                   f"{r.get('status', '-')} {r.get('format') or ''} {r.get('anchorChip') or ''} "
                   f"({r.get('answers', 0)} answers) |")
    out.append("")
    for o in orbs:
        out += [f"#### {o.get('study')} · {o.get('link')}", ""]
        for film in o.get("films") or []:
            kind, first, hand = (list(film) + [None, None, None])[:3]
            out.append(f"- film `{kind}`{' (first)' if first else ''}: hand-over line {_cell(hand, 80) or '-'}")
        for q, said, lit in o.get("answers") or []:
            out.append(f"- *{_cell(q, 70)}* -- {_cell(said, 70)}" + (f" -> held `{_cell(lit, 70)}`" if lit else ""))
        for t in (o.get("never") or {}).get("typed") or []:
            out.append(f"- typed box `{t.get('typed')}` on *{_cell(t.get('question'), 70)}* ({t.get('phase')})")
        if o.get("block"):
            out.append(f"- {_cell(o.get('block'), 200)}")
        out.append("")
    return out


def report_markdown(legs, meta: dict, scan: dict, beats: list[dict] | None = None,
                    fits: list[dict] | None = None, turns: list[dict] | None = None,
                    orbs: list[dict] | None = None, speakers: list[dict] | None = None,
                    surfaces: list[dict] | None = None, founder: list[dict] | None = None,
                    solution: dict | None = None) -> str:
    """The report: the head (shas, profile, the run's bundle), the table of legs, each leg's checks, then the beats."""
    out = [f"# Spec 157 / 158 / 159 / 160 / 161 / 162 -- the three views (the orb, the face, the copilot) on the four "
           "questions and the solution, end to end (one run)", "",
           f"- contract read: `x-keel-contract` {meta.get('contract', '-')}",
           f"- keel-cloud `{meta.get('cloud')}` · keel-web `{meta.get('web')}` · keel-e2e-eval `{meta.get('eval')}`",
           f"- profile `{meta.get('profile')}` · started {meta.get('started')} · {meta.get('seconds', 0):g} s",
           f"- bundle `{meta.get('bundle')}`", f"- {scan_line(scan)}", "",
           "| Leg | What | Result | Time |", "|---|---|---|---|"]
    out += [leg_line(leg) for leg in legs]
    green = sum(1 for leg in legs if leg.status == "green")
    out += ["", f"**{green} of {len(legs)} legs green.**", ""]
    for leg in legs:
        out += [f"## {leg.id} -- {leg.title}", "", f"Result: **{leg.status}**" + (f" -- {leg.why}" if leg.why else ""), ""]
        for note in leg.notes:
            out.append(f"- note: {note}")
        for c in leg.checks:
            mark = "ok" if c.ok else "FAILED"
            where = f" (screen: {c.screen}; view: {c.view})"
            line = f"- [{mark}] {c.name}{where}"
            if not c.ok:
                line += f"\n  - got: `{json.dumps(c.detail, default=str)[:900]}`"
            out.append(line)
        out.append("")
    out += founder_beats_markdown(founder)
    out += founders_solution_markdown(*(solution or {}).get("args", ()) ) if solution else []
    out += beats_markdown(beats)
    out += drawn_story_markdown(fits)
    out += turn_markdown(turns)
    out += surfaces_markdown(surfaces)
    out += orb_markdown(orbs, speakers)
    return "\n".join(out).rstrip() + "\n"


def write_report(path: Path, legs, meta: dict, scan: dict, beats: list[dict] | None = None,
                 fits: list[dict] | None = None, turns: list[dict] | None = None,
                 orbs: list[dict] | None = None, speakers: list[dict] | None = None,
                 surfaces: list[dict] | None = None, founder: list[dict] | None = None,
                 solution: dict | None = None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report_markdown(legs, meta, scan, beats, fits, turns, orbs, speakers, surfaces, founder, solution),
                    encoding="utf-8")
    return path


# ------------------------------------------------------------------------------------------------ spec 176 (FR-3)

def no_sayer_markdown(walks: list[dict] | None, cap: int | None = None) -> list[str]:
    """Spec 176 FR-3: *The No-sayer walked* -- per walk: the windows said on the wire, the cloud's log items, the
    follow-ups asked, the timeline's parts, the answers block's rows, the audio tab's chips, the answers tab's rows and
    the mark pressed; the cap named (`MAX_FOLLOW_UPS`) for the founder's decision."""
    if not walks:
        return []
    out = ["## The No-sayer walked (spec 176; keel-cloud 292, keel-web 291)", ""]
    if cap is not None:
        out += [f"- **MAX_FOLLOW_UPS = {cap}** (keel-cloud `InterviewService.MAX_FOLLOW_UPS`, 270 FR-2): at most two whys "
                "an interview -- the founder's decision whether a third is ever asked.", ""]
    for n, w in enumerate(walks, 1):
        popup = w.get("popup") or {}
        out += [f"### Walk {n}: {w.get('who')}", "",
                f"- link `{w.get('url')}` · invitation `{w.get('invitation')}`",
                f"- owed {w.get('owed')} · asked {w.get('asked')} · past the cap {w.get('past_the_cap') or 'none'}",
                f"- windows said on the wire: `{w.get('windows_said')}`"
                + (f" -- faults: {w.get('window_faults')}" if w.get("window_faults") else ""),
                f"- the cloud's log items: `{w.get('log_items')}`",
                f"- the timeline's parts: " + ", ".join(f"`{p.get('kind')}`" + (f" ({p.get('dimension')})"
                                                                                if p.get('kind') == 'follow_up' else "")
                                                        for p in w.get("parts") or []),
                f"- the answers block (`interview.followUps`): " + "; ".join(
                    f"{r.get('dimension')}: *{_cell(r.get('question'), 90)}* -> *{_cell(r.get('text'), 90)}* "
                    f"(apart {r.get('apart')})" for r in w.get("follow_ups") or []),
                f"- `interview.items`: {w.get('items')} · kept: {w.get('kept')} · audio/story/1: {w.get('audio_story_1')}",
                f"- the audio tab opened on `{popup.get('opened_on')}`; the chips: {popup.get('chips')}; "
                f"the kept answers fetched: {sorted(set(popup.get('audio_asked') or []))}",
                f"- the answers tab: " + "; ".join(f"`{r.get('dimension')}` n={r.get('n')} mark={r.get('mark')}: "
                                                   f"*{_cell(r.get('text'), 140)}*" for r in popup.get("rows") or [])
                + f" · after the gate row: `{popup.get('after_gate')}` · in the Importance block: "
                  f"{popup.get('importance_rows')} · story row drawn: {popup.get('story_row')} · marks: {popup.get('marks')}",
                f"- the first mark pressed: {popup.get('pressed')}", ""]
    return out


def no_sayer_report_markdown(legs, meta: dict, scan: dict, walks: list[dict] | None, cap: int | None) -> str:
    out = ["# Spec 176 -- the No-sayer walked (keel-cloud 292 / keel-web 291, contract 103), one run", "",
           f"- contract read: `x-keel-contract` {meta.get('contract', '-')}",
           f"- keel-cloud `{meta.get('cloud')}` · keel-web `{meta.get('web')}` · keel-e2e-eval `{meta.get('eval')}`",
           f"- profile `{meta.get('profile')}` · started {meta.get('started')} · {meta.get('seconds', 0):g} s",
           f"- bundle `{meta.get('bundle')}`", f"- {scan_line(scan)}", "",
           "| Leg | What | Result | Time |", "|---|---|---|---|"]
    out += [leg_line(leg) for leg in legs]
    out += [""]
    for leg in legs:
        out += [f"## {leg.id} -- {leg.title}", "", f"Result: **{leg.status}**" + (f" -- {leg.why}" if leg.why else ""), ""]
        for note in leg.notes:
            out.append(f"- note: {note}")
        for c in leg.checks:
            mark = "ok" if c.ok else "FAILED"
            line = f"- [{mark}] {c.name} (screen: {c.screen}; view: {c.view})"
            if not c.ok:
                line += f"\n  - got: `{json.dumps(c.detail, default=str)[:900]}`"
            out.append(line)
        out.append("")
    out += no_sayer_markdown(walks, cap)
    return "\n".join(out).rstrip() + "\n"


def write_no_sayer_report(path: Path, legs, meta: dict, scan: dict, walks: list[dict] | None, cap: int | None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(no_sayer_report_markdown(legs, meta, scan, walks, cap), encoding="utf-8")
    return path
