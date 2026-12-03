"""Spec 180 (FR-2, FR-3, FR-5): the story read back-test -- `make story-reads`.

The founder, 2026-11-30: *"we need to backtest it ... generate a founder's methodology and its limitation, pick some YC
scenarios, create some synthetic users, and see if our backtesting is working correctly."* The 27 stories of
`fixtures/story-reads/` (the demo's five dock recordings, four payroll personas, three YC-shaped boards -- restaurant
food cost, clinic prior authorisation, construction lien waivers -- with six synthetic strangers each) are read the way
keel-cloud reads a story (the EXPERIENCE_READ reading: the request built by the cloud's OWN classes through
`evals/tools/story_read_request/StoryReadRequest.java`, compiled against the keel-cloud sibling's
`build/classes/java/main` -- `ExecutorPrompt.SYSTEM_PROMPT`, `ExecutorPrompt.render`, `StoryContracts.contract
(EXPERIENCE_READ)`, `EnvelopeSchema.of`, `InferenceCharge.EXPERIENCE_READ.maxTokens()`; the instruction
`experience-read.md` read from the sibling at the sha the run names), N times each (3 unless `N=`), on Sonnet 5.5 at
effort medium through the Messages API in the executor's shape (adaptive thinking, the `StructuredOutput` tool
offered, `tool_choice` unset, 120 s). Each read is scored against `expected.json` (way, hit, own, pain) and the plan the
cloud WOULD make from it (`harness/story_plan.py`, keel-cloud 298's `StoryFollowUps.plan` rule for rule) is held to the
RULES and to the expected kinds. The sheet: `runs/<stamp>-story-reads/story-reads.md`.

PASS iff every RULE check holds on every read -- never a board limitation question where `way_match` is differs; the
way alone where `way` is null on round one; nothing on round two where `way` is still null; the way question only
where differs and `own_limits` is empty, and then well-formed by the guard -- AND prose is 0 AND p90 <= 4 s AND way >=
95 % AND pain >= 95 % AND hit >= 80 % AND own >= 80 %. A FAIL names the case and the rule, never scored around.

`DRY=1` builds and prints every request and calls nothing. The key is `ANTHROPIC_API_KEY` (or `KEEL_ANTHROPIC_API_KEY`)
in the shell -- read into the header alone, never echoed, never written. Money: ONE run of 81 reads is about $2 at list
price; nothing else here is paid (no judge, no stack, no film).
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import glob
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
from pathlib import Path

from harness import story_plan as sp
from harness.evidence import RUNS_DIR, _git_info
from stack.config import REPO_ROOT, load_config

FIXTURES = REPO_ROOT / "fixtures" / "story-reads"
EXPECTED = FIXTURES / "expected.json"
#: Spec 181 FR-4 (keel-cloud 308 FR-1): the boards by topic -- one topic per row of each board, the person beside it.
TOPICS = FIXTURES / "topics.json"
DUMP_SOURCE = REPO_ROOT / "evals" / "tools" / "story_read_request" / "StoryReadRequest.java"
#: Spec 181: the board by topic, compiled beside the dump class only against a keel-cloud carrying `TOPICS_CONTRACT`.
TOPICS_SOURCE = REPO_ROOT / "evals" / "tools" / "story_read_request" / "StoryReadTopics.java"
TOPICS_CONTRACT = 114
DUMP_CLASS = "keel.eval.story.StoryReadRequest"
#: Where keel-cloud keeps the instruction and its compiled classes (`./gradlew --offline compileJava`).
INSTRUCTION = Path("src/main/resources/keel/inference-instructions/experience-read.md")
CLASSES = Path("build/classes/java/main")
PLAN_CLASS = CLASSES / "com/keeldiscovery/cloud/application/StoryFollowUps.class"
#: The jars the cloud's prompt classes need beside its own classes (Jackson, from the Gradle cache).
JACKSON = ("jackson-annotations", "jackson-core", "jackson-databind")
GRADLE_CACHE = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1" / "com.fasterxml.jackson.core"
#: Spec 181: the board by topic loads `ExperienceReading`, whose registry needs the cloud's resources and these jars too
#: (the newest of each in the Gradle cache).
MORE_JARS = (("tools.jackson.core", "jackson-core"), ("tools.jackson.core", "jackson-databind"),
             ("org.slf4j", "slf4j-api"), ("org.springframework", "spring-core"),
             ("org.springframework", "spring-beans"), ("org.springframework", "spring-context"))
RESOURCES = Path("src/main/resources")
JAVA_SOURCES = Path("src/main/java")
#: Spec 181: `CLOUD=` / `--cloud`, else this variable, else stack.toml's keel-cloud.
CLOUD_ENV = "KEEL_CLOUD_DIR"

#: The reading's rung (keel-cloud's `reading` class on Sonnet 5.5 at medium: the executor's shape).
MODEL = "claude-sonnet-5-5"
EFFORT = "medium"
TOOL_NAME = "StructuredOutput"
RUNS = 3
TIMEOUT_S = 120
THREADS = 3
API_URL = "https://api.anthropic.com/v1/messages"
API_VERSION = "2026-10-21"
KEY_NAMES = ("ANTHROPIC_API_KEY", "KEEL_ANTHROPIC_API_KEY")
#: The API's list price for Sonnet 5.5 per million tokens (input, output) -- the sheet's dollars.
USD_PER_MTOK_IN, USD_PER_MTOK_OUT = 2.0, 10.0
SLUG = "story-reads"
SHEET_NAME = "story-reads.md"

#: FR-3: the gate.
MAX_P90_S = 4.0
MIN_WAY, MIN_PAIN, MIN_HIT, MIN_OWN = 0.95, 0.95, 0.80, 0.80
OVER_S = 8.0
#: FR-3: the baseline of 2026-11-30 (the instruction-level back-test keel-cloud 298 was written from), in the sheet's head.
BASELINE = ("81 reads, p50 2.1 s, p90 3.1 s, max 4.9 s, prose 0, way 81/81, pain 81/81, hit 72/81, own 72/81, plan 69/81 "
            "(the 12 are read judgement: a late return read as the person's own limitation, a limitation matched by "
            "meaning the expectation did not), rule checks 81/81, refused 1 (a limitation question the read did not "
            "write -> the fixed line)")
#: The four RULE checks, by name (FR-3).
RULE_NO_LIMIT_ON_ANOTHER_WAY = "never a board limitation question where way_match is differs"
RULE_WAY_ALONE = "the way alone where way is null on round one"
RULE_NOTHING_ON_ROUND_TWO = "nothing on round two where way is still null"
RULE_WAY_QUESTION = "the way question only where differs and own_limits is empty, and then well-formed by the guard"
RULES = (RULE_NO_LIMIT_ON_ANOTHER_WAY, RULE_WAY_ALONE, RULE_NOTHING_ON_ROUND_TWO, RULE_WAY_QUESTION)


class Refused(RuntimeError):
    """A reason to stop before the first call -- printed as one sentence, exit 2."""


# ----------------------------------------------------------------------------------------------- the fixtures

def load_cases(needle: str | None = None) -> dict[str, dict]:
    """The 27 contexts by case id (FR-1), narrowed to those whose id holds `needle`."""
    cases = {}
    for path in sorted(FIXTURES.glob("*.json")):
        if path.name in (EXPECTED.name, TOPICS.name):
            continue
        if needle and needle not in path.stem:
            continue
        cases[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return cases


def load_expected() -> dict[str, dict]:
    return json.loads(EXPECTED.read_text(encoding="utf-8"))


# ------------------------------------------------------------------------------------------------ the requests

def jackson_jars() -> list[Path]:
    """The newest jar of each Jackson artifact in the Gradle cache (the cloud's own dependency), or a refusal."""
    out = []
    for name in JACKSON:
        found = [Path(p) for p in glob.glob(str(GRADLE_CACHE / name / "*" / "*" / f"{name}-*.jar"))
                 if not p.endswith("-sources.jar") and not p.endswith("-javadoc.jar")]
        if not found:
            raise Refused(f"make story-reads refuses: no {name} jar under {GRADLE_CACHE} -- build keel-cloud once "
                          "(`./gradlew --offline compileJava`) so the Gradle cache holds its Jackson")
        out.append(max(found, key=lambda p: _version(p.parent.parent.name)))
    return out


def _version(text: str) -> tuple:
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.\-]", text))


def cloud_classes(keel_cloud: Path) -> Path:
    """The sibling's compiled main classes, current with its sources (a source newer than the newest class is a stale
    build: refused by name, so a run never measures a prompt the cloud no longer sends). Spec 181: the sources, not
    the HEAD commit's time, are the measure -- a commit made after the build that changed no source (a tasks.md, an
    AGENTS.md) leaves the classes current."""
    classes = keel_cloud / CLASSES
    plan_class = keel_cloud / PLAN_CLASS
    if not plan_class.is_file():
        raise Refused(f"make story-reads refuses: no {plan_class} -- run `./gradlew --offline compileJava` in "
                      f"{keel_cloud} (a read-only build)")
    if sources_newer(keel_cloud):
        raise Refused(f"make story-reads refuses: a source under {keel_cloud / JAVA_SOURCES} is newer than its classes "
                      f"-- run `./gradlew --offline compileJava` in {keel_cloud} first")
    return classes


def sources_newer(keel_cloud: Path) -> bool:
    """Whether a source under `src/main/java` is newer than the newest compiled class (a stale build)."""
    classes = list((keel_cloud / CLASSES).rglob("*.class"))
    if not classes:
        return True
    newest_class = max(p.stat().st_mtime for p in classes)
    return any(p.stat().st_mtime > newest_class for p in (keel_cloud / JAVA_SOURCES).rglob("*.java"))


def newest_jar(group: str, artifact: str) -> Path:
    cache = GRADLE_CACHE.parent / group / artifact
    found = [Path(p) for p in glob.glob(str(cache / "*" / "*" / f"{artifact}-*.jar"))
             if not p.endswith(("-sources.jar", "-javadoc.jar"))]
    if not found:
        raise Refused(f"make story-reads refuses: no {group}:{artifact} jar under {GRADLE_CACHE.parent} -- build "
                      "keel-cloud once (`./gradlew --offline compileJava`) so the Gradle cache holds it")
    return max(found, key=lambda p: _version(p.parent.parent.name))


def cloud_path(arg: str | None, env) -> Path:
    """Spec 181: the keel-cloud checkout -- `--cloud`, else `$KEEL_CLOUD_DIR`, else stack.toml's."""
    if arg:
        return Path(arg).expanduser().resolve()
    if (env.get(CLOUD_ENV) or "").strip():
        return Path(env[CLOUD_ENV]).expanduser().resolve()
    return Path(load_config(validate=False).keel_cloud)


def build_requests(keel_cloud: Path, cases: dict[str, dict], work: Path) -> dict[str, dict]:
    """Every case's request as the cloud builds it: the dump class compiled into `work/classes` against the sibling's
    classes, run once over the case files, its JSON read back (`{case: {system, prompt, envelope, max_tokens}}`)."""
    classes = cloud_classes(keel_cloud)
    instruction = keel_cloud / INSTRUCTION
    if not instruction.is_file():
        raise Refused(f"make story-reads refuses: no instruction at {instruction}")
    javac, java = shutil.which("javac"), shutil.which("java")
    if not javac or not java:
        raise Refused("make story-reads refuses: no javac/java on PATH (JDK 21, the cloud's)")
    cp = os.pathsep.join([str(classes), str(keel_cloud / RESOURCES)] + [str(j) for j in jackson_jars()]
                         + [str(newest_jar(g, a)) for g, a in MORE_JARS])
    out = work / "classes"
    out.mkdir(parents=True, exist_ok=True)
    by_topic = TOPICS.is_file() and (contract_of(keel_cloud) or 0) >= TOPICS_CONTRACT
    sources = [str(DUMP_SOURCE)] + ([str(TOPICS_SOURCE)] if by_topic else [])
    done = subprocess.run([javac, "-cp", cp, "-d", str(out)] + sources, capture_output=True, text=True,
                          timeout=120)
    if done.returncode != 0:
        raise Refused(f"make story-reads refuses: the dump class did not compile against {classes}: "
                      f"{done.stderr.strip()[-600:]}")
    files = [str(FIXTURES / f"{case}.json") for case in cases]
    topics = ["--topics", str(TOPICS)] if by_topic else []
    done = subprocess.run([java, "-cp", f"{cp}{os.pathsep}{out}", DUMP_CLASS] + topics + [str(instruction)] + files,
                          capture_output=True, text=True, timeout=300)
    if done.returncode != 0:
        raise Refused(f"make story-reads refuses: the dump class failed: {done.stderr.strip()[-600:]}")
    requests = json.loads(done.stdout)
    missing = [c for c in cases if c not in requests]
    if missing:
        raise Refused(f"make story-reads refuses: no request built for {missing}")
    return requests


def contract_of(keel_cloud: Path) -> int | None:
    """The contract the sibling's `canon/openapi-v2.yaml` carries (`x-keel-contract`), or None."""
    openapi = keel_cloud / "canon" / "openapi-v2.yaml"
    if not openapi.is_file():
        return None
    m = re.search(r"x-keel-contract: (\d+)", openapi.read_text(encoding="utf-8"))
    return int(m.group(1)) if m else None


def body_of(request: dict) -> dict:
    """The Messages body in the executor's shape (`AnthropicMessagesExecutor`): the model, the charge's max_tokens,
    the system, the prompt as the one user turn, the `StructuredOutput` tool with the envelope as its schema, adaptive
    thinking with no budget, `output_config.effort` explicit, no `tool_choice`."""
    return {"model": MODEL, "max_tokens": int(request["max_tokens"]), "system": request["system"],
            "messages": [{"role": "user", "content": request["prompt"]}],
            "tools": [{"name": TOOL_NAME, "input_schema": request["envelope"]}],
            "thinking": {"type": "adaptive"}, "output_config": {"effort": EFFORT}}


# ----------------------------------------------------------------------------------------------------- the call

def read_once(body: dict, key: str, *, post=None, timeout_s: float = TIMEOUT_S) -> dict:
    """One read: `{secs, output_tokens, input_tokens, envelope, prose, text, stop, error, model}` -- the envelope from
    the `tool_use` block, else (`prose`) the JSON parsed out of the text. One retry on a transport error or a 429/5xx."""
    if post is None:
        import requests                                                   # noqa: PLC0415
        post = requests.post
    headers = {"x-api-key": key, "anthropic-version": API_VERSION, "content-type": "application/json"}
    attempts, started = 0, time.monotonic()
    while True:
        attempts += 1
        error, status, data = None, None, {}
        try:
            response = post(API_URL, json=body, timeout=timeout_s, headers=headers)
            status = getattr(response, "status_code", None)
            data = response.json()
            if status is not None and status >= 400:
                error = f"HTTP {status}: {str((data.get('error') or {}).get('message') or data)[:300]}"
        except Exception as exc:                                          # noqa: BLE001 - recorded, the read counted
            error = f"{type(exc).__name__}: {str(exc)[:300]}"
        if error is None or attempts >= 2 or (status is not None and status < 500 and status != 429):
            break
        time.sleep(2.0)
    secs = round(time.monotonic() - started, 2)
    content = data.get("content") or []
    envelope = next((b.get("input") for b in content if b.get("type") == "tool_use"), None)
    text = "".join(b.get("text", "") for b in content if b.get("type") == "text")
    prose = envelope is None and bool(text.strip()) and error is None
    if envelope is None and text.strip():
        m = re.search(r"\{.*\}", text, re.S)
        try:
            envelope = json.loads(m.group(0)) if m else None
        except ValueError:
            envelope = None
    usage = data.get("usage") or {}
    return {"secs": secs, "output_tokens": usage.get("output_tokens"), "input_tokens": usage.get("input_tokens"),
            "envelope": envelope, "prose": prose, "text": text[:4000], "stop": data.get("stop_reason"),
            "error": error, "model": data.get("model"), "attempts": attempts}


# ---------------------------------------------------------------------------------------------------- the score

def kinds_of(planned: list, way_match) -> list[str]:
    """The expectation's kinds for a plan: `way`, `wayq` (the way question -- a `limit` with no k on another way, the
    fixed line where the guard refused it), `limit`, `cost`."""
    out = []
    for p in planned:
        if p.kind == sp.LIMIT and p.limitK is None and way_match == sp.DIFFERS:
            out.append("wayq")
        else:
            out.append(p.kind)
    return out


def plan_right(kinds: list[str], expected_plan: list[str]) -> bool:
    must = [k for k in expected_plan if not k.endswith("?")]
    may = [k[:-1] for k in expected_plan if k.endswith("?")]
    return [k for k in kinds if k not in may] == must and all(k in must + may for k in kinds)


def rule_checks(result: dict, planned: list, *, round2: bool, story: str | None) -> dict[str, bool]:
    """FR-3: the four RULE checks of one read's plan against the read itself."""
    way = result.get("way") if isinstance(result.get("way"), str) and result.get("way").strip() else None
    wm = result.get("way_match")
    own = result.get("own_limits")
    own_empty = not (isinstance(own, list) and own)
    kinds = [p.kind for p in planned]
    way_questions = [p for p in planned if p.kind == sp.LIMIT and p.limitK is None and p.composed]
    checks = {
        RULE_NO_LIMIT_ON_ANOTHER_WAY: not (wm == sp.DIFFERS and any(p.kind == sp.LIMIT and p.limitK is not None
                                                                   for p in planned)),
        RULE_WAY_ALONE: True if (way is not None or round2) else kinds == [sp.WAY],
        RULE_NOTHING_ON_ROUND_TWO: True if (way is not None or not round2) else kinds == [],
        RULE_WAY_QUESTION: all(wm == sp.DIFFERS and own_empty and sp.refusal(p.text, sp.WAY_QUESTION, None, story) is None
                               for p in way_questions)
        and (not (way is not None and wm == sp.DIFFERS and own_empty)
             or (bool(planned) and planned[0].kind == sp.LIMIT and planned[0].limitK is None)),
    }
    return checks


def score(case: str, run: int, context: dict, want: dict, read: dict) -> dict:
    """One read scored: the four marks against `expected.json`, the plan (`harness.story_plan`), the refusals, the
    expected kinds, the rule checks."""
    result = ((read.get("envelope") or {}).get("result") or {}) if isinstance(read.get("envelope"), dict) else {}
    story = (context.get("story") or {}).get("text")
    # spec 181 (keel-cloud 308 FR-2): an asked limitation names its k -- a topic asked is never asked again
    asked = [{"kind": f.get("kind"), "k": f.get("k")} for f in context.get("follow_ups") or []]
    refused: list = []
    planned = sp.plan(result or None, context.get("board"), None, story, asked, refused) if result else []
    kinds = kinds_of(planned, result.get("way_match"))
    checks = rule_checks(result, planned, round2=bool(want.get("round2")), story=story) if result else \
        {rule: False for rule in RULES}
    return {"case": case, "run": run, "secs": read.get("secs"), "output_tokens": read.get("output_tokens"),
            "input_tokens": read.get("input_tokens"), "prose": bool(read.get("prose")), "error": read.get("error"),
            "empty": not result,
            "ok_way": result.get("way_match") == want["way"],
            "ok_hit": sorted(k for k in (result.get("limits_hit") or []) if isinstance(k, int)) == list(want["hit"]),
            "ok_own": bool(result.get("own_limits")) == bool(want["own"]),
            "ok_pain": True if want["pain"] is None else bool(result.get("pain")) == bool(want["pain"]),
            "pain_scored": want["pain"] is not None,
            "ok_plan": plan_right(kinds, want["plan"]), "kinds": kinds,
            "planned": [p.as_dict() for p in planned],
            "refused": [{"kind": r.kind, "k": r.k, "reason": r.reason, "question": r.question} for r in refused],
            "checks": checks, "read": {k: result.get(k) for k in ("way", "way_match", "limits_hit", "own_limits",
                                                                  "pain", "pain_match", "pain_count", "way_question")}}


def verdict(rows: list[dict]) -> dict:
    """The rung line, the accuracy line, the plan line and the verdict over every read (FR-3)."""
    n = len(rows)
    secs = sorted(float(r["secs"] or 0) for r in rows)
    p50 = statistics.median(secs) if secs else 0.0
    p90 = secs[int(0.9 * (n - 1))] if secs else 0.0
    count = lambda key: sum(1 for r in rows if r.get(key))                         # noqa: E731
    failed_rules = [(r["case"], r["run"], rule) for r in rows for rule in RULES if not r["checks"].get(rule)]
    prose = count("prose")
    out = {"n": n, "p50": round(p50, 1), "p90": round(p90, 1), "max": round(secs[-1], 1) if secs else 0.0,
           "over_8s": sum(1 for s in secs if s > OVER_S), "prose": prose, "errors": count("error") + count("empty"),
           "way": count("ok_way"), "hit": count("ok_hit"), "own": count("ok_own"), "pain": count("ok_pain"),
           "pain_unscored": sum(1 for r in rows if not r["pain_scored"]), "plan": count("ok_plan"),
           "rules": n * len(RULES) - len(failed_rules), "rules_of": n * len(RULES), "failed_rules": failed_rules,
           "refused": sum(len(r["refused"]) for r in rows)}
    reasons = []
    if n == 0:
        reasons.append("no read")
    if failed_rules:
        reasons += [f"{c} r{k}: {rule}" for c, k, rule in failed_rules]
    if prose:
        reasons.append(f"prose {prose} (must be 0)")
    if n and p90 > MAX_P90_S:
        reasons.append(f"p90 {p90:.1f} s (must be <= {MAX_P90_S:.0f} s)")
    for key, floor in (("way", MIN_WAY), ("pain", MIN_PAIN), ("hit", MIN_HIT), ("own", MIN_OWN)):
        if n and out[key] / n < floor:
            reasons.append(f"{key} {out[key]}/{n} (must be >= {floor:.0%})")
    out["pass"] = not reasons
    out["reasons"] = reasons
    return out


# ----------------------------------------------------------------------------------------------------- the sheet

def _cell(text, n: int = 90) -> str:
    s = " ".join(str("" if text is None else text).split()).replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def sheet_markdown(meta: dict, rows: list[dict], v: dict) -> str:
    n = v["n"] or 1
    flags = lambda r: "".join(x if ok else x.upper() for x, ok in                 # noqa: E731
                              (("w", r["ok_way"]), ("h", r["ok_hit"]), ("o", r["ok_own"]), ("p", r["ok_pain"]),
                               ("q", r["ok_plan"])))
    out = [f"# The story read back-test -- spec 180 (keel-cloud 298), {meta.get('started')}", "",
           f"keel-cloud `{meta.get('cloud')}`{' (dirty)' if meta.get('cloud_dirty') else ''} (the instruction "
           f"`{INSTRUCTION}` sha256 `{meta.get('instruction_sha')}`; contract {meta.get('contract')}), keel-e2e-eval "
           f"`{meta.get('eval')}`; {meta.get('cases')} cases x {meta.get('runs')} reads on `{MODEL}` at `{EFFORT}` "
           f"through the Messages API in the executor's shape ({TOOL_NAME} offered, tool_choice unset, adaptive "
           f"thinking, {TIMEOUT_S} s); {meta.get('seconds')} s; bundle `{meta.get('bundle')}`.", "",
           f"The board: {meta.get('board') or 'the rows (spec 180)'}.", "",
           f"The baseline of 2026-11-30 (the reference): {BASELINE}.", ""]
    if meta.get("dry"):
        out += ["**DRY: every request built and printed, nothing called, nothing paid.**", ""]
        return "\n".join(out) + "\n"
    out += ["## Verdict", "",
            f"- **{'PASS' if v['pass'] else 'FAIL'}**" + ("" if v["pass"] else ": " + "; ".join(v["reasons"])),
            f"- rung: n={v['n']} p50={v['p50']}s p90={v['p90']}s max={v['max']}s over_8s={v['over_8s']} "
            f"prose={v['prose']} errors={v['errors']}",
            f"- accuracy: way {v['way']}/{v['n']} hit {v['hit']}/{v['n']} own {v['own']}/{v['n']} pain "
            f"{v['pain']}/{v['n']} (pain null on {v['pain_unscored']}: not scored, counted held)",
            f"- plan: right {v['plan']}/{v['n']} against the expected kinds",
            f"- rule checks: {v['rules']}/{v['rules_of']} ({', '.join(RULES)})",
            f"- refused by the guard: {v['refused']} (the fixed line stood)",
            f"- cost: {meta.get('input_tokens')} in / {meta.get('output_tokens')} out, about ${meta.get('usd')} at list",
            ""]
    if v["failed_rules"]:
        out += ["### The rule breaks (defects, never scored around)", ""]
        out += [f"- `{c}` r{k}: {rule}" for c, k, rule in v["failed_rules"]]
        out.append("")
    out += ["## Every read", "",
            "Marks: `w` way, `h` hit, `o` own, `p` pain, `q` plan -- a capital is a miss. The plan is the one keel-cloud "
            "298 WOULD make from the read (`harness/story_plan.py`); a `fixed` is the guard's fallback line.", "",
            "| case | run | s | out tok | marks | way_match | hit | own | pain | plan | refused |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["case"], r["run"])):
        read = r["read"]
        plan = "; ".join(f"{k}: {_cell(p['text'], 70)}" + ("" if p["composed"] else " (fixed)")
                         for k, p in zip(r["kinds"], r["planned"])) or "—"
        refused = "; ".join(f"{x['kind']}{'' if x['k'] is None else ' k=' + str(x['k'])}: {x['reason']}"
                            for x in r["refused"]) or ""
        if r.get("error"):
            refused = (refused + " " if refused else "") + f"ERROR {_cell(r['error'], 80)}"
        out.append(f"| `{r['case']}` | {r['run']} | {r['secs']} | {r['output_tokens'] or ''} | {flags(r)} | "
                   f"{read.get('way_match')} | {read.get('limits_hit')} | {_cell(read.get('own_limits'), 60)} | "
                   f"{_cell(read.get('pain'), 40)} | {plan} | {refused} |")
    out.append("")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------------------------------------------ the run

def main(argv=None, *, post=None, env=None) -> int:
    parser = argparse.ArgumentParser(description="spec 180: the story read back-test")
    parser.add_argument("--k", default=None, help="a case needle")
    parser.add_argument("--n", type=int, default=RUNS, help="reads per case")
    parser.add_argument("--dry-run", action="store_true", help="build and print every request, call nothing")
    parser.add_argument("--out", default=None, help="the run folder (default runs/<stamp>-story-reads)")
    parser.add_argument("--cloud", default=None, help="the keel-cloud checkout (else $KEEL_CLOUD_DIR, else stack.toml)")
    args = parser.parse_args(argv)
    env = os.environ if env is None else env
    try:
        return _run(args, post=post, env=env)
    except Refused as exc:
        print(str(exc), file=sys.stderr)
        return 2


def _run(args, *, post, env) -> int:
    keel_cloud = cloud_path(getattr(args, "cloud", None), env)
    cases = load_cases(args.k)
    if not cases:
        raise Refused(f"make story-reads refuses: no case in {FIXTURES} holds {args.k!r}")
    expected = load_expected()
    unexpected = [c for c in cases if c not in expected]
    if unexpected:
        raise Refused(f"make story-reads refuses: no expectation for {unexpected} in {EXPECTED}")
    key = next(((env.get(name) or "").strip() for name in KEY_NAMES if (env.get(name) or "").strip()), "")
    if not args.dry_run and not key:
        raise Refused(f"make story-reads refuses: none of {', '.join(KEY_NAMES)} is set in this shell -- "
                      "`ANTHROPIC_API_KEY=$(security find-generic-password -s keel-anthropic-api-key -w) make "
                      "story-reads` (inline, never echoed); DRY=1 builds the requests and calls nothing")
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = Path(args.out) if args.out else RUNS_DIR / f"{stamp}-{SLUG}"
    bundle.mkdir(parents=True, exist_ok=bool(args.out))
    started = time.monotonic()
    cloud = _git_info(keel_cloud)
    instruction_text = (keel_cloud / INSTRUCTION).read_text(encoding="utf-8")
    contract = contract_of(keel_cloud)
    meta = {"started": stamp, "cloud": str(cloud.get("commit") or "unknown")[:8], "cloud_dirty": cloud.get("dirty"),
            "eval": str((_git_info(REPO_ROOT).get("commit") or "unknown"))[:7], "contract": contract,
            "instruction_sha": hashlib.sha256(instruction_text.encode("utf-8")).hexdigest()[:16],
            "cases": len(cases), "runs": args.n, "bundle": str(bundle), "dry": args.dry_run,
            "board": ("by topic (spec 181 FR-4, keel-cloud 308 FR-1): one topic per row of each board, the person beside "
                      f"it -- `{TOPICS.relative_to(REPO_ROOT)}`"
                      if TOPICS.is_file() and (contract or 0) >= TOPICS_CONTRACT else None)}
    requests_built = build_requests(keel_cloud, cases, bundle / "work")
    (bundle / "requests").mkdir(exist_ok=True)
    for case, request in requests_built.items():
        (bundle / "requests" / f"{case}.req.json").write_text(json.dumps(request, indent=1, ensure_ascii=False),
                                                              encoding="utf-8")
    print(f"story-reads: {len(cases)} cases x {args.n} reads; keel-cloud {meta['cloud']} (contract {contract}); "
          f"requests in {bundle / 'requests'}")
    rows: list[dict] = []
    if args.dry_run:
        for case, request in requests_built.items():
            body = body_of(request)
            print(f"\n=== {case}: DRY, nothing called -- the request as the cloud sends it")
            print(json.dumps(body, indent=1, ensure_ascii=False))
        meta["seconds"] = round(time.monotonic() - started)
        sheet = sheet_markdown(meta, rows, verdict(rows))
        (bundle / SHEET_NAME).write_text(sheet, encoding="utf-8")
        print(f"\nDRY: {len(cases)} requests built and printed, nothing called; sheet {bundle / SHEET_NAME}")
        return 0
    (bundle / "reads").mkdir(exist_ok=True)

    def one(case: str, i: int) -> dict:
        read = read_once(body_of(requests_built[case]), key, post=post)
        # spec 181: scored against the context as sent (the board by topic where topics.json names the case's board)
        row = score(case, i, requests_built[case].get("context") or cases[case], expected[case], read)
        (bundle / "reads" / f"{case}.{i}.json").write_text(
            json.dumps({"case": case, "run": i, "read": {k: v for k, v in read.items()}, "scored": row},
                       indent=1, ensure_ascii=False, default=str), encoding="utf-8")
        return row

    usage_in = usage_out = 0
    with cf.ThreadPoolExecutor(THREADS) as pool:
        futures = [pool.submit(one, case, i) for case in cases for i in range(1, args.n + 1)]
        for future in cf.as_completed(futures):
            row = future.result()
            rows.append(row)
            usage_in += int(row.get("input_tokens") or 0)
            usage_out += int(row.get("output_tokens") or 0)
            marks = "".join(x if ok else x.upper() for x, ok in
                            (("w", row["ok_way"]), ("h", row["ok_hit"]), ("o", row["ok_own"]),
                             ("p", row["ok_pain"]), ("q", row["ok_plan"])))
            rules = "rules ok" if all(row["checks"].values()) else "RULE BREAK"
            print(f"{row['case']:<26} r{row['run']} {row['secs']:5.1f}s out={row['output_tokens']} {marks} "
                  f"{rules} -> {row['kinds']}{' ERROR ' + str(row['error'])[:80] if row.get('error') else ''}",
                  flush=True)
    meta["seconds"] = round(time.monotonic() - started)
    meta["input_tokens"], meta["output_tokens"] = usage_in, usage_out
    meta["usd"] = round(usage_in * USD_PER_MTOK_IN / 1e6 + usage_out * USD_PER_MTOK_OUT / 1e6, 2)
    v = verdict(rows)
    sheet = sheet_markdown(meta, rows, v)
    (bundle / SHEET_NAME).write_text(sheet, encoding="utf-8")
    (bundle / "verdict.json").write_text(json.dumps({"meta": meta, "verdict": v}, indent=1, default=str),
                                         encoding="utf-8")
    print(f"\n=== {'PASS' if v['pass'] else 'FAIL'}: n={v['n']} p50={v['p50']}s p90={v['p90']}s max={v['max']}s "
          f"prose={v['prose']} | way {v['way']}/{v['n']} hit {v['hit']}/{v['n']} own {v['own']}/{v['n']} pain "
          f"{v['pain']}/{v['n']} | plan {v['plan']}/{v['n']} | rules {v['rules']}/{v['rules_of']} | refused "
          f"{v['refused']} | ${meta['usd']}")
    if not v["pass"]:
        print("FAIL: " + "; ".join(v["reasons"]))
    print(f"sheet: {bundle / SHEET_NAME}")
    return 0 if v["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
