"""Spec 062: the back-test runner -- a real founder's idea walked on Keel's AI, locally, recorded, never held to a corpus.

`make backtest ENTRY=<id>` (the Makefile; the pytest entry is `evals/run_backtest.py`, which no `make eval`, `make
unit`, matrix cell or checker collects -- it is not a `test_*.py` file). The entry is a **back-test entry**
(`instructions/corpus.py`, `load(..., backtest=True)`: keel-cloud's `canon/designs/measured-beliefs/backtest/`), a
corpus-shaped file written from public material with no golden expectations. What this module owns:

1. **The refusals** (FR-2): no `KEEL_ANTHROPIC_API_KEY` in the caller's shell, no `ENTRY`, a stack already answering
   (its keel-cloud was booted without this shell's key, so the target brings its own up and down), keel-cloud not saying
   *Keel's AI is ON* -- each one sentence. The key is passed to keel-cloud through the environment `stack/cloud.py`
   hands it and is never read, logged, echoed or written here; only its presence is checked.
2. **The founder** (FR-2): `Backtest Founder`, `backtest@keel-backtest.test`, registered at run time on the local
   stub (`POST /identities`, ungated locally) -- outside keel-cloud's `keel.v2.vendors.fake-for` -- and signed up through
   keel-web's `/signup`, the one door that makes an account on Keel's AI. Renders and the transcriber stay the local
   stack's fakes (`stack/cloud.py`; Contacts too until spec 150, when keel-web 185 removed the page and no walk reads
   it), so nothing but model calls leaves the machine.
3. **The camera** (FR-3): one full-page screenshot of every founder screen as it is about to be answered, and of every
   served respondent screen on one person a link, into `runs/<run>/screens/` as `founder-NN-<slug>.png` /
   `respondent-<link>-NN-<slug>.png`, with what each screen drew (kicker, question, hint, the options as rendered).
4. **The export** (FR-3): 060/061's at the last answer into `runs/<run>/export/`, names kept, no verdict gate (the
   contract export moves to `runs/<run>/contract-export/` on this run alone). **Spec 109, the answers leg**, first:
   once the answers have settled, the founder opens the study's stage page, each dimension card in turn (its chart),
   and the Insights screen, every one shot as `founder-after-NN-<slug>.png` with its words (`answers_leg`) -- the
   founder-reader's §B screens (`after_screens` in `backtest.json`).
5. **The transcript** (FR-4): `runs/<run>/backtest.md` (for reading) and `backtest.json` (for a judge), from the
   camera, the recorder's captures and the wire -- founder screens, respondent questions per link, the brief, the
   readings beside the file's anchoring, and cost and time. Nothing in either is asserted.

It lives in `evals/` beside `corpus_scenario.py`, whose `run()` it is handed to (`backtest=`).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

#: FR-2: the one variable the caller's shell must carry. Its value is never read here.
KEY_VAR = "KEEL_ANTHROPIC_API_KEY"
#: The entry `make backtest ENTRY=` names, as the pytest entry reads it.
ENTRY_VAR = "KEEL_BACKTEST_ENTRY"
#: keel-cloud `keel.v2.vendors.fake-for`'s default (`application.yml`), and the variable a shell may override it with.
FAKE_FOR_VAR = "KEEL_VENDORS_FAKE_FOR"
FAKE_FOR_DEFAULT = "keel-e2e-eval.test"

#: FR-2: the back-test founder, registered on the local stub at run time (its `sub` is the stub's `cell-backtest`).
IDENTITY_ID = "backtest"
IDENTITY_NAME = "Backtest Founder"
IDENTITY_EMAIL = "backtest@keel-backtest.test"

#: How many times longer a wait on a model may take than the scripted journeys' -- S-012's on the Keel door
#: (`agent_host` `keels_ai_job_wait_s` 660 s over the scripted 60 s).
PATIENCE = 11.0

#: How many failed model jobs (calibration questions, the questionnaire) the back-test retries as the founder's screen
#: would, before the walk stops -- each one a finding in the transcript (the first paid run, 2026-10-22: PROBLEM's
#: CALIBRATION_QUESTIONS came back RESULT_INVALID, an item of ten words against L2's nine).
RETRIES = int(os.environ.get("KEEL_BACKTEST_RETRIES") or 3)  # KEEL_BACKTEST_RETRIES raises it for one run (062 follow-up, 2026-10-22: 09-karsa
#: spent all three on SOLUTION calibration, which Keel's AI failed four times running; a founder would keep pressing)

#: Where the run's own files go, under `runs/<run>/`.
SCREENS_DIR = "screens"
EXPORT_DIR = "export"
CONTRACT_DIR = "contract-export"
MARKDOWN = "backtest.md"
RECORD = "backtest.json"

#: keel-cloud `AnthropicClientFactory`'s startup line when the key reached it.
KEEL_AI_ON = "Keel's AI is ON"

#: keel-web's link words in a file name.
LINK_SLUG = {"PRIMARY": "primary", "COMMERCIAL_B2B": "decision-maker"}


# ------------------------------------------------------------------------------------------------ 1. refusals

def refusal(env: dict | None = None) -> str | None:
    """FR-2's one sentence when the caller's shell carries no key, else `None`. Reads presence only."""
    env = os.environ if env is None else env
    if not (env.get(KEY_VAR) or "").strip():
        return (f"make backtest refuses: {KEY_VAR} is not set in this shell -- the local stack passes it to keel-cloud, "
                "which answers every job of the back-test on Keel's AI (spec 062 FR-2); it is never logged, echoed or "
                "written")
    return None


def entry_refusal(env: dict | None = None) -> str | None:
    env = os.environ if env is None else env
    if not (env.get(ENTRY_VAR) or "").strip():
        return ("make backtest refuses: no ENTRY -- name a back-test entry, `make backtest ENTRY=<id>` (keel-cloud "
                "canon/designs/measured-beliefs/backtest/<id>.yaml)")
    return None


def stack_up_refusal() -> str:
    return ("make backtest refuses: a stack is already answering on the eval ports, and its keel-cloud was not booted "
            f"from this shell, so it may carry no {KEY_VAR} -- `make down` first; the back-test brings its own stack "
            "up and down")


def fake_for(env: dict | None = None) -> str:
    env = os.environ if env is None else env
    value = env.get(FAKE_FOR_VAR)
    return FAKE_FOR_DEFAULT if value is None else value


def in_fake_for(email: str, listed: str) -> bool:
    """keel-cloud `FakeFor.matches`: exact emails and bare domains, comma- or space-separated, case-insensitive."""
    entries = {e.strip().lower() for e in re.split(r"[,\s]+", listed or "") if e.strip()}
    e = (email or "").strip().lower()
    if e in entries:
        return True
    at = e.rfind("@")
    return 0 <= at < len(e) - 1 and e[at + 1:] in {x for x in entries if "@" not in x}


def keel_ai_on(cloud_log: Path) -> bool:
    try:
        return KEEL_AI_ON in Path(cloud_log).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False


# ---------------------------------------------------------------------------------- 1b. the host door (spec 066)

#: FR-1: `make backtest DOOR=` -- `keel` (spec 062, the default) or `host` (the founder's own CLI through the runtime).
DOOR_VAR = "KEEL_BACKTEST_DOOR"
DOORS = ("keel", "host")
DEFAULT_DOOR = "keel"
#: FR-1: `HOST=` on the host door; `claude` is the only host spec 066 builds.
HOST_VAR = "KEEL_BACKTEST_HOST"
HOSTS = ("claude",)
#: FR-2: `MODEL=` -- read, and refused by name: the runtime has no session-wide `--model` (judgement call 2).
MODEL_VAR = "KEEL_BACKTEST_MODEL"
#: Spec 071 FR-4: `make backtest SCOPE=` / `scripts/backtest-host.sh --scope` -- the study's scope the entry is walked
#: under (keel-cloud 133, contract 38), ALL (the harness's, every entry as written) when unsaid.
SCOPE_VAR = "KEEL_BACKTEST_SCOPE"
SCOPES = ("PROBLEM", "SOLUTION", "SOLUTION_COMMERCIAL", "COMMERCIAL", "ALL")
DEFAULT_SCOPE = "ALL"
#: Spec 106 FR-2: `make backtest PEOPLE=` (`make quality-walk` passes `quality/cycle.toml`'s `people`, seven) -- how many
#: people the study sends on the person's own link, the first in corpus order (`vectors_script.study_people`); the
#: decision-makers whole. Every person the study's scope sends when unsaid.
PEOPLE_VAR = "KEEL_BACKTEST_PEOPLE"
#: Spec 126 FR-2: `make backtest TYPOS=1` (`make quality-walk` passes it unless `TYPOS=0`) -- the founder's typed texts
#: typed through `harness/typist.py`, the typos recorded in `backtest.json` (`typos`). Off when unsaid: a plain back-test,
#: a golden journey and the gallery type as recorded.
TYPOS_VAR = "KEEL_BACKTEST_TYPOS"

#: FR-2: the runtime's home inside the run, and the log its stdout and stderr go to.
KEEL_HOME_DIR = "keel_home"
RUNTIME_LOG = "launch.log"
#: FR-5: the heartbeat as it last read before the runtime was stopped (the runtime removes its own on SIGTERM).
HEARTBEAT_LAST = "runtime.heartbeat.last.json"
#: FR-3: how long the launch log may take to print `KEEL_USER_CODE=`; how long the heartbeat may take to say connected.
USER_CODE_WAIT_S = 90.0
CONNECTED_WAIT_S = 60.0
#: FR-5: SIGTERM, then SIGKILL after this long.
STOP_GRACE_S = 10.0
#: keel-runtime `heartbeat.STATE_CONNECTED`.
STATE_CONNECTED = "connected"

#: The words the header says on the host door (FR-3).
HOST_DOOR_WORDS = "answered by the founder's own Claude Code (host door)"
NOT_PRICED = "not priced on this door"
#: FR-4: the finding a run that stopped on the plan's limit ends with, and the runner reads back.
LIMIT_FINDING = "stopped by the plan's limit at"
#: FR-6: the runner's wait when the limit names no time it can read.
LIMIT_DEFAULT_WAIT_S = 30 * 60


class UnknownDoor(ValueError):
    """`DOOR=` named something that is neither door -- refused by name, never a fallback (a typo that ran the other
    door would spend the other account's money)."""


def door(env: dict | None = None) -> str:
    env = os.environ if env is None else env
    raw = (env.get(DOOR_VAR) or "").strip().lower()
    if not raw:
        return DEFAULT_DOOR
    if raw not in DOORS:
        raise UnknownDoor(f"make backtest refuses: DOOR={raw!r} is not a door -- `DOOR=keel` (Keel's AI, spec 062) or "
                          "`DOOR=host` (the founder's own Claude Code through the runtime, spec 066)")
    return raw


def host(env: dict | None = None) -> str:
    """FR-1: `HOST=` on the host door, `claude` when unsaid; any other host refused by name (as
    `agent_host.journey_host` refuses one it does not know)."""
    env = os.environ if env is None else env
    raw = (env.get(HOST_VAR) or "").strip().lower() or "claude"
    if raw not in HOSTS:
        raise UnknownDoor(f"make backtest refuses: HOST={raw!r} on the host door -- spec 066 builds `HOST=claude` only "
                          "(the founder's own Claude Code)")
    return raw


def scope(env: dict | None = None) -> str:
    """Spec 071 FR-4: `SCOPE=` (`--scope` on the host runner), ALL when unsaid; anything but a contract-38 `StudyScope`
    refused by name, never a fallback (a typo that walked ALL would spend a whole study's jobs)."""
    env = os.environ if env is None else env
    raw = (env.get(SCOPE_VAR) or "").strip().upper()
    if not raw:
        return DEFAULT_SCOPE
    if raw not in SCOPES:
        raise UnknownDoor(f"make backtest refuses: SCOPE={raw!r} is not a study scope -- one of {', '.join(SCOPES)} "
                          "(keel-cloud 133, contract 38; ALL when unsaid)")
    return raw


def people(env: dict | None = None) -> int | None:
    """Spec 106 FR-2: `PEOPLE=`, None when unsaid (every person the study sends); anything but a whole number from 1
    refused by name, never a fallback (a typo that sent everyone would spend three times the walk)."""
    env = os.environ if env is None else env
    raw = (env.get(PEOPLE_VAR) or "").strip()
    if not raw:
        return None
    if not raw.isdigit() or int(raw) < 1:
        raise UnknownDoor(f"make backtest refuses: PEOPLE={raw!r} is not a number of people -- a whole number from 1, "
                          "the first that many on the person's own link (spec 106 FR-2; every person when unsaid)")
    return int(raw)


def typos(env: dict | None = None) -> bool:
    """Spec 126 FR-2: `TYPOS=1` / `on` types the founder's texts with typos; unsaid, `0` or `off` types them as recorded;
    anything else refused by name, never a fallback."""
    env = os.environ if env is None else env
    raw = (env.get(TYPOS_VAR) or "").strip().lower()
    if raw in ("", "0", "off"):
        return False
    if raw in ("1", "on"):
        return True
    raise UnknownDoor(f"make backtest refuses: TYPOS={raw!r} -- `TYPOS=1` types the founder's texts with typos (spec "
                      "126), `TYPOS=0` or unsaid types them as recorded")


def door_refusal(env: dict | None = None) -> str | None:
    """FR-1 / FR-2: the one sentence for a door, host, model, (spec 071) scope or (spec 106) number of people the
    back-test will not run, else `None`."""
    env = os.environ if env is None else env
    try:
        scope(env)
        people(env)
        typos(env)
        if door(env) != "host":
            return None
        host(env)
    except UnknownDoor as refused:
        return str(refused)
    if (env.get(MODEL_VAR) or "").strip():
        return (f"make backtest refuses: MODEL={(env.get(MODEL_VAR) or '').strip()!r} on the host door -- keel-runtime "
                "has no session-wide --model since its spec 009: every job runs on the model keel-cloud's routing "
                "table names for claude (the job's own `model.claude`), else the CLI's default, so a pin here would be "
                "recorded and never happen")
    return None


def host_readiness(binary: str = "claude", env: dict | None = None) -> dict:
    """What the founder's CLI says about itself, for nothing: its version, and from `claude auth status` the two
    fields `loggedIn` and `authMethod` only (nothing else of that output is kept, printed or written). `refusal` is a
    sentence when the CLI is missing or logged out and no `CLAUDE_CODE_OAUTH_TOKEN` is in the shell."""
    env = dict(os.environ if env is None else env)
    out: dict = {"binary": shutil.which(binary), "version": None, "loggedIn": None, "authMethod": None,
                 "oauth token in the shell": bool((env.get("CLAUDE_CODE_OAUTH_TOKEN") or "").strip()),
                 "CLAUDE_CONFIG_DIR": "the caller's" if env.get("CLAUDE_CONFIG_DIR") else "unset (~/.claude)",
                 "refusal": None}
    if not out["binary"]:
        out["refusal"] = f"make backtest refuses: no `{binary}` on PATH -- the host door answers on the founder's own CLI"
        return out
    run_env = runtime_env(env)
    try:
        out["version"] = subprocess.run([out["binary"], "--version"], capture_output=True, encoding="utf-8",
                                        timeout=30, env=run_env).stdout.strip() or None
        status = subprocess.run([out["binary"], "auth", "status"], capture_output=True, encoding="utf-8",
                                timeout=30, env=run_env)
        parsed = json.loads(status.stdout or "{}")
        out["loggedIn"], out["authMethod"] = parsed.get("loggedIn"), parsed.get("authMethod")
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
        pass
    if out["loggedIn"] is not True and not out["oauth token in the shell"]:
        out["refusal"] = (f"make backtest refuses: `{binary} auth status` does not say loggedIn and the shell carries no "
                          "CLAUDE_CODE_OAUTH_TOKEN -- the host door answers on the founder's own Claude Code login")
    return out


#: What never reaches the runtime the back-test starts: an API key would bill an API account in place of the
#: founder's login (judgement call 4), and `KEEL_RUNTIME_PATH` would swap the checkout under test (as S-012 removes it).
RUNTIME_ENV_DROPPED = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", KEY_VAR, "KEEL_RUNTIME_PATH", "KEEL_HOME",
                       "KEEL_BASE_URL", "PYTHONPATH")


def runtime_env(env: dict | None = None, *, pythonpath: str | None = None) -> dict:
    """FR-2: the caller's shell, without the markers of the agent session this harness may itself run in
    (`agent_host.scrub_session`) and without `RUNTIME_ENV_DROPPED` -- but `CLAUDE_CONFIG_DIR` left as the caller's
    shell has it (the founder's `~/.claude` when unset), and `CLAUDE_CODE_OAUTH_TOKEN` passed through when present."""
    from harness import agent_host                                 # noqa: PLC0415
    env = dict(os.environ if env is None else env)
    out = agent_host.scrub_session(env)
    if env.get("CLAUDE_CONFIG_DIR"):
        out["CLAUDE_CONFIG_DIR"] = env["CLAUDE_CONFIG_DIR"]
    for name in RUNTIME_ENV_DROPPED:
        out.pop(name, None)
    if pythonpath:
        out["PYTHONPATH"] = pythonpath
    return out


def runtime_argv(base_url: str, keel_home: Path, *, python: str | None = None, host_name: str = "claude") -> list[str]:
    """FR-2's command, exactly: `python -m keel_runtime connect --base-url … --executor claude --host claude --home
    <run_dir>/keel_home --no-browser`, and the credential kept in that home (`--credential-backend file`, judgement
    call 3) -- never the founder's keychain, and removed at teardown."""
    return [python or sys.executable, "-m", "keel_runtime", "connect", "--base-url", base_url,
            "--executor", host_name, "--host", host_name, "--home", str(keel_home), "--no-browser",
            "--credential-backend", "file"]


def connect_skill_versions(checkout: Path) -> dict:
    """keel-connect-skill's `VERSION` and `RUNTIME_VERSION`, as the checkout carries them (FR-2)."""
    out = {"checkout": str(checkout)}
    for name in ("VERSION", "RUNTIME_VERSION"):
        try:
            out[name] = (Path(checkout) / name).read_text(encoding="utf-8").strip()
        except OSError:
            out[name] = None
    out["commit"] = _sha(Path(checkout))
    return out


@dataclass
class HostRuntime:
    """FR-2 / FR-5: keel-connect-skill's runtime, started by the back-test from the sibling checkout and stopped when
    the journey ends. `argv` / `cwd` / `env` are what `start` runs (a test hands a fake runtime in)."""
    keel_home: Path
    argv: list
    cwd: Path
    #: never in a repr: pytest's `-l` prints a failing frame's locals, and the shell may carry a login token
    env: dict = field(repr=False)
    proc: Any = None
    started_at: float | None = None
    stopped: dict | None = None

    @property
    def log_path(self) -> Path:
        return Path(self.keel_home) / RUNTIME_LOG

    def start(self) -> None:
        Path(self.keel_home).mkdir(parents=True, exist_ok=True)
        log = open(self.log_path, "ab")                       # noqa: SIM115 - the child owns it until it exits
        try:
            self.proc = subprocess.Popen(self.argv, cwd=str(self.cwd), env=self.env, stdout=log,
                                         stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True)
        finally:
            log.close()
        self.started_at = time.monotonic()

    def log(self) -> str:
        from harness import agent_host                             # noqa: PLC0415
        return agent_host.read_launch_log(self.keel_home, RUNTIME_LOG)

    def heartbeat(self) -> dict | None:
        from harness import agent_host                             # noqa: PLC0415
        return agent_host.read_heartbeat(self.keel_home)

    def alive(self) -> bool:
        return self.proc is not None and self.proc.poll() is None

    def wait_for_code(self, timeout_s: float = USER_CODE_WAIT_S) -> tuple[str | None, str | None]:
        """FR-3: the launch log's `KEEL_USER_CODE=` and `KEEL_VERIFICATION_URI=`, up to `timeout_s`."""
        from harness import agent_host                             # noqa: PLC0415
        deadline = time.monotonic() + timeout_s
        while True:
            text = self.log()
            code, uri = agent_host.user_code_in(text), agent_host.verification_uri_in(text)
            if (code and uri) or time.monotonic() > deadline or not self.alive():
                return code, uri
            time.sleep(0.5)

    def wait_for_connected(self, timeout_s: float = CONNECTED_WAIT_S) -> dict | None:
        """FR-3: the heartbeat in its connected state (an agent session exists), up to `timeout_s`."""
        deadline = time.monotonic() + timeout_s
        while True:
            beat = self.heartbeat()
            if (beat or {}).get("state") == STATE_CONNECTED or time.monotonic() > deadline or not self.alive():
                return beat
            time.sleep(0.5)

    def stop(self, grace_s: float = STOP_GRACE_S) -> dict:
        """FR-5: SIGTERM, then SIGKILL after `grace_s`; the heartbeat's last state kept in `HEARTBEAT_LAST` first (the
        runtime removes its own file on SIGTERM), the launch log left where it is, the home's credential removed.
        Idempotent: the second call answers the first's record."""
        if self.stopped is not None:
            return self.stopped
        beat = self.heartbeat()
        record: dict = {"pid": getattr(self.proc, "pid", None), "heartbeat at the end": beat, "signal": None,
                        "exit code": None}
        if beat is not None:
            (Path(self.keel_home) / HEARTBEAT_LAST).write_text(json.dumps(beat, indent=2) + "\n", encoding="utf-8")
        if self.proc is not None and self.proc.poll() is None:
            record["signal"] = "SIGTERM"
            try:
                self.proc.send_signal(signal.SIGTERM)
                self.proc.wait(timeout=grace_s)
            except subprocess.TimeoutExpired:
                record["signal"] = "SIGKILL"
                self.proc.kill()
                self.proc.wait(timeout=grace_s)
        if self.proc is not None:
            record["exit code"] = self.proc.returncode
        record["alive after"] = self.alive()
        record["credential removed"] = _remove_credential(Path(self.keel_home))
        if self.started_at is not None:
            record["ran_s"] = round(time.monotonic() - self.started_at, 1)
        self.stopped = record
        return record


#: keel-runtime `credential_store`'s file backend's names (judgement call 3: removed at teardown, never left in a run).
CREDENTIAL_FILES = ("credentials.json", "credential.json")


def _remove_credential(keel_home: Path) -> list[str]:
    removed = []
    for name in CREDENTIAL_FILES:
        path = keel_home / name
        if path.is_file():
            path.unlink()
            removed.append(name)
    return removed


def host_door_refusal(me: dict | None) -> str | None:
    """FR-3: `/v2/me` after the approval reads the door's `aiPath` `OWN` and the back-test founder's email -- `None` when
    it does, else the sentence."""
    me = me or {}
    if me.get("aiPath") != "OWN":
        return (f"the account reads aiPath {me.get('aiPath')!r}, not 'OWN': the sign-in that carried the code did not "
                "make the account on the founder's own AI, so its jobs would go to Keel's")
    if (me.get("email") or "").lower() != IDENTITY_EMAIL:
        return f"the account reads email {me.get('email')!r}, not {IDENTITY_EMAIL!r}"
    return None


def host_door_jobs(per_job: list[dict], host_name: str = "claude") -> dict:
    """FR-3: every job that was answered carries `execution.host` = the host and a named model (`model_used`, else
    `model_requested`): a COMPLETED job without both is bad, and so is any job whose execution names another host. A
    job that failed or was cancelled with no execution at all (nothing answered it) is listed apart, never bad.
    Returns `{"jobs", "landed", "completed", "open", "no execution", "bad"}` -- `bad` empty when it holds."""
    keys = ("screen", "status", "host", "model_used", "model_requested", "job_id")
    landed = [r for r in per_job if r.get("status") not in _OPEN]
    completed = [r for r in landed if r.get("status") == "COMPLETED"]
    bad = [{k: r.get(k) for k in keys} for r in landed
           if (r.get("status") == "COMPLETED"
               and (r.get("host") != host_name or not (r.get("model_used") or r.get("model_requested"))))
           or (r.get("host") not in (None, host_name))]
    return {"jobs": len(per_job), "landed": len(landed), "completed": len(completed),
            "open": [{k: r.get(k) for k in ("screen", "status")} for r in per_job if r.get("status") in _OPEN],
            "no execution": [{k: r.get(k) for k in ("screen", "status")} for r in landed
                             if r.get("status") != "COMPLETED" and r.get("host") is None],
            "bad": bad}


#: Claude Code's `result` event `usage` keys summed per job and in all (spec 066 FR-3; the founder's plan consumption).
USAGE_KEYS = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")


def cli_usage(keel_home: Path, job_ids: list[str] | None = None) -> dict:
    """FR-3: the cost section's own figure on the host door -- what the CLI itself reported per job, read off the
    runtime's `jobs/<id>/envelope.json` (Claude Code's `result` event): `total_cost_usd` and the token counts of
    `modelUsage`. That figure is the CLI's list-price equivalent; on a claude.ai login the plan pays it, nobody is
    billed it. When no envelope carries a cost the section says `NOT_PRICED`."""
    jobs_dir = Path(keel_home) / "jobs"
    rows = []
    wanted = set(job_ids) if job_ids else None
    for envelope in sorted(jobs_dir.glob("*/envelope.json")) if jobs_dir.is_dir() else []:
        job_id = envelope.parent.name
        if wanted is not None and job_id not in wanted:
            continue
        try:
            body = json.loads(envelope.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        tokens: dict = {}
        for model, usage in (body.get("modelUsage") or {}).items():
            for key in ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens"):
                if isinstance((usage or {}).get(key), (int, float)):
                    tokens[key] = tokens.get(key, 0) + usage[key]
        cost_usd = body.get("total_cost_usd")
        # the result event's own `usage` (snake_case: input_tokens, output_tokens, cache_*_input_tokens)
        usage = {k: v for k, v in (body.get("usage") or {}).items() if k in USAGE_KEYS and isinstance(v, (int, float))}
        per_model_cost = {m: (u or {}).get("costUSD") for m, u in (body.get("modelUsage") or {}).items()
                          if isinstance((u or {}).get("costUSD"), (int, float))}
        rows.append({"job_id": job_id, "usd": cost_usd if isinstance(cost_usd, (int, float)) else None,
                     "models": sorted(body.get("modelUsage") or {}), "tokens": tokens, "usage": usage,
                     "costUSD by model": per_model_cost, "duration_ms": body.get("duration_ms"),
                     "is_error": body.get("is_error"), "num_turns": body.get("num_turns")})
    priced = [r for r in rows if r["usd"] is not None]
    total_tokens: dict = {}
    total_usage: dict = {}
    for r in rows:
        for key, value in r["tokens"].items():
            total_tokens[key] = total_tokens.get(key, 0) + value
        for key, value in r["usage"].items():
            total_usage[key] = total_usage.get(key, 0) + value
    return {"envelopes": len(rows), "priced": len(priced),
            "usd": round(sum(r["usd"] for r in priced), 4) if priced else None,
            "tokens": total_tokens, "usage": total_usage, "words": ("the CLI's own total_cost_usd, a list-price equivalent the founder's "
                                              "plan covers -- not billed" if priced else NOT_PRICED),
            "per_job": rows}


# ------------------------------------------------------------------------------- FR-4 / FR-6: the plan's limit

#: The words a CLI refusing for the plan's limit is read by (FR-4): a 429, *rate limit*, *usage limit*, *try again at*,
#: and Claude Code's own *hit your limit* / *limit reached*.
LIMIT_MARKERS = re.compile(r"\b429\b|rate[ _-]?limit|usage limit|try again at|hit your limit|limit reached",
                           re.IGNORECASE)
_EPOCH = re.compile(r"limit reached\|(\d{10})")
_RESETS = re.compile(r"resets\s+(?:at\s+)?(\d{1,2}(?::\d{2})?\s*[ap]m)(?:\s*\(([^)]+)\))?", re.IGNORECASE)
_TRY_AT = re.compile(r"try again at\s+([^.\n\"|]+)", re.IGNORECASE)


def limit_in(text: str) -> dict | None:
    """FR-4: `{"said", "at"}` when `text` names the plan's limit, else `None` -- `at` the time it names, as written
    (`3pm (Europe/London)`, an ISO time for an epoch, the words after *try again at*), or `None`."""
    if not text or not LIMIT_MARKERS.search(text):
        return None
    line = next((ln.strip() for ln in text.splitlines() if LIMIT_MARKERS.search(ln)), "")[:300]
    at = None
    if (m := _EPOCH.search(text)):
        at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(m.group(1))))
    elif (m := _RESETS.search(text)):
        at = m.group(1).replace(" ", "") + (f" ({m.group(2)})" if m.group(2) else "")
    elif (m := _TRY_AT.search(text)):
        at = m.group(1).strip()
    return {"said": line, "at": at}


def resume_epoch(at: str | None, *, now: float | None = None) -> float:
    """FR-6: when the runner may rerun -- the named time's next occurrence (an ISO time, or `3pm (Area/City)` in that
    zone, the machine's own when none is named), else `LIMIT_DEFAULT_WAIT_S` from now."""
    import datetime as dt                                         # noqa: PLC0415
    now = time.time() if now is None else now
    if at:
        try:
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", at):
                return dt.datetime.strptime(at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).timestamp()
            m = re.fullmatch(r"(\d{1,2})(?::(\d{2}))?([ap]m)(?:\s*\(([^)]+)\))?", at.strip(), re.IGNORECASE)
            if m:
                from zoneinfo import ZoneInfo                      # noqa: PLC0415
                zone = ZoneInfo(m.group(4)) if m.group(4) else None
                hour = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
                current = dt.datetime.fromtimestamp(now, zone) if zone else dt.datetime.fromtimestamp(now).astimezone()
                target = current.replace(hour=hour, minute=int(m.group(2) or 0), second=0, microsecond=0)
                if target.timestamp() <= now:
                    target += dt.timedelta(days=1)
                return target.timestamp()
        except (ValueError, KeyError, OSError):
            pass
    return now + LIMIT_DEFAULT_WAIT_S


def limit_stop_in(markdown_text: str) -> str | None:
    """FR-6: the time a `backtest.md` says the run stopped on the plan's limit at, or `None` when it did not stop there
    (the empty string when it did and named no time)."""
    m = re.search(re.escape(LIMIT_FINDING) + r" ([^*\n]*)\*", markdown_text or "")
    if not m:
        return None
    at = m.group(1).strip()
    return "" if at in ("", "an unnamed time") else at


def plan_limit(bt: "Backtest", per_job: list[dict]) -> dict | None:
    """FR-4: what the runtime's launch log, every job the cloud did not complete, and every failed envelope in the
    runtime's home say about the plan's limit -- `None` when nothing does."""
    texts = []
    if bt.runtime is not None:
        texts.append(bt.runtime.log())
    texts += [str(r.get("error") or "") for r in per_job if r.get("status") != "COMPLETED"]
    jobs_dir = Path(bt.keel_home) / "jobs"
    for envelope in sorted(jobs_dir.glob("*/envelope.json")) if jobs_dir.is_dir() else []:
        try:
            body = json.loads(envelope.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if body.get("is_error"):
            texts.append(str(body.get("result") or ""))
    for text in texts:
        found = limit_in(text)
        if found:
            return found
    return None


# -------------------------------------------------------------------------------------------------- 3. camera

#: What one screen drew, read in the page: the kicker, the stem, the hint, every option as rendered (radios,
#: checkboxes, a list's rows -- a textarea's value where the row is editable), the chips, and the main column's text.
READ_JS = """() => {
  const one = (sel) => { const e = document.querySelector(sel); return e ? (e.innerText || e.value || "").trim() : ""; };
  const all = (sel) => Array.from(document.querySelectorAll(sel))
      .map((e) => (e.innerText || e.value || "").replace(/\\s+/g, " ").trim()).filter(Boolean);
  // spec 129 (keel-web 164 W4): an option drawn as a name over its line (`.fmt__name`, `.fmt__d`: Send-who, the pilot,
  // the share sheet) is read as the two apart -- *name -- line* -- never one run of words
  const said = (e) => (e.innerText || e.value || "").replace(/\\s+/g, " ").trim();
  const option = (e) => {
    const name = e.querySelector(".fmt__name");
    if (!name) return said(e);
    const line = e.querySelector(".fmt__d");
    return [said(name), line ? said(line) : ""].filter(Boolean).join(" -- ");
  };
  const options = (sel) => Array.from(document.querySelectorAll(sel)).map(option).filter(Boolean);
  // spec 140 FR-1 (keel-web 097 FR-4, `ChooseList`): every option, whether it is Keel's suggestion (`data-suggested`)
  // and its served why -- the element its `aria-describedby` names whose id carries `-why-` (`choose-{dim}-why-{i}`;
  // a belief's id may stand beside it), its `.calib__suggest-why`, the *Keel's suggestion* tag left out
  const choice = (e) => {
    const suggested = e.getAttribute("data-suggested") === "true";
    let why = null;
    if (suggested) {
      const id = (e.getAttribute("aria-describedby") || "").split(/\\s+/).find((x) => /-why-/.test(x));
      const el = id ? document.getElementById(id) : null;
      const w = el && el.querySelector(".calib__suggest-why");
      why = (w ? said(w) : el ? said(el).replace(/^Keel['\u2019]s suggestion\\s*/i, "") : "") || null;
    }
    // spec 141 FR-8 (keel-web 178 FR-1): the option's served note (Compatibility's settled note), the element its
    // `aria-describedby` names whose id carries `-note-` (`choose-{dim}-note-{i}`) -- read, never acted on
    const noteId = (e.getAttribute("aria-describedby") || "").split(/\\s+/).find((x) => /-note-/.test(x));
    const noteEl = noteId ? document.getElementById(noteId) : null;
    const note = noteEl ? said(noteEl) || null : null;
    // spec 143 FR-2 (keel-web 179 FR-4): a changed row's why under its option, the id `choose-{dim}-changed-{i}`
    const changedId = (e.getAttribute("aria-describedby") || "").split(/\\s+/).find((x) => /-changed-/.test(x));
    const changedEl = changedId ? document.getElementById(changedId) : null;
    const changed = changedEl ? said(changedEl) || null : null;
    const out = note ? {label: option(e), suggested: suggested, why: why, note: note}
        : {label: option(e), suggested: suggested, why: why};
    if (changed) out.changed = changed;
    return out;
  };
  // spec 134 FR-2 (keel-web 168 FR-4): the founder note drawn in the list (`li.listrow--note`, *Your own offer ... stays
  // off this list*) is never a row: it is read as `note`, with the guidance line under the list (`.listcheck__note`)
  // spec 137 FR-3 (keel-web 173 FR-5a): a role row is read with its tag (`li.listrow[data-tag]`) -- *The CFO · has to
  // agree*, as the first two rows carry *has the problem* and *decides to buy* (cycle 11's readers saw the value alone)
  // spec 139 FR-3 (keel-web 175 FR-7): Importance's own row on the Answer screen (`answer-own-row`) is read apart
  // (`own_row`), never as a Check row; (FR-1) Buyer and payer's fixed *Nobody else* (`check-nobody-else`) is the
  // first row, read as drawn
  // spec 141 FR-8 (keel-web 178 FR-1): a served note drawn inside the row (`[data-testid=row-note]`, a locked row's too)
  // is never the row's words -- read apart into `row_notes`, `{row, note}`
  const noteOf = (li) => { const n = li.querySelector("[data-testid=row-note]"); return n ? said(n) : ""; };
  const rowText = (li) => { const text = (li.innerText || "").replace(/\\s+/g, " ").trim();
      const note = noteOf(li);
      return note && text.endsWith(note) ? text.slice(0, -note.length).trim() : text; };
  // spec 143 FR-2 (keel-web 179 FR-3): the rows the review put aside (`li.listrow--aside`) are never rows of the list
  const rowNotes = Array.from(document.querySelectorAll("li.listrow:not(.listrow--note):not(.listrow--aside)"))
      .filter((li) => !li.closest("[data-testid=answer-own-row]") && noteOf(li)).map((li) => {
      const ta = li.querySelector("textarea");
      return {row: ((ta && ta.value) || rowText(li)).replace(/\\s+/g, " ").trim(), note: noteOf(li)};
  });
  const rows = Array.from(document.querySelectorAll("li.listrow:not(.listrow--note):not(.listrow--aside)"))
      .filter((li) => !li.closest("[data-testid=answer-own-row]")).map((li) => {
      const ta = li.querySelector("textarea");
      const text = ((ta && ta.value) || rowText(li) || "").replace(/\\s+/g, " ").trim();
      const tag = (li.getAttribute("data-tag") || "").replace(/\\s+/g, " ").trim();
      return ta && tag ? (text + (tag.startsWith("\u00b7") ? " " : " \u00b7 ") + tag).trim() : text;
  }).filter(Boolean);
  // spec 137 FR-3 (keel-web 173 FR-1, keel-cloud 213 FR-8): Commitment's Check block -- the four answers strangers get,
  // in served order, and the note beside the step
  // spec 140 FR-2 (keel-web 098 FR-4, 173 FR-1, `ListQuestion.tsx` one_step): the step box as drawn
  // (`label.listcheck__field`, *Your step, as strangers hear it*), the smaller-step box with its frame (*Yes, after ...
  // first*, `commitment-smaller-step`) or its absence (the add button, `commitment-smaller-step-add`, where drawn)
  const answersBlock = document.querySelector("[data-testid=commitment-answers]");
  const commitmentNote = one("[data-testid=commitment-note]");
  const smallerBox = document.querySelector("[data-testid=commitment-smaller-step]");
  const smallerAdd = document.querySelector("[data-testid=commitment-smaller-step-add]");
  const anchor = answersBlock || smallerBox || smallerAdd || document.querySelector("[data-testid=commitment-note]");
  const oneStep = anchor ? anchor.closest(".listcheck") : null;
  const plain = (e) => e ? (e.textContent || "").replace(/\\s+/g, " ").trim() : "";
  const boxed = (e) => { const ta = e && e.querySelector("textarea");
                         return ta ? (ta.value || "").replace(/\\s+/g, " ").trim() : ""; };
  const stepField = oneStep ? oneStep.querySelector(":scope > label.listcheck__field") : null;
  const frame = smallerBox ? Array.from(smallerBox.querySelectorAll(".listcheck__said")).map(plain) : [];
  const commitment = anchor ? {
      answers: answersBlock ? Array.from(answersBlock.querySelectorAll("[data-testid=commitment-answer]")).map(said)
          .filter(Boolean) : [],
      note: commitmentNote || null,
      step: stepField ? {label: plain(stepField.querySelector(".listcheck__k")) || null, value: boxed(stepField)} : null,
      smaller: smallerBox ? {label: plain(smallerBox.querySelector(".listcheck__k")) || null, before: frame[0] || null,
                             value: boxed(smallerBox), after: frame[1] || null} : null,
      smaller_add: smallerAdd ? plain(smallerAdd) || null : null} : null;
  // spec 139 FR-3 (keel-web 175 FR-6): Keel's suggested row, set apart, with its served why under it
  // spec 149 FR-3 (keel-web 184 FR-1): and Keel's standalone suggestion drawn in the pattern (`data-keel=suggestion`)
  const suggested = Array.from(document.querySelectorAll("li.listrow--suggested, li.listrow[data-keel=suggestion]"))
      .map((li) => {
      const ta = li.querySelector("textarea");
      const why = li.querySelector("[data-testid=check-suggestion]") || li.querySelector("[data-testid=row-why]");
      return {row: ((ta && ta.value) || "").replace(/\\s+/g, " ").trim(),
              why: why ? said(why) || null : null};
  });
  // spec 143 FR-2 (keel-web 179 FR-1 to FR-3): what the review changed, as the Check draws it -- the band, each changed
  // row (its words as served, the founder's own under *Was:*, the why) and the rows put aside; read, never pressed
  const bandEl = document.querySelector("[data-testid=list-changed]");
  // spec 149 FR-3 (keel-web 184 FR-1, keel-cloud 243): one pattern for every row Keel changed -- Keel's row
  // (`li.listrow--keel[data-keel]`, `data-n`) with the words behind it on its line (*Reworded from "..."* / *In place of
  // "..."*, `row-line`), its why (`row-why`, a span in the line), and the record under the rows (`keel-changed`, each
  // entry's struck words, whose, reason, and *Replaced by* / *Reworded as*); 179's hooks still read on a web before 184
  const lineWords = (li) => { const k = li.querySelector("[data-testid=row-line] .listrow__keel-k");
      const m = k ? said(k).match(/^(?:Reworded from|In place of)\\s*["\u201c](.*)["\u201d]\\.?$/) : null;
      return m ? m[1].trim() || null : null; };
  const whyOf = (li) => li.querySelector("[data-testid=row-why]") ? said(li.querySelector("[data-testid=row-why]")) : null;
  const numOf = (li) => li.getAttribute("data-n") ? Number(li.getAttribute("data-n")) : null;
  const changedRows = Array.from(document.querySelectorAll("li.listrow"))
      .filter((li) => li.querySelector("[data-testid=row-changed]") || li.getAttribute("data-keel") === "reworded")
      .map((li) => {
      const ta = li.querySelector("textarea");
      const out = {row: ((ta && ta.value) || "").replace(/\\s+/g, " ").trim(),
              was: li.querySelector("[data-testid=row-was] .listrow__was-said")
                  ? said(li.querySelector("[data-testid=row-was] .listrow__was-said")) : lineWords(li),
              why: whyOf(li)};
      if (numOf(li) !== null) out.n = numOf(li);
      return out;
  });
  const inPlaceRows = Array.from(document.querySelectorAll("li.listrow[data-keel=in-place]")).map((li) => {
      const ta = li.querySelector("textarea");
      const out = {row: ((ta && ta.value) || "").replace(/\\s+/g, " ").trim(), in_place_of: lineWords(li),
                   why: whyOf(li)};
      if (numOf(li) !== null) out.n = numOf(li);
      return out;
  });
  const record = Array.from(document.querySelectorAll("[data-testid=keel-changed] [data-testid=keel-changed-entry]"))
      .map((li) => {
      const as = li.querySelector("[data-testid=keel-changed-as]");
      const out = {kind: li.getAttribute("data-kind"), whose: li.getAttribute("data-whose"),
                   struck: Array.from(li.querySelectorAll("s.keelrecord__struck")).map(said).filter(Boolean),
                   why: li.querySelector("[role=note]") ? said(li.querySelector("[role=note]")) : null,
                   now: as ? said(as).replace(/^(?:Replaced by|Reworded as)\\s*/, "") || null : null};
      if (numOf(li) !== null) out.n = numOf(li);
      return out;
  });
  const asideRows = Array.from(document.querySelectorAll("[data-testid=put-aside] [data-testid=put-aside-row]"))
      .map((li) => ({typed: li.querySelector("s") ? said(li.querySelector("s")) : said(li),
                     why: li.querySelector("[role=note]") ? said(li.querySelector("[role=note]")) : null}))
      .concat(record.filter((e) => e.kind === "replaced" || e.kind === "aside").map((e) => {
          const out = {typed: e.struck[0] || null, why: e.why};
          if (e.kind === "replaced" && e.now) out.replaced_by = e.now;
          if (e.whose === "keels") out.keels = true;
          return out;
      }));
  const review = (bandEl || changedRows.length || asideRows.length || inPlaceRows.length) ? {
      band: bandEl ? {line: said(bandEl.querySelector(".calib__changed-line") || bandEl),
                      why: bandEl.querySelector(".calib__changed-why") ? said(bandEl.querySelector(".calib__changed-why"))
                          : null} : null,
      changed: changedRows, put_aside: asideRows} : null;
  if (review && inPlaceRows.length) review.in_place = inPlaceRows;
  if (review && record.length) review.record = record;
  const ownRow = document.querySelector("[data-testid=answer-own-row] li.listrow");
  const notes = all("li.listrow--note, .listcheck__note");
  const dialog = document.querySelector("[role=dialog]");
  const scope = dialog || document.querySelector("main") || document.body;
  const optionSel = (dialog ? "[role=dialog] " : "") + "[role=radio], " + (dialog ? "[role=dialog] " : "") + "[role=checkbox]";
  const choices = Array.from(document.querySelectorAll(optionSel)).map(choice).filter((c) => c.label);
  // spec 119 FR-3 (keel-web 155 / 157): a Choose screen's title and intro, the founder's time box under the list (its
  // question, the count and unit as they stand, its hint) and the *Keel will test* box beside it (belief, bar, note)
  const box = document.querySelector("[data-testid=duration-input]");
  const unit = box && box.querySelector("[data-testid=duration-unit]");
  const keel = document.querySelector(".keeltest");
  // spec 132 FR-13 (keel-cloud 207's owed item; cycle 9 read only *what: {name}*): the idea screen's four boxes as they
  // stand -- the name, the what-it-is box (Keel's suggestion since 185, `idea_what` since 207), the how and the belief
  const value = (sel) => { const e = document.querySelector(sel); return e ? (e.value || "").trim() : null; };
  const idea = document.querySelector("#idea-what") ? {name: value("#idea-what"),
      whatItIs: value("[data-testid=idea-what-it-is]"), how: value("#idea-how"), belief: value("#idea-belief")} : null;
  return {kicker: one(".corridor__kicker, .iv-kicker, .guided-step__kicker"),
          question: one("[role=dialog] h2, h1.calib__q, h1.iv-q, .guided-step__question, h1"),
          hint: one(".calib__hint, .iv-tick, .iv-note, .ccard__sub"),
          options: options(optionSel),
          // spec 140 FR-1: every option with whether it is Keel's suggestion and its why -- only where one is drawn
          choices: choices.some((c) => c.suggested || c.note || c.changed) ? choices : null,
          review: review,
          row_notes: rowNotes.length ? rowNotes : null,
          rows: rows, note: notes.length ? notes : null, chips: all(".calib__chip, .iv-chips button"),
          title: one(".listcheck__title") || null, intro: one(".corridor__intro") || null,
          time_box: box ? {question: one("[data-testid=duration-input] .calib__durationq"),
                           count: ((box.querySelector("[data-testid=duration-count]") || {}).value || "").trim(),
                           unit: unit && unit.selectedOptions && unit.selectedOptions[0]
                               ? unit.selectedOptions[0].textContent.trim() : "",
                           units: unit ? Array.from(unit.options).map((o) => o.textContent.trim()) : [],
                           hint: one("[data-testid=duration-input] .calib__hint")} : null,
          keel_test: keel ? {belief: one(".keeltest .keeltest__t"), bar: one(".keeltest .keeltest__b"),
                             note: one("[data-testid=keeltest-note]") || null} : null,
          idea_boxes: idea, commitment: commitment,
          // spec 139 FR-3 (keel-web 175 FR-2, FR-1, FR-6, FR-7): the chip's line, Nobody else drawn, the suggested
          // rows, the own row above the Answer box
          leave_out_line: one("[data-testid=leave-out-line]") || null,
          nobody_else: !!document.querySelector("[data-testid=check-nobody-else]"),
          suggested: suggested.length ? suggested : null,
          own_row: ownRow ? said(ownRow) : null,
          text: (scope.innerText || "").slice(0, 6000)};
}"""


def _safe_slug(slug: str) -> str:
    return "".join(c if (c.isalnum() or c in "-_.") else "-" for c in slug).strip("-")[:70] or "screen"


# ------------------------------------------------------------------------- 3b. after the answers (spec 109 FR-1)
#
# keel-web's stage page (`DimensionStagePage`, `/p/{id}/s/{STAGE}`). Spec 117 FR-4: since keel-web 154 it names its
# parts, and the leg reads them by those ids first -- `stage-page` (`data-stage`), `stage-verdict`,
# `stage-dimension[data-dim][data-opens]`, `stage-dimension-open`, `dimension-chart`, `dimension-verdict`,
# `dimension-count` -- with the classes it read before 154 (`vectors_screens.Answers.vector_page`: `.corridor.answers`,
# `p.answers__headline`, `.dimrow[id=<key>]`, `button.dimrow__head`, `.dimrow__drawing`, `span.status`, `.sub`) as the
# fallback where an id is not drawn (a keel-web before 154). The rest has no id and keeps its class (`.dimrow__body`,
# the kicker, the title, the chart's own `.achart[data-chart]` / `ul.dimbars`, inside `dimension-chart`). Every read
# records `by_ids`, whether the page drew 154's ids. The Insights screen's are keel-web 077 / 095's (`report-insights`,
# `section.rp-ibox[data-dim]`, `insights-more` the fold, `insights-not-asked`).

#: The stage page as drawn: the kicker, the title, the verdict line, Keel's statement, the count line, the banner, one
#: row per dimension card (its number, name, belief, status word with its line, whether it opens), *What it measures*.
STAGE_JS = """() => {
  const t = (e) => e ? (e.innerText || e.textContent || "").replace(/\\s+/g, " ").trim() : "";
  const one = (sel, root) => t((root || document).querySelector(sel));
  const either = (id, cls, root) => (root || document).querySelector(`[data-testid=${id}]`)
      || (root || document).querySelector(cls);
  const main = document.querySelector("main") || document.body;
  const root = either("stage-page", ".corridor.answers");
  const named = Array.from(document.querySelectorAll("[data-testid=stage-dimension]"));
  const rows = (named.length ? named : Array.from(document.querySelectorAll(".dimrow"))).map((row) => ({
      dimension: row.getAttribute("data-dim") || row.getAttribute("id"), n: one(".dimrow__n", row),
      name: one(".dimrow__name", row), belief: one(".dimrow__belief", row),
      status: t(either("dimension-verdict", "span.status", row)),
      // spec 182 (keel-web 326): the head's ONE count; `dimension-verdict` is drawn only under an opened, callable card
      count: t(row.querySelector("[data-testid=dimension-count]")) || null,
      opens: row.hasAttribute("data-opens") ? row.getAttribute("data-opens") === "true"
          : !!row.querySelector("button.dimrow__head"),
      open: row.getAttribute("data-open") === "true"}));
  const within = (sel) => one(sel, root || undefined);
  // spec 129 (keel-web 164 W7): the kicker by its id (`stage-kicker`, *THE PROBLEM · 7 PEOPLE ANSWERED · 3 to 7
  // counted*), the class where a keel-web before 164 draws none
  return {page: {kicker: t(document.querySelector("[data-testid=stage-kicker]")) || within(".corridor__kicker"),
                 title: within(".ccard__title"),
                 headline: t(either("stage-verdict", ".answers p.answers__headline")),
                 statement: within(".ccard__sub"), foot: within(".rfoot"), decider: within("p.decider-banner"),
                 tally: t(document.querySelector("[data-testid=stage-tally]")) || null,
                 measures: within(".calib__belief .corridor__intro"), rows: rows,
                 stage: root ? root.getAttribute("data-stage") : null,
                 by_ids: !!document.querySelector("[data-testid=stage-page]")},
          text: (main.innerText || "").slice(0, 6000)};
}"""

#: One dimension card, opened: its title, the belief, the verdict (the status word, its insight line, the count under
#: it), *Asked:*, the bar line, the chart's kind, caption, legend and words, everyone who answered -- and its own text.
CARD_JS = """(key) => {
  const t = (e) => e ? (e.innerText || e.textContent || "").replace(/\\s+/g, " ").trim() : "";
  const row = Array.from(document.querySelectorAll("[data-testid=stage-dimension]"))
      .find((r) => r.getAttribute("data-dim") === key)
      || Array.from(document.querySelectorAll(".dimrow")).find((r) => r.getAttribute("id") === key);
  if (!row) return {chart: null, text: ""};
  const one = (sel) => t(row.querySelector(sel));
  const either = (id, cls) => row.querySelector(`[data-testid=${id}]`) || row.querySelector(cls);
  const drawing = either("dimension-chart", ".dimrow__drawing");
  const verdict = either("dimension-verdict", "span.status");
  const chart = drawing && drawing.querySelector(".achart");
  // spec 164 mirror 4 (keel-web 258 FR-6): Frequency is `data-chart="frequency"` -- its five bands, the two that count
  // for the founder `data-for` (`dimbar--for`), the caption over them; `window-*` only on a server serving `chart.window`
  const kind = chart ? (chart.getAttribute("data-chart") || "chart")
      : drawing && drawing.querySelector("ul.dimbars") ? "bars" : (drawing && drawing.children.length ? "strip" : null);
  // spec 118 FR-4 (keel-web 155 T005): the bar strip under the chart -- its mode, counted and bar, the label, the
  // marker's place, the cells by side and kind, the people axis (Prevalence)
  const strip = (el) => {
    const cells = Array.from(el.querySelectorAll(".barstrip__cell"));
    const by = (attr) => cells.reduce((acc, c) => { const k = c.getAttribute(attr) || "?"; acc[k] = (acc[k] || 0) + 1;
                                                      return acc; }, {});
    return {mode: el.getAttribute("data-mode"), counted: el.getAttribute("data-counted"), bar: el.getAttribute("data-bar"),
            label: t(el.querySelector("[data-testid=bar-strip-label]")) || null,
            marker: t(el.querySelector("[data-testid=bar-strip-marker]")) || null,
            axis: t(el.querySelector("[data-testid=bar-strip-axis]")) || null,
            // spec 129 (keel-web 164 W2, W3): the strip's own scale on its own line, *one cell per person · 7 counted[ ·
            // 2 empty until 5 are counted]* -- drawn under a value chart or a pick-two card's bars, none elsewhere
            people: t(el.querySelector("[data-testid=bar-strip-people]")) || null,
            sides: by("data-side"), kinds: by("data-kind"), cells: cells.length};
  };
  // spec 129 (keel-web 164 W3): the legend's chips one by one, joined with *·* (*at what you said · short of it*), never
  // one run of words; the legend's whole text where it draws no chip
  const legendEl = row.querySelector(".achart__legend");
  const chips = legendEl ? Array.from(legendEl.querySelectorAll(":scope > span")).map(t).filter(Boolean) : [];
  // spec 129 (keel-web 164 W3): the median's word under its tick (`.achart__midword`) apart from the tick row -- the
  // tick it labels and its word -- and the drawing's words without it (*0 1 2 3 4 5 6 7*, never *6 median 7*); the bar
  // strips are read apart (`strips`), so a chart's drawing does not run on into them
  const hiding = (els, read) => {
      const was = els.map((e) => e.style.display);
      els.forEach((e) => { e.style.display = "none"; });
      try { return read(); } finally { els.forEach((e, i) => { e.style.display = was[i]; }); }
  };
  const words = drawing ? Array.from(drawing.querySelectorAll(".achart__midword")) : [];
  const midwords = words.map((m) => ({tick: m.parentElement ? hiding([m], () => t(m.parentElement)) : null,
                                      word: t(m)}));
  const drawingWords = drawing ? hiding(words.concat(kind !== "strip"
      ? Array.from(drawing.querySelectorAll("[data-testid=bar-strip]")) : []), () => t(drawing)) : "";
  return {chart: {title: one(".dimrow__name"), belief: one(".dimrow__belief"), verdict: t(verdict),
                  insight: t(verdict && verdict.querySelector(".status__insight")),
                  count: t(either("dimension-count", "span.status .sub")),
                  asked: one(".dimrow__asked"), bar: one(".dimrow__said"), chart: kind,
                  caption: one(".achart__caption"), legend: chips.length ? chips.join(" · ") : one(".achart__legend"),
                  frequency_caption: one("[data-testid=frequency-caption]") || null,
                  line: one(".achart__linelabel"),
                  drawing: drawingWords, midwords: midwords,
                  rule: one("[data-testid=dimension-rule]") || null,
                  count_line: one("[data-testid=dimension-count-line]") || null,
                  so: one("[data-testid=dimension-so]") || null,
                  asked_line: one("[data-testid=dimension-asked]") || null,
                  // spec 182 (keel-web 326): the line under the one chart -- needed, the expectation, and More or the
                  // served call; the founder's mark. The ids 326 removed (bar-strip*, dimension-count-line,
                  // dimension-rule, dimension-so, founder-range, most-often, problem-you-named, chart-caption) read
                  // null on a 326 page and fail nothing
                  under: one("[data-testid=dimension-under]") || null,
                  needed: one("[data-testid=dimension-needed]") || null,
                  expectation: one("[data-testid=dimension-expectation]") || null,
                  more: one("[data-testid=dimension-more]") || null,
                  founder_mark: one("[data-testid=card-founder-mark]") || null,
                  chart_kind: drawing ? drawing.getAttribute("data-chart") : null,
                  strips: Array.from(row.querySelectorAll("[data-testid=bar-strip]")).map(strip),
                  parts: Array.from(row.querySelectorAll("[data-testid=price-part]")).map((part) => ({
                      step: part.getAttribute("data-step"), head: t(part.querySelector(".achart__parthead")),
                      strip: part.querySelector("[data-testid=bar-strip]")
                          ? strip(part.querySelector("[data-testid=bar-strip]")) : null})),
                  bars: Array.from(row.querySelectorAll("li.dimbar")).map((li) => ({
                      label: t(li.querySelector("span")), side: li.getAttribute("data-side"),
                      side_word: t(li.querySelector(".dimbar__side")) || null,
                      for: li.getAttribute("data-for") === "true",
                      count: t(li.querySelector(":scope > span:last-child")) || null,
                      founder_band: li.hasAttribute("data-founder-band")})),
                  marks: Object.fromEntries(["founder-range", "most-often", "chart-caption", "problem-you-named",
                      "current-solution-line", "benefit-limit", "strip-unit", "strip-median", "ability-values"]
                      .map((id) => [id, one(`[data-testid=${id}]`) || null])),
                  people: Array.from(row.querySelectorAll("ul.dimpeople li")).map((li) => ({
                      name: t(li.querySelector("span")), read: t(li.querySelector(".dimpeople__read")),
                      side: li.getAttribute("data-side")
                          || (li.querySelector("[data-testid=dimension-person]") || {getAttribute: () => null})
                              .getAttribute("data-side"),
                      why: t(li.querySelector("[data-testid=dimension-person-why]")) || null,
                      band: t(li.querySelector("[data-testid=dimension-person-band]")) || null})),
                  // spec 182 (keel-web 326): the people as 326 draws them -- the tone, the reason, the muted line
                  persons: Array.from(row.querySelectorAll("[data-testid=dimension-person]")).map((p) => ({
                      tone: p.getAttribute("data-tone"), text: t(p),
                      quote: t(p.querySelector("[data-testid=dimension-person-quote]")) || null,
                      why: t(p.querySelector("[data-testid=dimension-person-why]")) || null}))},
          open: !!row.querySelector(".dimrow__body"), by_ids: row.getAttribute("data-testid") === "stage-dimension",
          strip_drawn: !!row.querySelector("[data-testid=bar-strip]"),
          text: t(row).slice(0, 6000)};
}"""

#: The Insights screen: per box its line, status, state, head, the question asked, its groups with their counts, how
#: many quotes and folds; the empty state; the not-asked lines; how many `insights-open` links and folds -- and its text.
INSIGHTS_JS = """() => {
  const t = (e) => e ? (e.innerText || e.textContent || "").replace(/\\s+/g, " ").trim() : "";
  const view = document.querySelector("[data-testid=report-insights]");
  if (!view) return {insights: null, text: ""};
  const boxes = Array.from(view.querySelectorAll("section.rp-ibox")).map((box) => ({
      dimension: box.getAttribute("data-dim"), status: box.getAttribute("data-status"),
      state: box.getAttribute("data-state"), head: t(box.querySelector(".rp-ihead")),
      concern: t(box.querySelector(".rp-concern")),
      themes: Array.from(box.querySelectorAll("ol.rp-themes > li")).map((li) => ({
          label: t(li.querySelector(".rp-themes__label")),
          count: t(li.querySelector(".rp-themes__n")).replace(/[()]/g, "")})),
      quotes: box.querySelectorAll(".rp-quote").length,
      folds: box.querySelectorAll("[data-testid=insights-more]").length,
      // spec 118 FR-4 (keel-web 155 T014, T017): the box header as served -- status line, belief, count line, and the
      // second stem's group (`alsoHeading`)
      status_line: t(box.querySelector("[data-testid=insights-status-line]")) || null,
      belief: t(box.querySelector("[data-testid=insights-belief]")) || null,
      count_line: t(box.querySelector("[data-testid=insights-count-line]")) || null,
      also: t(box.querySelector("[data-testid=insights-also]")) || null}));
  return {insights: {boxes: boxes, empty: t(view.querySelector(".rp-inone")) || null,
                     not_asked: Array.from(view.querySelectorAll("[data-testid=insights-not-asked] li")).map(t),
                     opens: view.querySelectorAll("[data-testid=insights-open]").length,
                     folds: view.querySelectorAll("[data-testid=insights-more]").length},
          text: (view.innerText || "").slice(0, 8000)};
}"""

#: The first fold still shut on the Insights screen: its box's line, or null when every fold is open.
FOLD_JS = """() => {
  const more = document.querySelector("[data-testid=report-insights] [data-testid=insights-more]");
  if (!more) return null;
  const box = more.closest("section.rp-ibox");
  return box ? (box.getAttribute("data-dim") || "") : "";
}"""

#: Spec 117 FR-4 (keel-web 154): a dimension card by its id, the class as the fallback (a CSS selector list: either).
STAGE_ROW = "[data-testid=stage-dimension], .dimrow"
#: The card's head button and its body: 154's id, then the class; the body has no id (the class alone).
CARD_OPEN = ("[data-testid=stage-dimension-open]", "button.dimrow__head")
CARD_BODY = ".dimrow__body"
INSIGHTS_VIEW = "[data-testid=report-insights]"
INSIGHTS_TAB = "[data-testid=report-views] button[role=tab][data-view=insights]"
FOLD_BUTTON = "[data-testid=report-insights] [data-testid=insights-more] >> nth=0"
#: How many folds the leg presses at most (a fold that will not open is pressed no more than this).
MAX_FOLDS = 12
#: The slugs, and so the file names, of the three kinds (FR-1).
AFTER_SLUG = {"stage": "stage", "dimension": "dimension-{key}", "insights-screen": "insights",
              "fold": "insights-more-{key}"}


def card_selector(key: str, part: str | tuple[str, str] = "") -> str:
    """One dimension card's selector on the stage page, and a part: keel-web 154's `stage-dimension[data-dim=<key>]`
    first, then the class `DimensionRow` drew before it (`.dimrow[id=<key>]`), as one CSS selector list (spec 117
    FR-4). A part given as `(id selector, class selector)` (`CARD_OPEN`) is read the same way."""
    by_id, by_class = (part, part) if isinstance(part, str) else part
    return ", ".join(sel + (f" {inner}" if inner else "") for sel, inner in (
        (f"[data-testid=stage-dimension][data-dim='{key}']", by_id), (f".dimrow[id='{key}']", by_class)))


#: Spec 134 FR-3: what a Check screen's record takes from the shot after the founder's edit.
AFTER_EDIT_FIELDS = ("file", "rows", "note", "keel_test", "text", "url",
                     # spec 140 FR-1 / FR-2: the suggested rows and the Commitment check's boxes, as the founder left them
                     "suggested", "commitment")


@dataclass
class Camera:
    """FR-3's screenshots. `founder` is handed to every founder page object (`Corridor.camera`, `Interviews.camera`,
    `create_project(camera=)`); `respondent(person, page)` answers a callable for the one person a link it watches and
    None for everyone else. A shot never fails the journey: a failure is recorded on the shot."""
    run_dir: Path
    page: Any
    watched: dict                                  # link -> the person whose screens are taken
    founder_shots: list = field(default_factory=list)
    respondent_shots: dict = field(default_factory=dict)
    #: Spec 109 FR-1: the screens after the answers, numbered on their own (`founder-after-NN-...`).
    after_shots: list = field(default_factory=list)
    #: Spec 119 FR-8: the page as it stood when a model job was refused and retried (`failed-NN-<what>-<reason>.png`) --
    #: evidence beside the findings, never a founder screen: no reader scores it.
    failure_shots: list = field(default_factory=list)
    _taken: set = field(default_factory=set)

    @property
    def directory(self) -> Path:
        path = Path(self.run_dir) / SCREENS_DIR
        path.mkdir(parents=True, exist_ok=True)
        return path

    def _take(self, page, name: str, slug: str) -> dict:
        shot: dict = {"file": f"{SCREENS_DIR}/{name}", "slug": slug, "url": None}
        try:
            try:
                page.evaluate("document.fonts.ready")
            except Exception:  # noqa: BLE001 - a font wait never blocks evidence
                pass
            shot["url"] = page.url
            shot.update(page.evaluate(READ_JS) or {})
            page.screenshot(path=str(self.directory / name), full_page=True)
        except Exception as missed:  # noqa: BLE001 - recorded, never raised: the camera is evidence, not a step
            shot["error"] = repr(missed)[:300]
        return shot

    def after(self, slug: str, read: str, arg: Any = None) -> dict:
        """Spec 109 FR-1: one screen after the answers -- `founder-after-NN-<slug>.png`, full page, with what `read` (a
        `STAGE_JS` / `CARD_JS` / `INSIGHTS_JS`) drew. Recorded, never raised, as every shot."""
        n = len(self.after_shots) + 1
        shot: dict = {"n": n, "file": f"{SCREENS_DIR}/founder-after-{n:02d}-{_safe_slug(slug)}.png", "slug": slug,
                      "url": None}
        try:
            try:
                self.page.evaluate("document.fonts.ready")
            except Exception:  # noqa: BLE001 - a font wait never blocks evidence
                pass
            shot["url"] = self.page.url
            shot.update((self.page.evaluate(read, arg) if arg is not None else self.page.evaluate(read)) or {})
            self.page.screenshot(path=str(self.directory / Path(shot["file"]).name), full_page=True)
        except Exception as missed:  # noqa: BLE001 - recorded, never raised: the camera is evidence, not a step
            shot["error"] = repr(missed)[:300]
        self.after_shots.append(shot)
        return shot

    def evidence(self, slug: str, why: str | None = None) -> None:
        """Spec 119 FR-8: one screenshot of the page as it stood when a job was refused -- kept apart from the founder's
        screens (`failure_shots`), named by what failed and its served reason, so a waiting state is never scored."""
        n = len(self.failure_shots) + 1
        shot = {"n": n, **self._take(self.page, f"failed-{n:02d}-{_safe_slug(slug)}.png", f"failed-{slug}")}
        shot["why"] = why
        self.failure_shots.append(shot)

    def after_edit(self, slug: str) -> None:
        """Spec 134 FR-3: the founder screen `slug` (its last shot) taken again as the founder left it, after typing their
        own rows over Keel's draft -- `founder-NN-<slug>-after-edit.png`, the same number -- and its record moved to that
        read (rows, the *Keel will test* box, the note, the text, the file); what Keel drew first is kept under
        `before_edit`. Recorded, never raised, as every shot; nothing where the slug was never shot."""
        shot = next((s for s in reversed(self.founder_shots) if s.get("slug") == slug), None)
        if shot is None:
            return
        again = self._take(self.page, f"founder-{shot['n']:02d}-{_safe_slug(slug)}-after-edit.png", slug)
        if again.get("error"):
            shot["after edit camera error"] = again["error"]
            return
        shot["before_edit"] = {k: shot.get(k) for k in AFTER_EDIT_FIELDS if shot.get(k) not in (None, "", [], {})}
        for k in AFTER_EDIT_FIELDS:
            shot[k] = again.get(k)
        shot["edited"] = True

    def founder(self, slug: str) -> None:
        """One founder screen. The send screen is taken once (its first opening), not once a person."""
        if slug.startswith("send-"):
            if slug in self._taken:
                return
            self._taken.add(slug)
        n = len(self.founder_shots) + 1
        self.founder_shots.append({"n": n, **self._take(self.page, f"founder-{n:02d}-{_safe_slug(slug)}.png", slug)})

    def respondent(self, person, page) -> Callable[[str], None] | None:
        link = getattr(person, "link", None)
        if self.watched.get(link) != getattr(person, "person", None):
            return None
        shots = self.respondent_shots.setdefault(link, {"person": person.person, "shots": []})["shots"]
        word = LINK_SLUG.get(link, str(link).lower())

        def shoot(slug: str) -> None:
            n = len(shots) + 1
            shots.append({"n": n, **self._take(page, f"respondent-{word}-{n:02d}-{_safe_slug(slug)}.png", slug)})
        return shoot


def watched_people(people: list) -> dict:
    """One person a link whose walk serves every screen: on the primary link the first who passed the gate with a
    story typed and no chip (so the gate, every item and the reveal are drawn), else the first; on the decision-maker's
    link the first."""
    out: dict = {}
    for p in people:
        if p.link in out:
            continue
        if p.link == "PRIMARY" and not (p.recency and (p.story or "").strip() and not p.anchor_chip):
            continue
        out[p.link] = p.person
    for p in people:
        out.setdefault(p.link, p.person)
    return out


def _after_stages(j) -> list[str]:
    """The study's stages, in the ship's order (FR-1): money alone one, the three-study cycle one each, ALL three."""
    from harness import vectors_script as vs                       # noqa: PLC0415
    return list(vs.scope_vectors(j.entry))


def _pass_report_sheet(j) -> None:
    from harness import vectors_screens as vs_screens               # noqa: PLC0415
    vs_screens.pass_teaching_sheet(j.page, j.recorder, j.web_base, "report")


def answers_leg(j, cam: "Camera", *, stages: list[str] | None = None, pass_sheet: Callable | None = None,
                timeout_s: float = 30.0) -> dict:
    """Spec 109 FR-1, the answers leg: once per study, after the answers have settled, the founder opens (a) each of the
    study's stage pages `/p/{id}/s/{STAGE}` and shoots it, then opens every dimension card that opens, in order, and
    shoots each opened with its chart; (b) the Insights screen `/p/{id}#insights`, shot once, then once more per fold
    pressed (`insights-more`, *and N more*). Nothing else (no Pilot tab, no People row). What it read is on the camera
    (`cam.after_shots`); this returns what it did -- the stages, the cards not opened and why, the folds, the errors --
    and never raises: the leg is evidence, never a step that fails the walk."""
    page, base, pid = j.page, str(j.web_base).rstrip("/"), j.project_id
    stages = _after_stages(j) if stages is None else list(stages)
    passing = _pass_report_sheet if pass_sheet is None else pass_sheet
    done: dict = {"stages": [], "not_opened": [], "folds": [], "errors": []}
    for stage in stages:
        try:
            page.goto(f"{base}/p/{pid}/s/{stage}", wait_until="load")
            page.wait_for_selector(STAGE_ROW, state="visible", timeout=timeout_s * 1000)
        except Exception as missed:  # noqa: BLE001
            done["errors"].append({"stage": stage, "at": "the stage page", "error": repr(missed)[:300]})
            continue
        shot = cam.after(AFTER_SLUG["stage"], STAGE_JS)
        shot.update(kind="stage", stage=stage, dimension=None)
        done["stages"].append(stage)
        for row in ((shot.get("page") or {}).get("rows") or []):
            key = row.get("dimension")
            if not key:
                continue
            if not row.get("opens"):
                done["not_opened"].append({"stage": stage, "dimension": key,
                                           "why": "the card does not open (keel-web: a LEFT_OUT row has no body)"})
                continue
            try:
                body = card_selector(key, CARD_BODY)
                if not page.evaluate("(sel) => !!document.querySelector(sel)", body):
                    page.click(card_selector(key, CARD_OPEN))
                page.wait_for_selector(body, state="visible", timeout=10_000)
            except Exception as missed:  # noqa: BLE001
                done["errors"].append({"stage": stage, "dimension": key, "at": "opening the card",
                                       "error": repr(missed)[:300]})
                continue
            card = cam.after(AFTER_SLUG["dimension"].format(key=key), CARD_JS, key)
            card.update(kind="dimension", stage=stage, dimension=key)
    try:
        page.goto(f"{base}/p/{pid}#insights", wait_until="load")
        try:
            passing(j)
        except Exception as missed:  # noqa: BLE001 - a sheet not passed is read as it stands
            done["errors"].append({"at": "the report's sheet", "error": repr(missed)[:300]})
        try:
            page.wait_for_selector(INSIGHTS_VIEW, state="visible", timeout=timeout_s * 1000)
        except Exception:  # noqa: BLE001 - the hash did not pick the view: the tab, as a founder would press it
            page.click(INSIGHTS_TAB)
            page.wait_for_selector(INSIGHTS_VIEW, state="visible", timeout=timeout_s * 1000)
    except Exception as missed:  # noqa: BLE001
        done["errors"].append({"at": "the Insights screen", "error": repr(missed)[:300]})
        return done
    shot = cam.after(AFTER_SLUG["insights-screen"], INSIGHTS_JS)
    shot.update(kind="insights-screen", stage=None, dimension=None)
    for _ in range(MAX_FOLDS):
        try:
            key = page.evaluate(FOLD_JS)
            if key is None:
                break
            page.click(FOLD_BUTTON)
        except Exception as missed:  # noqa: BLE001
            done["errors"].append({"at": "a fold of the Insights screen", "error": repr(missed)[:300]})
            break
        fold = cam.after(AFTER_SLUG["fold"].format(key=key or "line"), INSIGHTS_JS)
        fold.update(kind="fold", stage=None, dimension=key or None)
        done["folds"].append(key)
    return done


def after_screens(cam: "Camera | None") -> list[dict]:
    """Spec 109 FR-1: `backtest.json`'s `after_screens` -- one record a §B screen (`stage`, `dimension`,
    `insights-screen`), in the order shot; the Insights screen's folds nested under it (`folds`), its words and boxes
    those of its last shot, every fold open."""
    out: list[dict] = []
    for shot in (cam.after_shots if cam else []):
        kind = shot.get("kind")
        record = {k: shot.get(k) for k in ("n", "kind", "stage", "dimension", "file", "url")}
        record["screen"] = shot.get("slug")
        if shot.get("error"):
            record["camera error"] = shot["error"]
        if kind == "fold" and out and out[-1]["kind"] == "insights-screen":
            screen = out[-1]
            screen["folds"].append({**{k: shot.get(k) for k in ("n", "file")}, "line": shot.get("dimension")})
            if shot.get("insights") is not None:
                screen["insights"], screen["text"] = shot.get("insights"), shot.get("text")
            continue
        if kind == "stage":
            record["page"] = shot.get("page")
        elif kind == "dimension":
            record["chart"] = shot.get("chart")
        elif kind == "insights-screen":
            record.update(insights=shot.get("insights"), folds=[])
        else:
            continue
        record["text"] = shot.get("text")
        out.append(record)
    return out


# --------------------------------------------------------------------------------------------- the run's seam

@dataclass
class Backtest:
    """What `corpus_scenario.run(..., backtest=...)` calls: `sign_in`, `camera`, `lap` (each leg's wall time), `after`
    (the export) and `finish` (the transcript, whatever happened)."""
    run_dir: Path
    stack: Any
    patience: float = PATIENCE
    contract_dir: str = CONTRACT_DIR
    started: float = field(default_factory=time.monotonic)
    legs: list = field(default_factory=list)
    founder_identity: Any = None
    me_at_signup: dict = field(default_factory=dict)
    export: dict | None = None
    cam: Camera | None = None
    themes_settled: dict | None = None
    #: Spec 109 FR-1: what the answers leg did (`answers_leg`): the stages, the cards not opened, the folds, the errors.
    answers: dict | None = None
    #: Spec 066 FR-1: which door the founder came through -- `keel` (spec 062) or `host` (the founder's own CLI).
    door: str = DEFAULT_DOOR
    host: str | None = None
    #: Spec 071 FR-4: the study's scope the entry is walked under -- ALL unless `--scope` / `SCOPE=` named another.
    scope: str = DEFAULT_SCOPE
    #: Spec 106 FR-2: how many people the study sends on the person's own link (`PEOPLE=`); None sends every one.
    people: int | None = None
    #: Spec 126 FR-2: whether the founder's typed texts go through the typist (`TYPOS=1`), and the typos typed.
    typos: bool = False
    typed: list = field(default_factory=list)
    #: Spec 066 FR-2: the runtime the back-test started on the host door, and what the door read.
    runtime: HostRuntime | None = None
    door_facts: dict = field(default_factory=dict)
    jobs_on_the_host: dict | None = None

    def __post_init__(self):
        if self.door == "host":
            from harness import agent_host                         # noqa: PLC0415
            self.host = self.host or "claude"
            # FR-4: the host's own job wait, or the back-test's where that is already longer
            self.patience = max(self.patience, agent_host.host_type(self.host).keels_ai_job_wait_s / 60.0)

    @property
    def keel_home(self) -> Path:
        return Path(self.run_dir) / KEEL_HOME_DIR

    # ---------------------------------------------------------------------------------------- 2. the founder

    def identity(self):
        """The back-test founder on the local stub: registered now (`POST /identities`), or -- registered earlier on
        this same stub process -- the same one again."""
        from stack import remote                                  # noqa: PLC0415
        from stack.auth import StubFounder                        # noqa: PLC0415
        label = f"back-test · {time.strftime('%Y-%m-%d', time.gmtime())}"
        try:
            return remote.register_cell_identity(self.stack, label, name=IDENTITY_NAME, id=IDENTITY_ID,
                                                  email=IDENTITY_EMAIL)
        except remote.RegistryRefused as refused:
            if getattr(refused, "status", None) != 409:
                raise
            from stack.stub_oidc.registry import SUB_PREFIX       # noqa: PLC0415
            return StubFounder(id=IDENTITY_ID, sub=f"{SUB_PREFIX}{IDENTITY_ID}", email=IDENTITY_EMAIL,
                               name=IDENTITY_NAME)

    def sign_in(self, j):
        if self.door == "host":
            return self.sign_in_through_the_host(j)
        return self.sign_up_on_keels_ai(j)

    def sign_up_on_keels_ai(self, j):
        """FR-2: signed up through keel-web's /signup as the back-test founder; held before anything is asked of Keel's
        AI -- keel-cloud said *Keel's AI is ON* at boot, `/v2/me` reads `aiPath: KEEL` and the founder's email, and that
        email is outside `fake-for`."""
        from harness.browser import Auth, Landing                 # noqa: PLC0415
        from stack.config import REPO_ROOT                        # noqa: PLC0415
        founder = self.identity()
        cloud_log = REPO_ROOT / "runs" / ".stack" / "cloud.log"
        listed = fake_for()
        with j.recorder.step("back-test (spec 062 FR-2): keel-cloud booted with Keel's AI on, and the founder is outside "
                             "fake-for", party="stack", kind="assert") as h:
            h.record_assert({"cloud log": KEEL_AI_ON, "fake-for": f"does not match {IDENTITY_EMAIL}"},
                            {"keel ai on": keel_ai_on(cloud_log), "fake-for": listed,
                             "in fake-for": in_fake_for(founder.email, listed)})
            assert keel_ai_on(cloud_log), (f"keel-cloud's log ({cloud_log}) never said {KEEL_AI_ON!r}: the key did not "
                                           "reach it, so every job would fail KEEL_AI_DISABLED")
            assert not in_fake_for(founder.email, listed), (founder.email, listed)
        Auth(j.page, j.recorder, j.web_base).sign_up(founder)
        Landing(j.page, j.recorder, j.web_base).visit()
        with j.recorder.step("back-test (spec 062 FR-2): the account is on Keel's AI -- /signup made it, aiPath KEEL, "
                             "the grant on the wire", party="founder", kind="assert") as h:
            me = j.get("/v2/me") or {}
            self.me_at_signup = {k: me.get(k) for k in ("aiPath", "email", "name", "creditsAvailable")}
            h.record_assert({"aiPath": "KEEL", "email": IDENTITY_EMAIL}, self.me_at_signup)
            assert me.get("aiPath") == "KEEL", me
            assert (me.get("email") or "").lower() == IDENTITY_EMAIL, me
        self.founder_identity = founder
        return founder

    # ------------------------------------------------------------------------------ 2b. the host door (spec 066)

    def start_runtime(self, stack) -> HostRuntime:
        """FR-2: keel-connect-skill's runtime from the sibling checkout `stack.toml` names, on this stack's cloud, its
        home and launch log inside the run -- with the founder's own Claude Code login."""
        checkout = Path(stack.keel_connect_skill)
        self.runtime = HostRuntime(keel_home=self.keel_home,
                                   argv=runtime_argv(stack.cloud_base_url, self.keel_home, host_name=self.host),
                                   cwd=checkout, env=runtime_env(pythonpath=str(checkout)))
        self.runtime.start()
        return self.runtime

    def sign_in_through_the_host(self, j):
        """Spec 066 FR-3: the runtime started first (keel-cloud decides the account's AI from the door it is created
        through), its code read off the launch log, the back-test founder signed in with that code and the device
        approved at `/connect` -- S-012's two steps (`preludes.sign_in_with_the_code`, `preludes.approve_at_connect`)
        -- then held before anything is asked of Keel: `/v2/me` reads `aiPath` `OWN`, and the heartbeat is connected."""
        from evals import preludes                                 # noqa: PLC0415
        from harness.browser import Auth, Landing                  # noqa: PLC0415
        from harness.evidence import write_block                   # noqa: PLC0415
        founder = self.identity()
        ready = host_readiness(self.host)
        self.door_facts = {"door": "host", "host": self.host, "words": HOST_DOOR_WORDS,
                           "cli": {k: ready.get(k) for k in ("version", "loggedIn", "authMethod",
                                                             "oauth token in the shell", "CLAUDE_CONFIG_DIR")},
                           "model": ("per job: keel-cloud's routing table for claude (the job's `model.claude` and "
                                     "`effort.claude`), else the CLI's default -- the runtime has no session-wide pin"),
                           "keel-connect-skill": connect_skill_versions(Path(j.stack.keel_connect_skill)),
                           "runtime": {"home": f"{KEEL_HOME_DIR}/", "log": f"{KEEL_HOME_DIR}/{RUNTIME_LOG}"}}
        write_block(Path(self.run_dir), "backtest door", self.door_facts)
        with j.recorder.step("back-test (spec 066 FR-2): the runtime is started from keel-connect-skill's checkout on "
                             "the founder's own Claude Code, and its launch log prints the device code",
                             party="stack", kind="protocol") as h:
            runtime = self.start_runtime(j.stack)
            code, uri = runtime.wait_for_code(USER_CODE_WAIT_S)
            beat = runtime.heartbeat()
            h.record_wire({"argv": runtime.argv, "cwd": str(runtime.cwd), "log": str(runtime.log_path)},
                          {"pid": runtime.proc.pid, "user_code": code, "verification_uri": uri,
                           "heartbeat": beat, "log": runtime.log()[:2000],
                           "cli": self.door_facts["cli"]})
        from harness import agent_host                             # noqa: PLC0415
        with j.recorder.step("back-test (spec 066 FR-3): a runtime is really there, waiting -- the heartbeat says "
                             "`awaiting_approval` and the launch log carries the code and this stack's /connect",
                             party="stack", kind="assert") as h:
            h.record_assert({"state": agent_host.STATE_AWAITING_APPROVAL, "KEEL_USER_CODE=": "XXXX-XXXX",
                             "KEEL_VERIFICATION_URI=": f"{j.web_base}/connect"},
                            {"heartbeat": beat, "user_code": code, "verification_uri": uri,
                             "alive": runtime.alive()})
            assert ready.get("refusal") is None, ready.get("refusal")
            assert agent_host.looks_like_a_user_code(code), (
                f"no `KEEL_USER_CODE=` in {runtime.log_path} within {USER_CODE_WAIT_S:.0f} s: {runtime.log()[:600]!r}")
            assert uri and uri.startswith(f"{j.web_base}/connect"), uri
            assert (beat or {}).get("state") == agent_host.STATE_AWAITING_APPROVAL, beat
        auth = Auth(j.page, j.recorder, j.web_base)
        preludes.sign_in_with_the_code(auth, j.recorder, founder, code)
        preludes.approve_at_connect(j.page, j.recorder, code, uri, label="back-test (spec 066 FR-3)", timeout_s=60)
        Landing(j.page, j.recorder, j.web_base).visit()
        preludes.own_ai_door(j.page, j.recorder, j.stack, j.get, through_the_code_story=True)
        with j.recorder.step("back-test (spec 066 FR-3): the account is on the founder's own AI -- aiPath OWN, the "
                             "back-test founder -- and the runtime's heartbeat is connected, before anything is "
                             "asked of Keel", party="founder", kind="assert") as h:
            me = j.get("/v2/me") or {}
            beat = runtime.wait_for_connected(CONNECTED_WAIT_S)
            self.me_at_signup = {k: me.get(k) for k in ("aiPath", "email", "name", "creditsAvailable")}
            h.record_assert({"aiPath": "OWN", "email": IDENTITY_EMAIL, "heartbeat": STATE_CONNECTED},
                            {**self.me_at_signup, "heartbeat": beat, "alive": runtime.alive()})
            said = host_door_refusal(me)
            assert said is None, said
            assert (beat or {}).get("state") == STATE_CONNECTED, (
                f"the runtime's heartbeat never said {STATE_CONNECTED!r} after the approval: {beat}")
        self.founder_identity = founder
        return founder

    def stop_runtime(self) -> dict | None:
        """FR-5: the runtime stopped, passed or not (idempotent); `None` on the KEEL door."""
        if self.runtime is None:
            return None
        try:
            return self.runtime.stop()
        except Exception as missed:  # noqa: BLE001 - recorded, never raised: teardown must not mask the run
            return {"error": repr(missed)[:300], "alive after": self.runtime.alive()}

    def check_the_host_answered(self, j) -> None:
        """FR-3: every job that landed was answered by the host -- `execution.host` is `claude` and its model is named
        (keel-cloud's interactions, read as `keel_host.jobs_with_their_execution` reads them)."""
        from harness import keel_host                              # noqa: PLC0415
        with j.recorder.step(f"back-test (spec 066 FR-3): every job was answered by the founder's own CLI -- "
                             f"execution.host {self.host}, its model named", party="stack", kind="assert") as h:
            interactions = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
            per_job = keel_host.jobs_with_their_execution(j.get, interactions)
            self.jobs_on_the_host = host_door_jobs(per_job, self.host)
            h.record_assert({"host": self.host, "model": "named", "bad": []}, self.jobs_on_the_host)
            assert self.jobs_on_the_host["completed"] > 0, self.jobs_on_the_host
            assert not self.jobs_on_the_host["bad"], self.jobs_on_the_host["bad"]

    def pass_welcome(self, j, *, timeout_s: float = 30.0) -> dict:
        """The guide's welcome over the project's first screen, passed by with Skip (the golden journeys judge it in
        `leg_welcome`; here it is not the subject). Waited for up to `timeout_s`, not `MarketStep.start`'s 5 s: on a
        fresh local stack vite compiles the sheet's lazy chunk on its first request, and the dry run of 2026-10-22 saw
        it land after the 5 s pass and cover the context step's Save."""
        from harness import vectors_screens as vs_screens          # noqa: PLC0415
        sheet = vs_screens.GuideWelcome(j.page, j.recorder, j.web_base)
        if not sheet.present(timeout_s=timeout_s):
            return {"shown": False}
        return {"shown": True, **sheet.skip()}

    def camera(self, j) -> Camera:
        """The camera -- and, set here because it is the back-test's alone, the retries a founder would press
        (`Journey.retries`, `RETRIES`): a refused model result is a finding, recorded, and the walk goes on. Spec 146
        FR-1: and the back-test's own flag (`Journey.backtest`), which the Importance wire probe reads -- the retries
        can be spent, the flag cannot."""
        j.retries = RETRIES
        j.backtest = True
        self.cam = Camera(run_dir=self.run_dir, page=j.page, watched=watched_people(j.people))
        return self.cam

    def lap(self, name: str) -> None:
        """FR-4.5: the wall time since the last lap (or the start), named for the leg that just ended."""
        now = time.monotonic()
        since = self.legs[-1]["_at"] if self.legs else self.started
        self.legs.append({"leg": name, "seconds": round(now - since, 1), "_at": now})

    # ---------------------------------------------------------------------------------------------- 4. export

    def after(self, j) -> None:
        """FR-3: the 060/061 export at the last answer into `runs/<run>/export/`, names kept, no verdict gate. A
        refusal (a survivor of the withholding) is recorded, never raised: the transcript is the run's product.

        First the THEMES jobs are given time to land (062 follow-up, 2026-10-22): on the run of record (08-fresco) two
        were still QUEUED / RUNNING when the transcript was written, so the insights carried raw quotes and no
        grouping, which is the very classification the back-test judges. Up to `THEMES_WAIT_S`, never asserted."""
        from evals import sample_export                           # noqa: PLC0415
        self.themes_settled = _safe(lambda: themes_settle(j), None)
        # spec 109 FR-1: the answers settled, the founder reads the stage page, each card and the Insights screen
        if self.cam is not None:
            self.answers = _safe(lambda: answers_leg(j, self.cam), None)
        if self.door == "host":
            self.check_the_host_answered(j)
        try:
            result = sample_export.export_sample(j, Path(self.run_dir) / EXPORT_DIR, run_dir=self.run_dir, gated=False)
            self.export = {k: result[k] for k in ("card", "size", "dir", "people") if k in result}
            self.export["files"] = len(result["manifest"]["files"])
        except sample_export.SampleRefused as refused:
            self.export = {"refused": refused.reasons}

    # ------------------------------------------------------------------------------------------ 5. transcript

    def finish(self, j, *, passed: bool, failed_step: Any = None, ended_by: BaseException | None = None) -> dict:
        """FR-4: `backtest.json` and `backtest.md`, from whatever the journey reached. Never raises. On the host door
        (spec 066 FR-5) the runtime is stopped first, and its teardown is part of the record.

        Spec 149 FR-5: `reached_end` (the walk's last leg ran, `reached_end`) and, on a walk that did not reach its end,
        the stop named (`stop`, `walk_stop`: a rule, a product stop or a harness stop, the step or the leg it was in,
        and the words it ended on -- `ended_by`, the exception the journey raised, a stop outside any step included)."""
        teardown = self.stop_runtime()
        record: dict = {"spec": "062", "run": Path(self.run_dir).name, "passed": passed,
                        "failed_step": _step_name(failed_step),
                        "wall_s": round(time.monotonic() - self.started, 1),
                        "legs": [{k: v for k, v in leg.items() if k != "_at"} for leg in self.legs]}
        try:
            record.update(transcript(j, self))
        except Exception as broke:  # noqa: BLE001 - the transcript is evidence; it must never mask the run
            record["transcript_error"] = repr(broke)[:500]
        record["reached_end"] = reached_end(passed, record["legs"])
        stop = walk_stop(passed=passed, failed_step=record["failed_step"], legs=record["legs"],
                         stop_rule=record.get("stop_rule"), ended_by=ended_by)
        if stop is not None:
            record["stop"] = stop
        if self.door == "host":
            record["spec"] = "062+066"
            try:
                record.update(host_door_record(j, self, passed=passed, teardown=teardown))
            except Exception as broke:  # noqa: BLE001 - as the transcript: evidence never masks the run
                record["runtime"] = teardown
                record["host_door_error"] = repr(broke)[:500]
        try:
            (Path(self.run_dir) / RECORD).write_text(json.dumps(record, indent=2, ensure_ascii=False, default=str)
                                                     + "\n", encoding="utf-8")
            (Path(self.run_dir) / MARKDOWN).write_text(markdown(record), encoding="utf-8")
        except Exception as broke:  # noqa: BLE001
            (Path(self.run_dir) / "backtest_error.txt").write_text(repr(broke), encoding="utf-8")
        return record


#: keel-cloud `InteractionStatus` values of a job still to land (as `corpus_scenario.OPEN_STATUSES`).
_OPEN = {"PENDING", "CLAIMED", "RUNNING", "QUEUED", "DRAFT", "NEEDS_INPUT"}
THEMES_WAIT_S = 150


def themes_settle(j, *, timeout_s: float = THEMES_WAIT_S) -> dict:
    """Waits until no THEMES interaction of the project is open, or the timeout; returns what it saw (recorded in the
    transcript's `cost`.`not settled` either way). A founder read of the overview first, so keel-cloud 104's
    themes-on-return starts whatever is still due."""
    _safe(lambda: j.get(j.project("/overview")), None)
    deadline = time.monotonic() + timeout_s
    waited = 0.0
    while True:
        themes = [i for i in (j.get(f"/v2/inference-interactions?project_id={j.project_id}") or [])
                  if i.get("screen") == "THEMES"]
        open_ = [t.get("status") for t in themes if t.get("status") in _OPEN]
        # spec 064 FR-8 (keel-cloud 119 FR-4): and no insight still GROUPING
        standings = _safe(lambda: j.get(j.project("/standings")), {}) or {}
        grouping = [i.get("dimension") for i in standings.get("insights") or [] if i.get("state") == "GROUPING"]
        if (not open_ and not grouping) or time.monotonic() > deadline:
            return {"themes": len(themes), "open": open_, "grouping": grouping,
                    "notAsked": [n.get("dimension") for n in standings.get("notAsked") or []],
                    "waited_s": round(waited, 1)}
        time.sleep(2)
        waited += 2


#: Spec 149 FR-5: the legs a walk ends on (`corpus_scenario.run`'s laps) -- the whole study's report leg and a scoped
#: study's (`scope_journey.walk`), then the export. A walk whose last lap is one of them reached its end, whatever
#: failed after it (spec 064's deferred golden readings, an assertion at the close).
END_LEGS = ("leg_report and leg_one_currency", "leg_scoped_report", "export")
#: Spec 149 FR-5: the words of a product stop -- Keel's AI refused or failed past the walk's retries (an interaction's
#: terminal status in the words the walk raises), or a keel-cloud defect the walk stops on by name (spec 144 FR-1).
PRODUCT_STOP = re.compile(r"\b(?:FAILED|RESULT_INVALID|DOMAIN_REFUSED|APPLY_ERROR|JOB_FAILED|STATE_CONFLICT)\b"
                          r"|DEFECT \(keel-")
STOP_KINDS = ("rule", "product", "harness")


def reached_end(passed: bool, legs) -> bool:
    """Spec 149 FR-5: whether the walk reached its end -- it passed, or its last lap is one of `END_LEGS`."""
    laps = [leg.get("leg") for leg in legs or [] if isinstance(leg, dict)]
    return bool(passed) or (bool(laps) and laps[-1] in END_LEGS)


def walk_stop(*, passed: bool, failed_step: str | None, legs, stop_rule: dict | None = None,
              ended_by: BaseException | str | None = None) -> dict | None:
    """Spec 149 FR-5: a walk that did not reach its end, its stop named -- `{kind, step, after, said}`: `kind` `rule`
    (the gate's E7 / E9 past the repair turn, `stop_rule`), `product` (Keel's AI refused or failed past the retries, or
    a keel-cloud defect, `PRODUCT_STOP`) or `harness` (anything else the walk raised); `step` the step it failed in
    (None outside one), `after` the last leg it finished, `said` the words it ended on. None where it reached its end:
    a refusal the walk retried is never a stop -- it is counted on the gate line alone (spec 148 FR-7)."""
    if reached_end(passed, legs):
        return None
    laps = [leg.get("leg") for leg in legs or [] if isinstance(leg, dict)]
    said = " ".join(str(ended_by).split())[:600] if ended_by else None
    words = " ".join(filter(None, (said, failed_step)))
    kind = "rule" if isinstance(stop_rule, dict) else "product" if PRODUCT_STOP.search(words) else "harness"
    return {"kind": kind, "step": failed_step, "after": laps[-1] if laps else None, "said": said}


def stop_of_bundle(record: dict) -> dict | None:
    """Spec 149 FR-5: the stop of a bundle written before 149 (no `stop`), read off what it records -- None where it
    passed or its last lap is an end; else `walk_stop` over its step and laps, and where it names no step: its retried
    refusals (`failure_screens`, the walk's evidence of each) -- as many as the walk's retries (`RETRIES`) say the next
    refusal could not be retried: a product stop past the retries, in the leg after its last lap (`inferred`: the
    words it ended on are in the walk's log, not the bundle)."""
    passed, legs = bool(record.get("passed")), record.get("legs") or []
    if reached_end(passed, legs):
        return None
    stop = walk_stop(passed=passed, failed_step=record.get("failed_step"), legs=legs,
                     stop_rule=record.get("stop_rule"))
    shots = [s for s in record.get("failure_screens") or [] if isinstance(s, dict)]
    if stop["step"] is None and stop["kind"] == "harness" and len(shots) >= RETRIES:
        last = shots[-1]
        stop.update(kind="product", inferred=True,
                    said=f"{len(shots)} refusals of Keel's AI retried (the walk's {RETRIES} retries spent), the last "
                         f"at {last.get('slug')}; the refusal past them is in the walk's log")
    elif stop["step"] is None:
        stop["inferred"] = True
    return stop


def stop_said(stop: dict | None) -> str:
    """Spec 149 FR-5: one stop in the record's words -- *in {step}* or *after {leg}*, then *-- a {kind} stop: {said}*."""
    if not isinstance(stop, dict):
        return "no stop named"
    where = (f"in {str(stop['step']).split(':', 1)[0].strip()}" if stop.get("step")
             else f"after {stop.get('after')}" if stop.get("after") else "before its first leg")
    said = f": {stop['said']}" if stop.get("said") else ""
    return f"{where} -- a {stop.get('kind') or 'harness'} stop{said}"


def _step_name(step: Any) -> str | None:
    if step is None:
        return None
    return getattr(step, "name", None) or str(step)


def _sha(path: Path | None) -> str | None:
    if path is None or not Path(path).is_dir():
        return None
    try:
        return subprocess.run(["git", "-C", str(path), "rev-parse", "--short", "HEAD"], capture_output=True,
                              encoding="utf-8", timeout=10).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def _safe(read: Callable[[], Any], default: Any = None) -> Any:
    try:
        return read()
    except Exception as missed:  # noqa: BLE001 - one section's miss never loses the others
        return {"error": repr(missed)[:300]} if default is None else default


# --------------------------------------------------------------------------------- FR-4.1 the founder's screens

def _vector_of(key: str) -> str:
    return key.split(".", 1)[0].upper()


#: Spec 134 FR-3: what the founder did on a Check screen they left as Keel drew it.
CHECK_AS_DRAFTED = "saved as Keel drafted it"


def check_did(seen: dict) -> str:
    """Spec 134 FR-3: what the founder did on a Check screen, from what the walk recorded there -- *typed {n} of their own
    rungs over Keel's draft, then saved* where `list_check` typed rungs over Keel's redraft (spec 067 FR-2,
    `rungs_edited`), the rungs added into new rows named too (`rungs`), Importance's own further difficulties typed
    (`importance.added`); *saved as Keel drafted it* only where nothing was typed."""
    edited = len(((seen or {}).get("rungs_edited") or {}).get("edited") or [])
    added = len(((seen or {}).get("rungs") or {}).get("added") or [])
    typed = len(((seen or {}).get("importance") or {}).get("added") or [])
    done = []
    if edited:
        done.append(f"typed {edited} of their own rung{'s' if edited != 1 else ''} over Keel's draft")
    if added:
        done.append(f"typed {added} more of their own rung{'s' if added != 1 else ''} into new rows")
    if typed:
        done.append(f"typed {typed} more of their own difficult{'ies' if typed != 1 else 'y'} into the list")
    if not done:
        return CHECK_AS_DRAFTED
    return ", and ".join(done) + ", then saved"


#: Spec 144 FR-1: the suffix of a Check's second shot, taken after the review's band (`vectors_screens.REVIEWED_SUFFIX`).
REVIEWED_SUFFIX = "-reviewed"


def reviewed_did(seen: dict) -> str:
    """Spec 144 FR-1 (keel-web 180 FR-2): what the founder did on a Check the review changed, after the band -- read it
    and pressed Continue (the words it carried); nothing put back, nothing edited (spec 143 FR-2)."""
    pressed = (seen or {}).get("continue") or "Continue"
    # spec 149 FR-3 (keel-web 184): Keel's rows with the line under each (*Reworded from* / *In place of* / *Keel's
    # suggestion*) and the record of what Keel changed -- no *Was* any more
    return (f"read what Keel changed after their Save (the band, Keel's rows with the words they typed on the line under "
            f"each, the record of the rows put aside), then pressed {pressed} -- nothing put back, nothing edited")


def founder_answer(j, slug: str) -> Any:
    """The founder's answer from the file for one screen slug (what was typed or picked there)."""
    f = j.founder
    answers = {a.dimension: a for v in ("PROBLEM", "SOLUTION", "COMMERCIAL") for a in (f.calibration.get(v) or [])}
    if slug == "name":
        return f.project_name
    if slug == "market":
        return {"country": f.country, "region": f.region}
    if slug == "context":
        # spec 097 FR-3 (keel-web 141): where the window had its own page, 1 of 2 took the four fields alone
        if getattr(getattr(j, "corridor", None), "window_page", None) is not None:
            return dict(f.context_fields)
        return {**f.context_fields, "recall window": f.window.as_wire()}
    if slug == "context-window":
        page = j.corridor.window_page or {}
        return {"recall window": f.window.as_wire(), "picked with": page.get("via")}
    if slug in ("context-card",):
        return "Yes, that's it"
    if slug == "problem-seed":
        return f.problem_seed
    if slug == "problem-card":
        return "Yes, that's the problem"
    if slug == "solution-seed":
        return f.solution_seed
    if slug == "solution-card":
        return "Looks right"
    if slug == "idea":
        return {"what (typed)": f.idea_name, "how / belief": "saved as Keel drafted them"}
    if slug == "persona":
        return f.decider
    if slug == "persona-who-answers":
        return "Continue"
    if slug == "ready-pilot":
        # spec 114 FR-1 (keel-web 146 FR-2): a Yes / No pick, then *Continue · Yes* / *· No*; the step the screen quoted
        from harness import vectors_screens as vs_screens          # noqa: PLC0415
        from harness import vectors_script as vs                       # noqa: PLC0415
        pilot = (getattr(j, "changed", None) or {}).get("pilot") or {}
        yes = vs.founder_pilot(j.entry)
        return {"pilot": {"step": pilot.get("step"), "picked": pilot.get("picked") or ("Yes" if yes else "No")},
                "pressed": pilot.get("pressed") or vs_screens.pilot_continue(yes)}
    if slug == "ready-interviewer":
        # spec 090 FR-4 (keel-web 130 FR-2): the lock names the face it records
        return "Lock and record the face Keel preselects"
    if slug == "send-format":
        return "Read and tap"                   # spec 118 FR-4c(f) (keel-web 156 FR-2): it read *Text only*
    if slug == "send-who":
        # spec 090 FR-4 (keel-web 130 FR-5, `SEND_WHO.OWN`)
        return "People I know by name: each person by name"
    kind, _, key = slug.partition("-")
    # spec 144 FR-1: the second shot of a Check the review changed (`check-{dim}-reviewed`) is that dimension's
    reviewed = kind == "check" and key.endswith(REVIEWED_SUFFIX)
    key = key[: -len(REVIEWED_SUFFIX)] if reviewed else key
    answer = answers.get(key)
    if answer is None:
        return None
    if answer.unsure:
        return "left out of the study (the founder is unsure)"
    if reviewed:
        return reviewed_did(next((s for s in (getattr(j, "framing", None) or {}).get(key) or []
                                  if s.get("screen") == "check"), {}))
    if kind == "q":
        return {k: v for k, v in answer.as_wire().items() if k != "dimension"}
    seen = ((getattr(j, "framing", None) or {}).get(key)) or []
    if kind == "answer":
        # spec 116 FR-2 (keel-web 150): Current solution's two boxes, as the walk typed them, and the one text sent
        typed = next((s for s in seen if s.get("screen") == "answer"), {})
        boxes = typed.get("boxes")
        if boxes:
            return {"what they do (first box)": boxes.get("what"), "how well it goes (second box)": boxes.get("how"),
                    **({"sent as answer": typed.get("sent_answer"), "sent as how": typed.get("sent_how")}
                       if "sent_how" in typed else {"sent as one Answer": typed.get("sent_answer")})}
        return answer.text
    if kind == "check":
        return check_did(next((s for s in seen if s.get("screen") == "check"), {}))
    if kind == "choose":
        listed = answer.listed or {}
        index = listed.get("pickedIndex") or 0
        items = listed.get("items") or []
        # spec 116 FR-1 (keel-web 149): the row picked by its label (spec 104), where it was drawn (Buyer and payer's
        # Nobody else last) and the pickedIndex the press sent, off the wire
        picked = next((s for s in seen if s.get("screen") == "choose"), {})
        out = {"pickedIndex": index, "the file's item": (items[index] or {}).get("label") if index < len(items) else None,
               "picked on screen (by label)": picked.get("label"), "drawn at": picked.get("drawn_index"),
               "served pickedIndex (the wire)": picked.get("served_index")}
        if picked.get("duration_drawn"):
            # spec 119 FR-3 (keel-cloud 187 FR-4 (a)): the founder's time typed in the box, and what the save sent
            out["the founder's time (typed in the box)"] = picked.get("duration")
            out["sent with the save (SavedList.duration)"] = picked.get("duration_sent")
        return out
    return None


#: Spec 134 FR-1: the screens whose read-back carries the belief the screen drew alone, never the wire's row `belief`.
SCREEN_DRAWN_BELIEF = ("answer", "check")


#: Spec 148 FR-6 (keel-web 183 J-3): what the readers are told of 2 of 2's summary.
CONTEXT_WINDOW_NO_SUMMARY = ("2 of 2 draws no summary: the window question is the only sentence about the people on this "
                             "page; the Keel understands sentence is the next screen's (keel-web 183 J-3)")


def read_back(j, slug: str, wire: dict) -> Any:
    """What Keel read back for one screen: the *Keel understands* card, the statement, the idea's lines, the belief
    sentence and the *Keel will test* box, the frame -- from the wire and what the screen drew."""
    if slug == "context-window":
        # spec 148 FR-6 (keel-web 183 J-3): 2 of 2 draws no summary -- the only sentence about the people there is the
        # window question; the *Keel understands* sentence is the next screen's (the card), handed apart and labelled
        return {"understands": None, "summary": CONTEXT_WINDOW_NO_SUMMARY,
                "next_screen_understands": (wire.get("context") or {}).get("understands")}
    if slug in ("context", "context-card"):
        return {"understands": (wire.get("context") or {}).get("understands")}
    if slug in ("problem-seed", "problem-card"):
        return {"statement": (wire.get("review/PROBLEM") or {}).get("statement")}
    if slug in ("solution-seed", "solution-card", "idea"):
        idea = wire.get("idea") or {}
        # spec 132 FR-13 (keel-cloud 207): the name, the what-it-is words beside it (`whatItIs`, Keel's `idea_what`
        # where it holds) and the line strangers read -- never the bare *what: {name}* cycle 9's readers saw
        return {k: idea.get(k) for k in ("what", "name", "whatItIs", "line", "how", "belief", "shortName", "approved")
                if k in idea}
    if slug in ("persona", "persona-who-answers"):
        persona = wire.get("persona") or {}
        return {"respondentTypes": [{k: t.get(k) for k in ("label", "commercialLink")}
                                    for t in persona.get("respondentTypes") or []], "decider": persona.get("decider"),
                "deciderTitle": persona.get("deciderTitle")}
    _, _, key = slug.partition("-")
    # spec 144 FR-1: the second shot of a Check (`check-{dim}-reviewed`) reads back its dimension, as the review left it
    reviewed = slug.startswith("check-") and key.endswith(REVIEWED_SUFFIX)
    key = key[: -len(REVIEWED_SUFFIX)] if reviewed else key
    if "." not in key:
        return None
    rows = {r.get("dimension"): r for r in (wire.get(f"review/{_vector_of(key)}") or {}).get("rows") or []}
    row = rows.get(key) or {}
    seen = (j.framing or {}).get(key) or []
    screen = {"q": "single", "answer": "answer", "check": "check", "choose": "choose"}.get(slug.split("-", 1)[0])
    drawn = next((s for s in seen if s.get("screen") == screen), {}) if screen else {}
    if reviewed:
        drawn = {**drawn, **((drawn or {}).get("reviewed") or {}), "test_after": None}
    # spec 134 FR-1: on an Answer and a Check screen the reader gets the belief the screen drew (`belief line on screen`,
    # `keel will test`, `bar` from the camera's `test` / `test_after`), never the wire's row `belief` -- read after the
    # walk, it carries what the founder typed on later screens (purchase friction's time, typed on Choose, reached the
    # Answer and Check reads on Fresco, Palus and Codyco: six zeros in cycle 11). On a Choose and a `q` screen the
    # wire's belief stays, as before.
    wire_belief = None if screen in SCREEN_DRAWN_BELIEF else row.get("belief")
    out = {"belief": wire_belief, "left out": bool(row.get("leftOut") or row.get("unsure")) or None,
           "frame": (drawn.get("frame") or {}).get("progress")}
    if drawn.get("belief"):
        out["belief line on screen"] = drawn.get("belief")
    # spec 064 FR-9 (keel-web 094): the chain's equation line and the price's locked words, as the founder saw them
    for name, field_ in (("equation", "equation"), ("per", "per"), ("locked words", "locked")):
        if drawn.get(field_):
            out[name] = drawn.get(field_)
    # spec 116 FR-1 (keel-web 149): Buyer and payer's recall line and the belief under each radio, in drawn order
    if drawn.get("recall"):
        out["recall"] = drawn.get("recall")
    if drawn.get("beliefs"):
        out["beliefs on screen"] = drawn.get("beliefs")
    test = drawn.get("test_after") or drawn.get("test")
    if test:
        out["keel will test"] = test.get("belief")
        out["bar"] = test.get("bar")
    return {k: v for k, v in out.items() if v not in (None, "")}


def _wire(j) -> dict:
    reads = {}
    for key in ("context", "review/PROBLEM", "review/SOLUTION", "review/COMMERCIAL", "idea", "persona", "plan",
                "standings", "invitations", "overview"):
        reads[key] = _safe(lambda k=key: j.get(j.project(f"/{k}")), {})
    return reads


def founder_screens(j, cam: Camera | None, wire: dict) -> list[dict]:
    out = []
    for shot in (cam.founder_shots if cam else []):
        slug = shot.get("slug") or ""
        out.append({"n": shot["n"], "screen": slug, "file": shot.get("file"), "kicker": shot.get("kicker"),
                    "question": shot.get("question"), "hint": shot.get("hint"),
                    "options": shot.get("options") or [], "rows": shot.get("rows") or [],
                    "chips": shot.get("chips") or [],
                    # spec 119 FR-3: what a Choose screen draws beyond the list -- its title and intro, the founder's
                    # time box and the *Keel will test* box (only where drawn)
                    **{k: shot[k] for k in ("title", "intro", "time_box", "keel_test", "idea_boxes") if shot.get(k)},
                    # spec 134 FR-2: the guidance under the list, never a row; FR-3: a Check screen the founder edited
                    # is recorded as they left it, Keel's first draw kept apart
                    **{k: shot[k] for k in ("note", "edited", "before_edit") if shot.get(k)},
                    # spec 140 FR-1 / FR-2: the Choose options with Keel's suggestion and its why, a Check list's
                    # suggested rows (spec 139 FR-3) and the Commitment check's boxes and chips (only where drawn)
                    **{k: shot[k] for k in ("choices", "suggested", "commitment") if shot.get(k)},
                    # spec 141 FR-8 (keel-web 178 FR-1): the served notes under the rows, read and left alone
                    **{k: shot[k] for k in ("row_notes",) if shot.get(k)},
                    # spec 143 FR-2 (keel-web 179): what the review changed on the Check, as drawn (only where drawn)
                    **{k: shot[k] for k in ("review",) if shot.get(k)},
                    "answer": _safe(lambda s=slug: founder_answer(j, s)),
                    "keel read back": _safe(lambda s=slug: read_back(j, s, wire)),
                    **({"camera error": shot["error"]} if shot.get("error") else {})})
    return out


# -------------------------------------------------------------------------------- FR-4.2 the respondent questions

def _labels(rows: list | None, key: str = "label") -> list:
    return [(r or {}).get(key) for r in rows or []]


#: Spec 063 FR-3a: what an item carries beyond the six above, kept when served (ids never: `plan`'s options go as
#: labels) so the gallery's interview.json can draw it -- the item's own kicker, the number and money controls, and
#: spec 115's value box, plan and what-you-get.
#: Spec 090 FR-2 (keel-web 135 H-9): `advantagesPrompt` (and `advantages`) are read only where a run recorded before
#: contract 47 served them -- keel-cloud 159 serves neither, and no empty list is written for them.
SERVED_EXTRAS = ("kicker", "advantagesPrompt", "scale", "numeric", "costTotal", "valueBox", "whatYouGet")


def served_items(interview: dict) -> dict:
    """The interview as the respondent page fetched it: the idea, the gate, every item in order (wording, control,
    every option label, the escape) and the reveal. Spec 063: and an item's `SERVED_EXTRAS` and `plan` when served."""
    parts = []
    for part in interview.get("parts") or []:
        items = []
        for item in part.get("items") or []:
            row = {"dimension": item.get("dimension"), "question": item.get("question"),
                   "control": item.get("control"), "hint": item.get("hint"),
                   "options": _labels(item.get("options")),
                   "escape": (item.get("escape") or {}).get("label")}
            if item.get("advantages"):
                row["advantages"] = _labels(item["advantages"])
            row.update({k: item[k] for k in SERVED_EXTRAS if item.get(k) not in (None, "", [], {})})
            spoken = _spoken_of(item.get("spoken"))
            if spoken:
                # spec 119 FR-4: the served spoken form of every item, whichever link the person walks -- the reader's
                # `{{screen}}` says it (118 FR-4c(a)); a bundle without it made the reader compose §3's template from
                # the written list (*the bundle records no spoken form for it*, 10-palus COMMERCIAL's Price)
                row["spoken"] = spoken
            if isinstance(item.get("askedAfter"), dict):
                # spec 119 FR-2: the per-person written questions beside the item's one spoken sentence
                row["askedAfter"] = {"itemId": item["askedAfter"].get("itemId"),
                                     "answers": [{"question": a.get("question")}
                                                 for a in item["askedAfter"].get("answers") or []]}
            if item.get("plan"):
                row["plan"] = {"question": item["plan"].get("question"),
                               "options": _labels(item["plan"].get("options"))}
                plan_spoken = _spoken_of(item["plan"].get("spoken"))
                if plan_spoken:
                    row["plan"]["spoken"] = plan_spoken
            items.append(row)
        parts.append({"part": part.get("part"), "kicker": part.get("kicker"), "items": items})
    gate = interview.get("gate") or None
    out = {"kind": interview.get("kind"), "occasion": interview.get("occasion"),
           "idea": interview.get("idea"), "gate": gate, "parts": parts, "reveal": interview.get("reveal")}
    if interview.get("condition"):
        # the decision-maker's screener (keel-cloud 145 / 185), its spoken form with it
        out["condition"] = interview["condition"]
    return out


#: Spec 119 FR-4: the lines of a served `Spoken` block the bundle keeps (keel-cloud's `InterviewComposer.Spoken`):
#: what the voice says, in order, and the second step's two lines on a ladder in two steps (Price, the duration bands).
SPOKEN_FIELDS = ("anchor", "stem", "countLine", "optionsLine", "escapeLine", "transform", "under", "over")


def _spoken_of(spoken) -> dict | None:
    """The served spoken block as the bundle records it (`SPOKEN_FIELDS`, the ones served), or None where none is."""
    if not isinstance(spoken, dict) or not spoken.get("stem"):
        return None
    return {k: spoken[k] for k in SPOKEN_FIELDS if spoken.get(k) not in (None, "")}


def respondent_questions(j, cam: Camera | None) -> dict:
    out = {}
    for link, person in (cam.watched if cam else {}).items():
        shots = ((cam.respondent_shots.get(link) or {}).get("shots") or []) if cam else []
        out[link] = {"person": person, "served": served_items((j.interviews or {}).get(person) or {}),
                     "drawn": ((j.walked or {}).get(person) or {}).get("screens") or [],
                     "screens": [s.get("file") for s in shots]}
    return out


# ---------------------------------------------------------------------------------------- spec 067 FR-8: spoken

def spoken_guard(j) -> dict:
    """Spec 067 FR-8 (keel-cloud 128 FR-10): every served item of every link, as the page fetched it, read back through
    the spoken-form rules (`instructions.spoken.item_faults`, S1-S10) with its stem's length -- a stem past 20 words, or
    any fault, is a red line in the transcript, never a note. One row a distinct item a link (people share a link's
    words). Recorded, never asserted: the back-test is a reading."""
    from instructions import cloud_corpus                              # noqa: PLC0415
    from instructions import spoken as spoken_mod                      # noqa: PLC0415
    entry = j.entry
    registry = getattr(j, "registry", None) or getattr(entry, "registry", None)
    rows, seen = [], set()
    for person, interview in (getattr(j, "interviews", None) or {}).items():
        for part in (interview or {}).get("parts") or []:
            for item in part.get("items") or []:
                said = item.get("spoken") or {}
                key = (interview.get("kind"), item.get("dimension"), item.get("question"), said.get("optionsLine"))
                if key in seen:
                    continue
                seen.add(key)
                composed = cloud_corpus.ComposedItem(
                    entry=entry.id, key=item.get("dimension"), part=part.get("part"), question=item.get("question") or "",
                    options=tuple(o.get("label") for o in item.get("options") or []),
                    escape=(item.get("escape") or {}).get("label"), anchor=said.get("anchor"),
                    stem=said.get("stem") or "", count_line=said.get("countLine"),
                    options_line=said.get("optionsLine") or "", escape_line=said.get("escapeLine"),
                    transform=said.get("transform") or "none",
                    # spec 118 FR-3 (keel-cloud 185 FR-3): Price's second step as served (`Spoken.under` / `over`)
                    under=said.get("under"), over=said.get("over"))
                try:
                    faults = spoken_mod.item_faults(composed, registry, entry)
                except Exception as broke:  # noqa: BLE001 - a reading: one unreadable item never hides the rest
                    faults = [f"unread: {broke!r}"[:200]]
                stem_words = spoken_mod.words(composed.stem)
                rows.append({"link": interview.get("kind"), "person": person, "dimension": item.get("dimension"),
                             "stem": composed.stem, "stem_words": stem_words, "faults": faults,
                             "red": stem_words > spoken_mod.STEM_MAX_WORDS or bool(faults)})
    return {"items": len(rows), "clean": sum(1 for r in rows if not r["red"]),
            "longest_stem": max((r["stem_words"] for r in rows), default=0),
            "red": [r for r in rows if r["red"]], "rows": rows}


# ----------------------------------------------------------------------------- spec 067 FR-7: the changed screens

#: keel-cloud 128 FR-5 / FR-21 (keel-web 106 FR-2): words a consumer link never says.
CONSUMER_BANNED = ("decision-makers", "decision-maker", "the payer", "per person", "per company", "your team",
                   "new money")
#: keel-cloud 128 FR-8 (`BriefFacts.BAR_LINES`): the lines whose amber is never said *People disagree*.
BAR_LINES = ("solution.compatibility", "solution.relative_advantage", "solution.adoption_friction",
             "commercial.purchase_friction", "commercial.commitment")


def _closed_price(raw) -> bool:
    """An entry's price pick that closes the item: an escape chip, or *I wouldn't pay for this* (128 FR-21)."""
    if isinstance(raw, dict):
        return bool(raw.get("chip"))
    codes = raw if isinstance(raw, list) else [raw]
    return any(str(c).endswith("would_not_pay") for c in codes)


def changed_screens(j, standings: dict | None = None) -> dict:
    """Spec 067 FR-7 (judgement call 6): what the wire and today's screens already show of keel-cloud 128's changed
    screens, read on every back-test and recorded as findings -- the consumer vocabulary on a consumer study's served
    items (128 FR-5), a plan screen drawn after a closed price (128 FR-21; keel-web 106 FR-9 skips it), and *People
    disagree* on a bar line in the brief's cards (128 FR-8). keel-web 106's own screens (the occasion field, the seed
    name, the needs-input screen, the market line, the friction row at phone width, the Insights footers) wait for its
    build. Nothing here is asserted."""
    entry = j.entry
    out: dict = {"consumer_words": [], "plan_after_closed_price": [], "people_disagree_on_a_bar_line": []}
    if not entry.b2b():
        seen = set()
        for person, interview in (getattr(j, "interviews", None) or {}).items():
            if (interview or {}).get("kind") != "FULL":
                continue
            for part in interview.get("parts") or []:
                for item in part.get("items") or []:
                    texts = [item.get("question"), item.get("whatYouGet"), (item.get("valueBox") or {}).get("label"),
                             (item.get("plan") or {}).get("question")]
                    texts += [o.get("label") for o in item.get("options") or []]
                    for text in (t for t in texts if t):
                        for word in CONSUMER_BANNED:
                            if word in text.lower() and (item.get("dimension"), word, text) not in seen:
                                seen.add((item.get("dimension"), word, text))
                                out["consumer_words"].append({"dimension": item.get("dimension"), "word": word,
                                                              "said": text})
    for person, walked in (getattr(j, "walked", None) or {}).items():
        mine = entry.person(person)
        if mine is None or not _closed_price((mine.picks or {}).get("commercial.price")):
            continue
        for screen in (walked or {}).get("screens") or []:
            if screen.get("dimension") == "commercial.price" and screen.get("plan"):
                out["plan_after_closed_price"].append({"person": person, "plan": screen.get("plan")})
    facts = (standings or {}).get("facts") or {}
    for card in facts.get("cards") or []:
        if card.get("key") in BAR_LINES and str(card.get("statusWords") or "").startswith("People disagree"):
            out["people_disagree_on_a_bar_line"].append({k: card.get(k) for k in ("key", "number", "statusWords")})
    # spec 068 FR-4: keel-web 106's own screens, as the walk read them (`Journey.changed`)
    read = getattr(j, "changed", None) or {}
    out["web_106"] = {k: read[k] for k in ("occasion_field", "context_wire", "idea_name", "needs_input",
                                           "market_other", "friction_row", "consumer_words", "gate_no") if k in read}
    # spec 069 FR-1 / FR-2: keel-cloud 130's served words beside the harness's mirror, and contract 37's replaced rows
    out["cloud_130"] = cloud_130(j, standings)
    # spec 070 FR-2: keel-cloud 131's served words beside the harness's mirror, and the refused lock's edits (FR-1)
    out["cloud_131"] = cloud_131(j)
    return out


def _tested_item(listed: dict | None) -> dict:
    """`SavedList.tested()`: the picked item; with no pick, since keel-cloud 171 FR-3 (spec 112 FR-2) the first item not
    marked `suggested` (`firstTyped()`, the first where every one is) -- Keel's row is never the default belief."""
    items = (listed or {}).get("items") or []
    picked = (listed or {}).get("pickedIndex")
    at = picked if picked is not None else next(
        (i for i, item in enumerate(items) if not (item or {}).get("suggested")), 0)
    return items[at] if 0 <= at < len(items) else (items[0] if items else {})


def _reveal_text(interview: dict) -> str | None:
    """`VectorCorridor.revealText`, as the page was served it: the idea's lines joined (the reveal, else the idea)."""
    lines = (interview or {}).get("reveal") or (interview or {}).get("idea") or {}
    said = [str(lines.get(k) or "").strip() for k in ("what", "how", "howDecider", "belief")]
    return " ".join(t for t in said if t) or None


def cloud_130(j, standings: dict | None = None) -> dict:
    """Spec 069 FR-1 (keel-cloud 130 FR-11, FR-10, FR-6, FR-2): on a back-test, the served Adoption statement and
    Commitment stem beside the harness's mirror of 130's composer (`vs.adoption_statement`, `vs.commitment_stem`, from
    the lock's tested face and step, the served idea name and reveal), a gate that asks the job, and the brief's
    Prevalence and Frequency lines beside the served gate's clause and the window's unit -- each difference a finding,
    never a stop. FR-2: the Check screen's replaced rows (contract 37), as the walk read them. Empty keys left out."""
    from harness import vectors_script as vs                       # noqa: PLC0415
    from instructions import brief_facts as bf                     # noqa: PLC0415
    entry = j.entry
    out: dict = {"stems": [], "gate_asks_the_job": [], "brief_lines": [], "replaced": []}
    project = getattr(j, "project", None)
    plan = _safe(lambda: j.get(project("/plan")), {}) if callable(getattr(j, "get", None)) and callable(project) \
        else {}
    lists = (plan or {}).get("lists") or {}
    tested = _tested_item(lists.get("solution.adoption_friction"))
    steps = ((lists.get("commercial.commitment") or {}).get("items") or [])
    step = (steps[0] or {}).get("label") if steps else None
    gates = set()
    try:
        # keel-cloud 185 FR-2: the reveal reads *Imagine {name}, {what it is}.* -- the name read by the typed one
        known = vs._typed_idea_name(j.entry)
    except (AttributeError, KeyError, TypeError):
        known = None
    for person, interview in (getattr(j, "interviews", None) or {}).items():
        items = {i.get("dimension"): i for part in (interview or {}).get("parts") or [] for i in part.get("items") or []}
        name = vs.served_idea_name(interview or {}, known)
        adoption = items.get("solution.adoption_friction")
        # spec 112 FR-1 (keel-cloud 171): the founder's row too -- the *it* swap and the lock's give-way read it
        want = vs.adoption_statement(tested.get("asked") or tested.get("label"), name, tested.get("label")) \
            if adoption else None
        if adoption and want and adoption.get("question") != want:
            out["stems"].append({"person": person, "dimension": "solution.adoption_friction", "rule": "130 FR-11",
                                 "served": adoption.get("question"), "mirror": want})
        commitment = items.get("commercial.commitment")
        want = vs.commitment_stem(step, name, _reveal_text(interview)) if commitment and step else None
        if commitment and want and commitment.get("question") != want:
            out["stems"].append({"person": person, "dimension": "commercial.commitment", "rule": "130 FR-10",
                                 "served": commitment.get("question"), "mirror": want})
        gate = ((interview or {}).get("gate") or {}).get("question")
        if gate:
            gates.add(gate)
    seen = set()
    out["stems"] = [r for r in out["stems"] if (r["dimension"], r["served"]) not in seen
                    and not seen.add((r["dimension"], r["served"]))]
    window = _safe(lambda: entry.window())
    for gate in sorted(gates):
        if _safe(lambda g=gate: vs.gate_asks_the_job(entry, g), False):
            out["gate_asks_the_job"].append({"gate": gate, "rule": "130 FR-6",
                                             "circumstance before its negative": vs.without_negative_clause(
                                                 (entry.context or {}).get("circumstance"))})
    cards = {c.get("key"): c for c in ((standings or {}).get("facts") or {}).get("cards") or []}
    if window is not None and len(gates) == 1:
        clause = bf.gate_clause_of_them(next(iter(gates)), window)
        prevalence, frequency = cards.get("problem.prevalence") or {}, cards.get("problem.frequency") or {}
        if clause and prevalence.get("line") and prevalence["line"] != bf.prevalence_line(clause, window.words()):
            out["brief_lines"].append({"key": "problem.prevalence", "rule": "130 FR-6", "line": prevalence["line"],
                                       "mirror": bf.prevalence_line(clause, window.words())})
        line = str(frequency.get("line") or "")
        if clause and " · " in line and line != bf.frequency_line(clause, window):
            out["brief_lines"].append({"key": "problem.frequency", "rule": "130 FR-6", "line": line,
                                       "mirror": bf.frequency_line(clause, window)})
        elif " · " in line and not line.startswith(f"the middle answer · {window.plural} they "):
            out["brief_lines"].append({"key": "problem.frequency", "rule": "130 FR-2", "line": line,
                                       "mirror": f"the middle answer · {window.plural} they ..."})
    out["replaced"] = list((getattr(j, "changed", None) or {}).get("replaced") or [])
    findings = getattr(j, "findings", None)
    if isinstance(findings, list):
        for row in out["stems"]:
            findings.append({"what": f"{row['dimension']}: the served stem is not keel-cloud {row['rule']}'s "
                                     "composition as the harness mirrors it (spec 069 FR-1)", "served": row})
        for row in out["gate_asks_the_job"]:
            findings.append({"what": "the gate asks the job, not the occasion's event (keel-cloud 130 FR-6)",
                             "served": row})
        for row in out["brief_lines"]:
            findings.append({"what": f"{row['key']}: the brief's line is not the served gate's ({row['rule']})",
                             "served": row})
    return {k: v for k, v in out.items() if v}


_EACH_AFTER_PER = re.compile(r"(?i)\bper [a-z][a-z' -]{0,30}?, each\b")
_PEOPLE_GET = re.compile(r"(?i)\byour [a-z-]+(?: [a-z-]+)? get\b")


def _item_texts(item: dict) -> list[str]:
    """Every word an item is served with: its stem, the price card's line, the box's label, the plan's stem, the
    options and the ladder's rungs."""
    texts = [item.get("question"), item.get("whatYouGet"), (item.get("valueBox") or {}).get("label"),
             (item.get("plan") or {}).get("question")]
    texts += [o.get("label") for o in item.get("options") or []]
    texts += [o.get("label") for o in (item.get("plan") or {}).get("options") or []]
    return [t for t in texts if isinstance(t, str) and t]


def cloud_131(j) -> dict:
    """Spec 070 FR-2 (keel-cloud 131 FR-1, FR-2, FR-8, FR-9, FR-13): on a back-test, the served gate beside the gate on
    the circumstance's event (`vs.gate_from_circumstance`), a Frequency stem past the spoken cap (`vs.frequency_held`),
    *per {unit}, each* said on any served item, the price card's *your {people} get*, the Buyer set's *... instead* --
    each a finding, never a stop; and FR-1's `lock_refused` edits as the walk made them. Empty keys left out."""
    from harness import vectors_script as vs                       # noqa: PLC0415
    entry = j.entry
    out: dict = {"gate": [], "frequency_over_the_cap": [], "per_each": [], "people_get": [], "buyer_instead": [],
                 "gate_in_the_segment": [],
                 "lock_refused": list((getattr(j, "changed", None) or {}).get("lock_refused") or [])}
    from instructions import wording as wording_mod               # noqa: PLC0415
    window = _safe(lambda: vs.window_of(entry))
    mirror = _safe(lambda: vs.gate_from_circumstance(window, (entry.context or {}).get("circumstance"))) \
        if window is not None else None
    seen: set = set()
    for person, interview in (getattr(j, "interviews", None) or {}).items():
        gate = ((interview or {}).get("gate") or {}).get("question")
        if gate and mirror and gate != mirror and ("gate", gate) not in seen:
            seen.add(("gate", gate))
            out["gate"].append({"rule": "131 FR-1", "served": gate, "mirror": mirror})
        # spec 148 FR-2 (keel-cloud 238 FR-1): the served gate is never the routine -- its words all inside the
        # context's circumstance words would be what every one of them does in the segment
        inside = wording_mod.inside_the_segment(wording_mod.gate_clause(gate), (entry.context or {}).get("circumstance"),
                                                (entry.context or {}).get("actor_plural")) if gate else None
        if inside and ("segment", gate) not in seen:
            seen.add(("segment", gate))
            out["gate_in_the_segment"].append({"rule": "238 FR-1", "served": gate, "words": inside})
        for part in (interview or {}).get("parts") or []:
            for item in part.get("items") or []:
                key = item.get("dimension")
                stem = str(item.get("question") or "")
                if key == "problem.frequency" and len(stem.split()) > vs.STEM_MAX_WORDS and ("f", stem) not in seen:
                    seen.add(("f", stem))
                    out["frequency_over_the_cap"].append({"rule": "131 FR-2", "served": stem,
                                                          "words": len(stem.split())})
                for text in _item_texts(item):
                    if _EACH_AFTER_PER.search(text) and ("e", text) not in seen:
                        seen.add(("e", text))
                        out["per_each"].append({"rule": "131 FR-8", "dimension": key, "said": text})
                    if key == "commercial.price" and text == item.get("whatYouGet") and _PEOPLE_GET.search(text) \
                            and ("g", text) not in seen:
                        seen.add(("g", text))
                        out["people_get"].append({"rule": "131 FR-9", "said": text})
                    if key == "commercial.buyer_payer_alignment" and "agree instead" in text and ("b", text) not in seen:
                        seen.add(("b", text))
                        out["buyer_instead"].append({"rule": "131 FR-13", "said": text})
    findings = getattr(j, "findings", None)
    if isinstance(findings, list):
        words = {"gate": "the served gate is not the circumstance's event as the harness mirrors 131 FR-1",
                 "frequency_over_the_cap": "Frequency served over the 20-word cap (131 FR-2)",
                 "per_each": "a unit said twice, *per {unit}, each* (131 FR-8)",
                 "people_get": "the price card pastes a benefit after *your {people} get* (131 FR-9)",
                 "buyer_instead": "the Buyer set's *someone else would have to agree instead* (131 FR-13)",
                 "gate_in_the_segment": "the served gate asks what every one of them does in the segment -- its words "
                                        "all the circumstance's (keel-cloud 238 FR-1)"}
        for key, what in words.items():
            for row in out[key]:
                findings.append({"what": what, "served": row})
    return {k: v for k, v in out.items() if v}


# ------------------------------------------------------------------------- spec 069 FR-3: the lock-time notes

#: keel-cloud 130's new notes, by name: S13 a saved row over its screen's cap (at the lock, FR-5), L21 a drafted
#: condition in place of the founder's own (FR-1), M5 a trade word or a design note in the reveal (FR-9); X12 the
#: condition code drew for a qualified people (FR-8), read beside them.
LOCK_NOTES = {"S13": "a saved row over its screen's word cap (keel-cloud 130 FR-5)",
              "L21": "a drafted condition in place of the founder's own (keel-cloud 130 FR-1)",
              "M5": "a trade word or a design note in the reveal (keel-cloud 130 FR-9)",
              "X12": "a condition code drew from the founder's people (keel-cloud 130 FR-8)",
              # spec 130 (keel-cloud 199): the founder's beliefs keep the founder's words -- the rules code holds where it
              # can see them, reported by name wherever an interaction's note or repair turn names one
              "L25": "a role the founder named that no drafted row carries (keel-cloud 199 FR-1)",
              "L26": "a Compatibility condition the segment already settles (keel-cloud 199 FR-8)",
              "L27": "a term the founder typed that no drafted Commitment row keeps (keel-cloud 199 FR-5)",
              "L28": "an Adoption friction row said to *you* (keel-cloud 199 FR-9)",
              "W11": "an offer named as a person or a bare verb of relief (keel-cloud 199 FR-3, FR-11)",
              # spec 129 (keel-cloud 200 FR-4): the hidden short name a follow-up says in the row's place, held by code
              # (2-5 words, no pronoun, no product or claim word, not the idea's name or the row, the people's words)
              "L29": "a row's hidden short name refused on the founder-lists draft (keel-cloud 200 FR-4)",
              "K9": "a row's hidden short name refused, or missing on a face-less row, on the asked job (keel-cloud 200 "
                    "FR-4)",
              # spec 131 (keel-cloud 203 FR-3, 204 FR-2): the Current solution scale's working rung, and the row cap on
              # the founder's own words -- refused once, then noted (L30) or cut at the cap (L31)
              "L30": "no rung above the line reads as today's way working (keel-cloud 203 FR-3)",
              "L31": "a row of the founder's own words over the row cap, said in fewer of their words or cut "
                     "(keel-cloud 204 FR-2)",
              # spec 132 (keel-cloud 205 FR-1): a Purchase friction step naming the founder's own offer (a trial, a
              # pilot, a guarantee, onboarding, money back) -- refused once, then noted; typed and left out, a note
              "L32": "a Purchase friction step that is the founder's own trial, pilot, guarantee, onboarding or "
                     "money-back offer (keel-cloud 205 FR-1)",
              # spec 132 (keel-cloud 206 FR-1, FR-4): the gate's clause and the solution items' faces and conditions
              # spec 139 FR-2 (keel-cloud 216 FR-1): E9 also names the founder's no-sayer -- missing, set apart by the
              # routine, or outside the segment (a note past the repair turn); the gate's E9 (206) is read by the same
              # name
              "E9": "a gate clause of what might have been -- could, would or should have (keel-cloud 206 FR-1); or "
                    "Prevalence's no-sayer missing, set apart by the routine, or outside the segment (keel-cloud 216 "
                    "FR-1), or naming no word of the hurt -- RESULT_INVALID past the repair turn, a named stop (keel-cloud "
                    "238 FR-2)",
              # spec 148 FR-2 (keel-cloud 212, 238): E7 -- the gate's event the routine, what every one of them does in
              # the segment, the hurt's kind dropped, or a word the founder never gave: thrown, one repair turn, then
              # RESULT_INVALID (a named stop, `corpus_scenario.gate_refusal`); read here where a repair turn names it
              "E7": "Prevalence's event the routine, what every one of them does in the segment, the hurt's kind "
                    "dropped or a word the founder never gave -- RESULT_INVALID past the repair turn, a named stop "
                    "(keel-cloud 212 FR-2, 238 FR-1, FR-3)",
              # spec 148 FR-2 (keel-cloud 224, 231, 238 FR-4): E8 -- a state, a judgement, a cause, a verdict (*less
              # than it could*, *more than it should*) or blame (*let*, *allowed*, *failed to*): a word rule, one repair
              # turn, then served with the note -- never a stop
              "E8": "Prevalence's event a lasting state, a judgement, a cause, a verdict or blame -- served with the "
                    "note past the repair turn, never a stop (keel-cloud 224, 231, 238 FR-4)",
              "K10": "a Compatibility clause with a bare verb after its auxiliary, or *had* before a possessive "
                     "(keel-cloud 206 FR-4)",
              "K8": "an Adoption friction item drafted without its condition, `only_if` (keel-cloud 206 FR-4)",
              # spec 132 (keel-cloud 207 FR-2, FR-3): the writers keep the founder's seed
              "W12": "the idea's what-it-is line (`idea_what`): over twelve words, a claim, or a name inside "
                     "(keel-cloud 207 FR-3)",
              "M7": "a how line of more than five sentences (keel-cloud 207 FR-3)",
              # spec 148 FR-4 (keel-cloud 240 FR-4): one check over the whole reveal (was 207's belief naming two or
              # more of the how line's names again) -- *M8: 'X'[, 'Y'] is|are heard again in the what line|how line|
              # belief*, on that line's path (`m8_heard_again`)
              "M8": "a name, noun or phrase heard twice across the reveal -- name, what line, how, belief (keel-cloud "
                    "240 FR-4)",
              "P6": "a misspelt number word at an end of a range or choice of figures (keel-cloud 207 FR-2)",
              # spec 133 (keel-cloud 211 FR-2, FR-6): Buyer and payer's rows are the roles typed in this Answer, and a
              # priced Commitment step takes a free smaller step -- each refused once, then noted
              "L33": "a Buyer and payer row for a role the founder never typed in this Answer (keel-cloud 211 FR-2)",
              "L34": "a Commitment step that costs money, data or a signature without a free smaller step "
                     "(keel-cloud 211 FR-6)",
              # spec 133 (keel-cloud 211 FR-5): the context's circumstance or job drops a single founder word of WHEN or
              # WHAT (was more than one) -- refused once, then noted
              "X8": "the context's circumstance or job drops a founder word of WHEN or WHAT, or adds words in neither "
                    "(keel-cloud 211 FR-5)",
              # spec 137 (keel-cloud 213 FR-3a): a row of Keel's own over the screen's cap is refused once, then dropped
              # with a note (*L2: '...' dropped -- Keel's own row, N words over the screen's 9, is never cut
              # mid-sentence*) -- a cloud before 213 noted *'...' cut to '...'*, read by the same name
              "L2": "a row of Keel's own over the screen's word cap, dropped with a note and never cut mid-sentence "
                    "(keel-cloud 213 FR-3a)",
              # spec 137 (keel-cloud 214): the writers keep the cards' rules -- each refused once, then noted (spec 114)
              "L37": "Importance's own row that is the job or the circumstance said again (keel-cloud 214 FR-1)",
              "X14": "an occasion that is a decision, a bare call, or *time* where the circumstance names a moment, or "
                     "a stem naming no word of the circumstance (keel-cloud 214 FR-2)",
              "L38": "a Current solution rung of Keel's joining two outcomes (keel-cloud 214 FR-3)",
              "L39": "two Current solution rungs of one set of words (keel-cloud 214 FR-3)",
              "L40": "Keel's suggested Purchase friction step naming the idea, the product or the founder's paper "
                     "(keel-cloud 214 FR-4)",
              "L15": "a Commitment step that drops a number or term the founder typed, served in the founder's words "
                     "(keel-cloud 214 FR-5)",
              # spec 139 FR-2 (keel-cloud 216 FR-2, FR-5): the own row is the hurt, the condition the assurance
              "L37b": "Importance's own row that is not `went_wrong` said as the difficulty, on its verb -- noted past "
                      "the repair turn (keel-cloud 216 FR-2)",
              "K12": "an Adoption friction condition naming the danger the person fears -- served as *Yes, if it was "
                     "clearly worth it* past the repair turn (keel-cloud 216 FR-5)",
              # spec 141 (the cycle 14 round): each refused once, then noted -- read by name, never counted
              "H1": "a hard case that does not say what went wrong, or says the routine (keel-cloud 219 FR-3)",
              "H2": "a hard case that does not open *the last* (*their last*), or says the occasion twice (keel-cloud "
                    "219 FR-3)",
              "H3": "a hard case naming the idea, a product, a benefit or a number the hurt does not carry (keel-cloud "
                    "219 FR-3)",
              "H4": "a hard case past the spoken cap in its frame (keel-cloud 219 FR-3)",
              "E10": "the card's problem clause dropped, or a writer's gate clause set aside for it (keel-cloud 219 "
                     "FR-1)",
              "W-rung": "a Current solution rung of Keel's grading something other than the founder's measure "
                        "(keel-cloud 226 FR-1; the golden Countly and Linerly ladders take one such repair turn)",
              "L-kind": "a Compatibility row's kind missing, or not the kind its words say (keel-cloud 225 FR-1)"}
_NOTE = re.compile(r"\b(" + "|".join(LOCK_NOTES) + r"): ([^\n]{1,400})")


def lock_notes(j, interactions: list | None = None) -> list[dict]:
    """Spec 069 FR-3: the project's interactions (`GET /v2/inference-interactions?project_id=`), read once at the
    transcript -- each row's `detail` (*breach <path>: <why>*, the first note of a row applied over a word rule),
    `founderNote`, `diagnostic` and its turns' `content` (a repair turn names the rule it repairs) -- for keel-cloud 130's
    notes by name (`LOCK_NOTES`); each found once, `{rule, means, screen, said}`. A reading, never asserted."""
    if interactions is None:
        project_id = getattr(j, "project_id", None)
        if not project_id or not callable(getattr(j, "get", None)):
            return []
        interactions = _safe(lambda: j.get(f"/v2/inference-interactions?project_id={project_id}"), []) or []
    out, seen = [], set()
    for row in interactions if isinstance(interactions, list) else []:
        texts = [row.get(k) for k in ("detail", "founderNote", "diagnostic")]
        # spec 148 FR-4 (keel-cloud 240): an M8 breach note's own path -- *breach result.idea_how.primary: M8: ...*
        paths = {m.group(2)[:160]: m.group(1) for text in texts if isinstance(text, str)
                 for m in _BREACH_PATH.finditer(text)}
        texts += [(t or {}).get("content") for t in row.get("turns") or [] if isinstance(t, dict)]
        for text in texts:
            if not isinstance(text, str):
                continue
            for m in _NOTE.finditer(text):
                said = m.group(2).strip()
                key = (m.group(1), said[:160])
                if key in seen:
                    continue
                seen.add(key)
                note = {"rule": m.group(1), "means": LOCK_NOTES[m.group(1)], "screen": row.get("screen"),
                        "said": f"{m.group(1)}: {said}"}
                heard = m8_heard_again(note["said"], paths.get(note["said"][:160]))
                if heard is not None:
                    note["heard_again"] = heard
                out.append(note)
    return out


#: Spec 148 FR-4 (keel-cloud 240 FR-4, `ScreenResultApplier`'s M8): *M8: 'X'[, 'Y'] is|are heard again in the what
#: line|how line|belief* -- the things said again, and the line.
M8_HEARD_AGAIN = re.compile(r"M8: (?P<words>'[^']+'(?:, '[^']+')*) (?:is|are) heard again in the "
                            r"(?P<line>what line|how line|belief)\b")
#: keel-cloud's breach note, *breach {path}: {why}* (spec 213), the path the rule was read on.
_BREACH_PATH = re.compile(r"breach (result\.[\w\[\].]+): ([^\n]{1,400})")
#: Spec 148 FR-4: the path each line's M8 is breached on (`ScreenResultApplier`: the how's own voice, the what line's
#: `result.idea_what` or `result.short_name` where that is the suggestion).
M8_PATHS = {"what line": ("result.idea_what", "result.short_name"),
            "how line": ("result.idea_how.primary", "result.idea_how.decider"), "belief": ("result.idea_belief",)}


def m8_heard_again(said: str | None, path: str | None = None) -> dict | None:
    """Spec 148 FR-4 (keel-cloud 240 FR-4): an M8 note read whole -- `{words, line, path}` (the path where the breach note
    names one and it is that line's, else the line's first) -- or None where the words are not 240's (a note of 207's
    *the belief names X, Y again* reads as before, by name only)."""
    m = M8_HEARD_AGAIN.search(str(said or ""))
    if m is None:
        return None
    line = m.group("line")
    paths = M8_PATHS[line]
    return {"words": re.findall(r"'([^']+)'", m.group("words")), "line": line,
            "path": path if path in paths else paths[0]}


# ------------------------------------------------------------------------------------------- FR-4.3 the brief

def brief(standings: dict) -> dict:
    facts = standings.get("facts") or {}
    decision = facts.get("decision") or {}
    stages = {}
    for vector in ("problem", "solution", "commercial"):
        stage = facts.get(vector) or {}
        stages[vector.upper()] = {"broke": stage.get("broke"), "notAsked": stage.get("notAsked")}
    insights = []
    for i in standings.get("insights") or []:
        insights.append({"dimension": i.get("dimension"), "name": i.get("name"), "status": i.get("status"),
                         "rungHeading": i.get("rungHeading"), "noQuestionWhy": i.get("noQuestionWhy"),
                         "against": i.get("against"), "asked": i.get("asked"), "answered": i.get("answered"),
                         "themes": [{"label": t.get("label"), "count": t.get("count"),
                                     "evidence": [{"name": q.get("name"), "text": q.get("text")}
                                                  for q in t.get("quotes") or []]}
                                    for t in i.get("themes") or []],
                         "raw": i.get("raw"), "rawQuotes": [{"name": q.get("name"), "text": q.get("text")}
                                                           for q in i.get("rawQuotes") or []],
                         # spec 064 FR-8a / FR-9 (keel-cloud 119): the state, the dissent frame, every quote's side
                         "state": i.get("state"), "note": i.get("note"), "dissent": i.get("dissent"),
                         "frame": i.get("frame"),
                         "quotes": [{k: q.get(k) for k in ("name", "text", "option", "side", "heading")}
                                    for q in i.get("quotes") or []]})
    return {"decision": {k: decision.get(k) for k in ("label", "howSure", "reason", "smallestN", "split", "notTested",
                                                      "change")},
            "notAsked": standings.get("notAsked"), "outsideSegment": standings.get("outsideSegment"),
            "verdicts": {v.get("vector"): v.get("words") or v.get("verdict") for v in facts.get("vectors") or []},
            "cards": [{k: c.get(k) for k in ("key", "name", "number", "line", "status", "statusWords", "keelBar")}
                      for c in facts.get("cards") or []],
            "stages": stages, "insights": insights, "pilot": standings.get("pilot"),
            "price": standings.get("priceMedian"), "people": standings.get("people"),
            "contextUnderstands": standings.get("contextUnderstands")}


# ------------------------------------------------------------------------------------------ FR-4.4 the readings

def readings(j, invitations: dict) -> list[dict]:
    by_name = {r.get("personName"): r.get("invitationId") or r.get("id")
               for r in (invitations or {}).get("invitations") or []}
    out = []
    for p in j.people:
        row = {"person": p.person, "link": p.link, "gate": p.recency, "story": p.story,
               "chip": p.anchor_chip, "file anchoring": p.anchoring}
        invitation = by_name.get(p.person)
        if invitation:
            detail = _safe(lambda i=invitation: j.get(j.project(f"/invitations/{i}")), {})
            interview = (detail or {}).get("interview") or {}
            row["model anchoring"] = interview.get("anchoring")
            row["status"] = (detail or {}).get("status")
        row["same"] = (row.get("model anchoring") == p.anchoring) if p.anchoring else None
        out.append(row)
    return out


# ------------------------------------------------------------------------------------------ FR-4.5 cost and time

def cost(j, bt: Backtest | None = None) -> dict:
    from harness import keel_host                                  # noqa: PLC0415
    interactions = j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []
    per_job = keel_host.jobs_with_their_execution(j.get, interactions)
    total = sum(r.get("actual_cost_micro_usd") or 0 for r in per_job)
    by_class: dict = {}
    for r in per_job:
        c = by_class.setdefault(r.get("screen") or "?", {"jobs": 0, "micro_usd": 0, "models": set()})
        c["jobs"] += 1
        c["micro_usd"] += r.get("actual_cost_micro_usd") or 0
        if r.get("model_used"):
            c["models"].add(r["model_used"])
    for c in by_class.values():
        c["models"] = sorted(c["models"])
        c["usd"] = round(c["micro_usd"] / 1_000_000, 4)
    on_host = bt is not None and bt.door == "host"
    host_side = {}
    if on_host:
        # spec 066 FR-3: keel-cloud prices nothing on the host door; the CLI's own report, where it gives one
        host_side = {"door": "host", "cli": cli_usage(bt.keel_home, [r.get("job_id") for r in per_job])}
        screen_of = {r.get("job_id"): r.get("screen") for r in per_job}
        for row in host_side["cli"]["per_job"]:
            row["screen"] = screen_of.get(row["job_id"])
    return {**host_side, "jobs": len(per_job), "micro_usd": total, "usd": round(total / 1_000_000, 4),
            "by_class": by_class, "models": sorted({r.get("model_used") for r in per_job if r.get("model_used")}),
            "hosts": sorted({str(r.get("host")) for r in per_job}),
            "not settled": [{k: r.get(k) for k in ("screen", "status", "error")} for r in per_job
                            if r.get("status") != "COMPLETED"],
            "not on the wire": ("the answer path's classifier calls (keel-cloud 099) are no job, so their cost is not "
                                "here; tokens are not on the wire either"),
            "per_job": [{k: r.get(k) for k in ("screen", "status", "model_requested", "model_used",
                                               "actual_cost_micro_usd", "host")} for r in per_job]}


def host_door_record(j, bt: Backtest, *, passed: bool, teardown: dict | None) -> dict:
    """Spec 066: the host door's part of the record -- the runtime's teardown, the jobs on the host, the CLI's own
    usage in the cost section, and the plan's limit when it was met (FR-4's finding when the run stopped on it)."""
    from harness import keel_host                                  # noqa: PLC0415
    per_job = []
    if j is not None and getattr(j, "project_id", None):
        per_job = _safe(lambda: keel_host.jobs_with_their_execution(
            j.get, j.get(f"/v2/inference-interactions?project_id={j.project_id}") or []), []) or []
        if isinstance(per_job, dict):
            per_job = []
    out: dict = {"runtime": {**(teardown or {}), "launch log": f"{KEEL_HOME_DIR}/{RUNTIME_LOG}",
                             "heartbeat kept": f"{KEEL_HOME_DIR}/{HEARTBEAT_LAST}"},
                 "jobs on the host": bt.jobs_on_the_host or (host_door_jobs(per_job, bt.host) if per_job else None)}
    limit = plan_limit(bt, per_job)
    out["plan limit"] = limit
    if limit and not passed:
        out["limit_stop"] = limit.get("at") or ""
    return out


def _offer_expectation(entry) -> str:
    from harness import vectors_script as vs                       # noqa: PLC0415
    return vs.offer_expectation(entry)


def review_switch(env=None) -> str:
    """Spec 143 FR-1: the review switch keel-cloud boots with on this stack (`stack.cloud.review_switch`): the walk's
    own environment is the one `stack.cloud.build_env` hands keel-cloud whole."""
    from stack import cloud as cloud_stack                    # noqa: PLC0415
    return cloud_stack.review_switch(env)


#: Spec 143 FR-2: the vectors whose calibration views carry the founder's saved lists.
VECTORS = ("PROBLEM", "SOLUTION", "COMMERCIAL")


def lists_reviewed(j) -> dict:
    """Spec 143 FR-2 (keel-cloud 232 FR-3, contract 62): per list the review changed, as the wire serves it at the end of
    the walk -- `review_changed` (`[{typed, label, why}]`, a put-aside row with `label: None`) and the band's two
    sentences (`band`: `{line, why}`), keyed by dimension (`vectors_script.lists_reviewed`); `{}` where it changed none."""
    from harness import vectors_script as vs                       # noqa: PLC0415
    views = {v: _safe(lambda v=v: j.get(j.project(f"/calibration/{v}")), {}) for v in VECTORS}
    return vs.lists_reviewed(views)


def reviewed_lists() -> list[str]:
    """Spec 147 FR-4: the lists the walk waits on after their Check's Save (`vectors_screens.REVIEWED_LISTS`: the four
    since keel-cloud 237) -- recorded in the bundle so the record counts Relative advantage on a walk that held it."""
    from harness import vectors_screens as vs_screens               # noqa: PLC0415
    return list(vs_screens.REVIEWED_LISTS)


def gate_stop(j) -> dict | None:
    """Spec 148 FR-7 (keel-cloud 238): the gate's E7 / E9 refusal the walk stopped on past its retries (`Journey.
    gate_refusals`, the one marked `stopped`) -- `{rule, refusal, spec, vector, path}` -- or None."""
    for row in reversed(list(getattr(j, "gate_refusals", None) or [])):
        if isinstance(row, dict) and row.get("stopped"):
            return {k: row.get(k) for k in ("rule", "refusal", "spec", "vector", "path")}
    return None


def gate_waits(j) -> list:
    """Spec 155 FR-2: every wait on keel-web's corridor gate past `SLOW_SAVE_S` before a primary press (`Corridor.
    gate_waits`: `{screen, label, seconds, budget_s}`), [] where the walk waited on none."""
    return [dict(row) for row in getattr(getattr(j, "corridor", None), "gate_waits", None) or [] if isinstance(row, dict)]


def gate_waits_said(rows: list) -> str:
    """Spec 155 FR-2: the bundle's gate waits in one line -- *Gate waits: N, the longest S s on <screen>* (the screen's
    path), *Gate waits: 0* where none."""
    rows = [r for r in rows or [] if isinstance(r, dict)]
    if not rows:
        return "Gate waits: 0"
    longest = max(rows, key=lambda r: float(r.get("seconds") or 0))
    screen = re.sub(r"^[a-z]+://[^/]+", "", str(longest.get("screen") or "")) or "?"
    return f"Gate waits: {len(rows)}, the longest {longest.get('seconds')} s on `{screen}`"


def review_hold_said(hold: dict) -> str:
    """Spec 144 FR-1: one reviewed Check's Save in words -- held or not, for how long, and what followed."""
    said = (f"held on *Keel is reading your answers* {hold.get('held_s')} s" if hold.get("held")
            else "no hold seen")
    said += {"moved": ", then moved on", "stayed": ", then stayed with the band (shot again, Continue pressed)",
             "timeout": ", past the cap: DEFECT (keel-cloud 233), the walk stopped"}.get(hold.get("outcome"), "")
    return said + (f" (review `{hold['review']}`)" if hold.get("review") else " (the answer named no review)")


def transcript(j, bt: Backtest) -> dict:
    if j is None:
        return {"journey": "never opened"}
    entry = j.entry
    wire = _wire(j)
    standings = wire.get("standings") or j.standings or {}
    me = _safe(lambda: j.get("/v2/me"), {})
    # read before the findings are listed: these readings add their own (spec 067 FR-7, spec 069 FR-1)
    changed = _safe(lambda: changed_screens(j, standings))
    notes = _safe(lambda: lock_notes(j), []) or []
    findings = getattr(j, "findings", None)
    if isinstance(findings, list):
        findings.extend({"what": f"{n['rule']} on {n['screen']}: {n['means']} (spec 069 FR-3)", "served": n["said"]}
                        for n in notes)
    return {
        "entry": {"id": entry.id, "title": entry.title, "path": str(entry.path), "sha256": entry.sha256,
                  "idea_name": getattr(entry, "idea_name", None), "b2b": entry.b2b()},
        # spec 071 FR-4: the scope the project was created with (keel-cloud 133), as the overview served it
        "scope": bt.scope,
        # spec 143 FR-1: keel-cloud's review switch (spec 209, `KEEL_REVIEW_RESPONDENT_QUESTIONS`) as the stack handed
        # it the environment -- `ON` / `OFF`; the cycle's record names it and refuses walks that disagree
        "review_switch": _safe(review_switch),
        # spec 143 FR-2: what the review did to each list it changed -- the founder's words, the row as served, the why,
        # and the band (absent on a walk where it changed none, as a bundle before 143 reads)
        **({"lists_reviewed": reviewed} if (reviewed := _safe(lambda: lists_reviewed(j), {})) else {}),
        # spec 144 FR-1: each reviewed list's Check Save as the walk waited it out (`{review, held, held_s, outcome,
        # picked_sent}`); FR-2: a Choose pick the review moved (`{planned, why, picked, row}`) -- absent where none
        **({"review_holds": dict(j.review_holds)} if getattr(j, "review_holds", None) else {}),
        # spec 155 FR-2: every wait on keel-web's corridor gate past SLOW_SAVE_S before a primary press (empty where it
        # waited on none: its presence marks a bundle of 155's walk)
        "gate_waits": _safe(lambda: gate_waits(j), []) or [],
        # spec 147 FR-4: the lists this walk waits on after the Check's Save (the four since keel-cloud 237), so the
        # record counts Relative advantage beside the three
        "reviewed_lists": reviewed_lists(),
        **({"review_picks": dict(j.review_picks)} if getattr(j, "review_picks", None) else {}),
        # spec 148 FR-7 (keel-cloud 238): every E7 / E9 refusal of the gate the walk met, by rule (empty where it met
        # none: its presence marks a bundle of 148's walk), and the one it stopped on (`stop_rule`, absent where none)
        "gate_refusals": list(getattr(j, "gate_refusals", None) or []),
        **({"stop_rule": stop} if (stop := gate_stop(j)) else {}),
        # spec 106 FR-2: the walk's cap on the person's own link, where `PEOPLE=` named one
        **({"people": bt.people} if bt.people else {}),
        # spec 126 FR-2: every typo the founder typed, `{field, meant, typed, kind}` -- absent on a walk that typed none
        **({"typos": list(bt.typed)} if getattr(bt, "typed", None) else {}),
        "stack": {"keel-cloud": _sha(getattr(j.stack, "keel_cloud", None)),
                  "keel-web": _sha(getattr(j.stack, "keel_web", None))},
        "founder": {"identity": IDENTITY_EMAIL, "at sign-up": bt.me_at_signup,
                    "credits now": (me or {}).get("creditsAvailable"), "project": j.project_id},
        **({"door": bt.door_facts} if bt.door == "host" else {}),
        "founder_screens": founder_screens(j, bt.cam, wire),
        # spec 109 FR-1: the screens after the answers -- the founder-reader's §B
        "after_screens": after_screens(bt.cam),
        # spec 119 FR-8: the page when a model job was refused -- evidence, never a scored screen
        "failure_screens": [{k: shot.get(k) for k in ("n", "slug", "file", "url", "why", "error") if shot.get(k)}
                            for shot in (bt.cam.failure_shots if bt.cam else [])],
        "answers_leg": bt.answers,
        "respondents": respondent_questions(j, bt.cam),
        "spoken_guard": _safe(lambda: spoken_guard(j)),
        "changed_screens": changed,
        "lock_notes": notes,
        # spec 135 FR-2: the walk's L32 expectation -- *no own-offer row typed* on every gallery entry since corpus
        # revision 24 -- reported beside the notes, never asserted
        "own_offer": _safe(lambda: _offer_expectation(entry)),
        "brief": _safe(lambda: brief(standings)),
        "readings": _safe(lambda: readings(j, wire.get("invitations") or {}), []),
        "cost": _safe(lambda: cost(j, bt)),
        "export": bt.export,
        "themes_settled": bt.themes_settled,
        "findings": list(getattr(j, "findings", []) or []),
        "screenshots": {"founder": len(bt.cam.founder_shots) if bt.cam else 0,
                        "after": len(bt.cam.after_shots) if bt.cam else 0,
                        "respondent": {link: len(v.get("shots") or [])
                                       for link, v in (bt.cam.respondent_shots if bt.cam else {}).items()}},
    }


# --------------------------------------------------------------------------------------------- the markdown

def _q(value: Any) -> str:
    if value in (None, "", [], {}):
        return "--"
    if isinstance(value, (dict, list)):
        return "`" + json.dumps(value, ensure_ascii=False) + "`"
    return str(value).replace("\n", " ")


def markdown(r: dict) -> str:
    """`backtest.md`: for reading. Every value as served; nothing asserted."""
    entry = r.get("entry") or {}
    b = r.get("brief") or {}
    decision = b.get("decision") or {}
    c = r.get("cost") or {}
    shots = r.get("screenshots") or {}
    host_door = (r.get("door") or {}).get("door") == "host"
    answered_by = ("the founder's own Claude Code (host door)" if host_door else "Keel's AI (local)")
    cli = c.get("cli") or {}
    lines = [f"# Back-test: {entry.get('title') or entry.get('id') or '?'}", "",
             f"- Entry: `{entry.get('id')}` ({entry.get('path')}), the founder's idea name *{entry.get('idea_name')}*",
             # spec 149 FR-5: a walk that did not reach its end says where and why it stopped
             f"- Run: `{r.get('run')}` -- "
             + ("walked to the end" if r.get("passed")
                else "stopped " + stop_said(r["stop"]) if isinstance(r.get("stop"), dict)
                else "walked to the end; failed at: " + _q(r.get("failed_step")) if r.get("reached_end")
                else "stopped at: " + _q(r.get("failed_step")))
             # spec 148 FR-7 (keel-cloud 238): the gate's E7 / E9 the walk stopped on, by rule
             + (f" -- **stopped by {r['stop_rule'].get('rule')}** ({r['stop_rule'].get('refusal')}, "
                f"{r['stop_rule'].get('spec')}) on {r['stop_rule'].get('vector')}"
                if isinstance(r.get("stop_rule"), dict) else ""),
             f"- Stack: keel-cloud `{(r.get('stack') or {}).get('keel-cloud')}`, keel-web "
             f"`{(r.get('stack') or {}).get('keel-web')}`, {answered_by}, founder `{IDENTITY_EMAIL}`"
             # spec 071 FR-4: the study's scope beside the stack, where it is not the whole study
             + ("" if (r.get("scope") or DEFAULT_SCOPE) == DEFAULT_SCOPE else f", scope **{r.get('scope')}**")
             # spec 143 FR-1: the review switch, where the bundle records it
             + (f", review **{r['review_switch']}** (spec 209)" if isinstance(r.get("review_switch"), str) else ""),
             # spec 155 FR-2: the waits on keel-web's corridor gate, under the Stack line (a bundle before 155: none)
             *([f"- {gate_waits_said(r.get('gate_waits'))}"] if isinstance(r.get("gate_waits"), list) else []),
             f"- Decision: **{decision.get('label')}** ({decision.get('howSure')}; {decision.get('reason')})",
             f"- Verdicts: {_q(b.get('verdicts'))}",
             f"- Pilot: {_q(b.get('pilot', {}) and {k: (b.get('pilot') or {}).get(k) for k in ('optedIn', 'finished', 'percent')})}"
             f"; price: {_q((b.get('price') or {}).get('edgeSaid') if isinstance(b.get('price'), dict) else b.get('price'))}",
             (f"- Cost: ${c.get('usd')} over {c.get('jobs')} jobs; models {_q(c.get('models'))}" if not host_door else
              f"- Cost: {('the CLI reported $' + str(cli.get('usd'))) if cli.get('usd') is not None else NOT_PRICED} "
              f"over {c.get('jobs')} jobs; models {_q(c.get('models'))}"),
             f"- Wall time: {r.get('wall_s')} s; screenshots: {shots.get('founder')} founder, "
             f"{shots.get('after') or 0} after the answers, {_q(shots.get('respondent'))} respondent",
             f"- Export: {_q(r.get('export'))}",
             # spec 143 FR-2: what the review changed, list by list (only where it changed one)
             *[f"- The review changed {dim}: " + (f"*{(v.get('band') or {}).get('line')}* " if v.get("band") else "")
               + "; ".join(f"'{c.get('typed')}' -> " + (f"'{c['label']}'" if c.get("label") else "put aside")
                           # spec 149 FR-3 (keel-cloud 243): Keel's row in its place, where one stands
                           + (f", Keel's '{c['replacedBy']}' in its place" if c.get("replacedBy") else "")
                           for c in v.get("review_changed") or [])
               for dim, v in (r.get("lists_reviewed") or {}).items() if isinstance(v, dict)],
             # spec 144 FR-1 / FR-2: how each reviewed Check's Save held, and a pick the review moved
             *[f"- The Save of {dim}'s Check: " + review_hold_said(v)
               for dim, v in (r.get("review_holds") or {}).items() if isinstance(v, dict)],
             *[f"- The review put {dim}'s planned pick '{v.get('planned')}' aside; the pick fell to '{v.get('picked')}'"
               for dim, v in (r.get("review_picks") or {}).items() if isinstance(v, dict)],
             f"- THEMES settled before the export: {_q(r.get('themes_settled'))}",
             f"- Keel's AI refused and retried (findings): {len(r.get('findings') or [])}"
             + "".join(f"\n  - {f.get('what')}: "
                       + (f"*{f['anchor']}* -- " if f.get("anchor") else "")
                       + f"{f.get('refused') or f.get('batch')}" for f in r.get("findings") or []),
             "", "Nothing here is asserted: the model's words are the finding (spec 062 FR-4).", ""]
    if host_door:
        door_ = r.get("door") or {}
        hosted = r.get("jobs on the host") or {}
        skill = door_.get("keel-connect-skill") or {}
        extra = [f"- Door: {door_.get('words') or HOST_DOOR_WORDS}; CLI {_q((door_.get('cli') or {}).get('version'))}, "
                 f"login {_q((door_.get('cli') or {}).get('authMethod'))}; keel-connect-skill "
                 f"{_q(skill.get('VERSION'))}, runtime {_q(skill.get('RUNTIME_VERSION'))}",
                 f"- Model: {_q(door_.get('model'))}",
                 f"- Jobs on the host: {_q({k: hosted.get(k) for k in ('jobs', 'completed', 'open', 'no execution', 'bad')})}",
                 f"- Runtime teardown: {_q({k: (r.get('runtime') or {}).get(k) for k in ('signal', 'exit code', 'alive after', 'credential removed')})}"]
        if r.get("limit_stop") is not None:
            extra.append(f"- Finding: *{LIMIT_FINDING} {r.get('limit_stop') or 'an unnamed time'}* "
                         f"({_q((r.get('plan limit') or {}).get('said'))})")
        elif r.get("plan limit"):
            extra.append(f"- The plan's limit was met and the run went on: {_q(r.get('plan limit'))}")
        at = lines.index("Nothing here is asserted: the model's words are the finding (spec 062 FR-4).") - 1
        lines[at:at] = extra
    lines += ["## 1. Founder screens, in order", ""]
    for s in r.get("founder_screens") or []:
        lines.append(f"### {s['n']:02d}. {s['screen']}  (`{s.get('file')}`)")
        for label, key in (("Kicker", "kicker"), ("Question", "question"), ("Hint", "hint")):
            if s.get(key):
                lines.append(f"- {label}: {_q(s[key])}")
        if s.get("options"):
            lines.append("- Options: " + " | ".join(str(o) for o in s["options"]))
        if s.get("rows"):
            lines.append("- List: " + " | ".join(str(o) for o in s["rows"]))
        if s.get("chips"):
            lines.append("- Chips: " + " | ".join(str(o) for o in s["chips"]))
        lines.append(f"- Founder (from the file): {_q(s.get('answer'))}")
        lines.append(f"- Keel read back: {_q(s.get('keel read back'))}")
        lines.append("")
    after = r.get("after_screens") or []
    if after:
        leg = r.get("answers_leg") or {}
        lines += ["### After the answers (spec 109: the stage page, each dimension card opened, the Insights screen)", ""]
        for s in after:
            lines.append(f"- {s.get('n'):02d}. {s.get('kind')}{' · ' + s['stage'] if s.get('stage') else ''}"
                         f"{' · ' + s['dimension'] if s.get('dimension') else ''} (`{s.get('file')}`)"
                         + (f" -- camera error: {s['camera error']}" if s.get("camera error") else ""))
            if s.get("kind") == "stage":
                lines.append(f"  - verdict line: {_q((s.get('page') or {}).get('headline'))}")
            elif s.get("kind") == "dimension":
                chart = s.get("chart") or {}
                lines.append(f"  - {_q(chart.get('title'))}: {_q(chart.get('verdict'))}; chart {_q(chart.get('chart'))}; "
                             f"bar {_q(chart.get('bar'))}")
            else:
                lines.append(f"  - {len((s.get('insights') or {}).get('boxes') or [])} box(es); folds pressed: "
                             + (", ".join(f"`{f.get('file')}`" for f in s.get("folds") or []) or "none"))
        for row in leg.get("not_opened") or []:
            lines.append(f"- not opened: {row.get('dimension')} -- {row.get('why')}")
        for row in leg.get("errors") or []:
            lines.append(f"- leg error at {row.get('at')}: {row.get('error')}")
        lines.append("")
    lines += ["## 2. Respondent questions, per link", ""]
    for link, v in (r.get("respondents") or {}).items():
        served = v.get("served") or {}
        lines.append(f"### {link} -- as served to {v.get('person')} ({served.get('kind')})")
        if served.get("idea"):
            lines.append(f"- Idea: {_q(served['idea'])}")
        if served.get("gate"):
            gate = served["gate"]
            if gate.get("condition"):
                lines.append(f"- Gate chip (asked first): **{(gate['condition'] or {}).get('question')}** "
                             f"(inside: {_q((gate['condition'] or {}).get('inCodes'))})")
            lines.append(f"- Gate: {_q(gate)}")
        for part in served.get("parts") or []:
            lines.append(f"- Part {part.get('part')}:")
            for n, item in enumerate(part.get("items") or [], start=1):
                lines.append(f"  {n}. **{item.get('question')}** ({item.get('dimension')}, {item.get('control')})")
                # a run recorded before contract 47 may still carry `advantages` (read as recorded)
                opts = item.get("options") or item.get("advantages") or []
                if opts:
                    lines.append("     options: " + " | ".join(str(o) for o in opts))
                if item.get("escape"):
                    lines.append(f"     escape: {item['escape']}")
                if item.get("valueBox"):
                    box = item["valueBox"]
                    lines.append(f"     value box: between __ and __ {box.get('label')} (chips: "
                                 + " | ".join(str((c or {}).get("label")) for c in [box.get("nothing")]
                                              + list(box.get("chips") or [])) + ")")
                if item.get("whatYouGet"):
                    lines.append(f"     what you'd get: {item['whatYouGet']}")
                if item.get("plan"):
                    lines.append(f"     then: **{item['plan'].get('question')}** -- "
                                 + " | ".join(str(o) for o in item["plan"].get("options") or []))
        if served.get("reveal"):
            lines.append(f"- Reveal: {_q(served['reveal'])}")
        lines.append("- Screens: " + ", ".join(f"`{f}`" for f in v.get("screens") or []))
        lines.append("")
    guard = r.get("spoken_guard") or {}
    if guard:
        lines += ["### The spoken guard (spec 067 FR-8: S1-S10 on every served item, the stem at most 20 words)", "",
                  f"- {guard.get('clean')} of {guard.get('items')} items clean; the longest stem "
                  f"{guard.get('longest_stem')} words"]
        for row in guard.get("red") or []:
            lines.append(f"- **RED** {row.get('link')} · {row.get('dimension')} · stem {row.get('stem_words')} words: "
                         f"*{row.get('stem')}* -- " + ("; ".join(row.get("faults") or []) or "past 20 words"))
        lines.append("")
    notes = r.get("lock_notes") or []
    if notes:
        lines += ["### keel-cloud 130's notes, by name (spec 069 FR-3)", ""]
        lines += [f"- **{n.get('rule')}** on {n.get('screen')} ({n.get('means')}): {n.get('said')}" for n in notes]
        lines.append("")
    if isinstance(r.get("own_offer"), str):
        # spec 135 FR-2: the L32 expectation, reported (never asserted)
        lines += [f"Purchase friction's own offer (L32, spec 135): {r['own_offer']}", ""]
    changed = r.get("changed_screens") or {}
    if any(changed.values()):
        lines += ["### keel-cloud 128's changed screens, as read (spec 067 FR-7)", ""]
        for row in changed.get("consumer_words") or []:
            lines.append(f"- consumer link says *{row.get('word')}* ({row.get('dimension')}): {row.get('said')}")
        for row in changed.get("plan_after_closed_price") or []:
            lines.append(f"- {row.get('person')} closed the price and was shown the plan: {_q(row.get('plan'))}")
        for row in changed.get("people_disagree_on_a_bar_line") or []:
            lines.append(f"- *People disagree* on a bar line: {row.get('key')} {row.get('number')}")
        cloud = changed.get("cloud_130") or {}
        if cloud:
            lines.append("- keel-cloud 130's words beside the harness's mirror (spec 069 FR-1, FR-2):")
            for row in cloud.get("stems") or []:
                lines.append(f"  - {row.get('dimension')} ({row.get('rule')}): served *{row.get('served')}*; "
                             f"mirror *{row.get('mirror')}*")
            for row in cloud.get("gate_asks_the_job") or []:
                lines.append(f"  - the gate asks the job ({row.get('rule')}): *{row.get('gate')}*")
            for row in cloud.get("brief_lines") or []:
                lines.append(f"  - {row.get('key')} ({row.get('rule')}): *{row.get('line')}*; mirror "
                             f"*{row.get('mirror')}*")
            for row in cloud.get("replaced") or []:
                lines.append(f"  - replaced on {row.get('dimension')} (L21, contract 37): *{row.get('label')}* in "
                             f"place of the founder's *{row.get('replaces')}*")
        cloud = changed.get("cloud_131") or {}
        if cloud:
            lines.append("- keel-cloud 131's words beside the harness's mirror (spec 070 FR-1, FR-2):")
            for row in cloud.get("lock_refused") or []:
                lines.append(f"  - the lock refused the {row.get('line')} line on *{row.get('word')}* ({row.get('rule')}, "
                             f"{row.get('code')}): before *{_q(row.get('before'))}*; after *{_q(row.get('after'))}*")
            for row in cloud.get("gate") or []:
                lines.append(f"  - the gate ({row.get('rule')}): served *{row.get('served')}*; mirror "
                             f"*{row.get('mirror')}*")
            for key in ("frequency_over_the_cap", "per_each", "people_get", "buyer_instead"):
                for row in cloud.get(key) or []:
                    lines.append(f"  - {key} ({row.get('rule')}): *{row.get('served') or row.get('said')}*")
        web = changed.get("web_106") or {}
        if web:
            lines.append("- keel-web 106's screens (spec 068 FR-4):")
            for key in ("occasion_field", "context_wire", "idea_name", "needs_input", "market_other", "friction_row",
                        "gate_no"):
                if key in web:
                    lines.append(f"  - {key}: {_q(web[key])}")
            for row in web.get("consumer_words") or []:
                lines.append(f"  - the consumer report says *{row.get('word')}* ({row.get('where')}): {row.get('text')}")
        lines.append("")
    change = decision.get("change") or {}
    lines += ["## 3. The brief", "", f"- Decision: {_q(decision)}", f"- Verdicts: {_q(b.get('verdicts'))}"]
    for sentence in (change.get("sentence"), (change.get("also") or {}).get("sentence")):
        if sentence:
            lines.append(f"- The change: {sentence}")
    lines += [f"- Outside the people described: {_q(b.get('outsideSegment'))}", ""]
    for card in b.get("cards") or []:
        lines.append(f"- **{card.get('name')}** {card.get('number')} -- {card.get('line')} -- {card.get('statusWords')}"
                     + (f" (Keel's bar: {card['keelBar']})" if card.get("keelBar") else ""))
    lines.append("")
    for vector, stage in (b.get("stages") or {}).items():
        lines.append(f"- {vector}: broke {_q(stage.get('broke'))}; not asked {_q(stage.get('notAsked'))}")
    lines += ["", "### Insights", ""]
    for i in b.get("insights") or []:
        lines.append(f"- **{i.get('name')}** ({i.get('status')}, {i.get('state')}; against {i.get('against')}, asked "
                     f"{i.get('asked')}, answered {i.get('answered')}) {i.get('rungHeading') or ''}"
                     + (f" -- {i.get('frame')}" if i.get("dissent") else "")
                     + (f" -- {i.get('note')}" if i.get("note") else ""))
        for t in i.get("themes") or []:
            lines.append(f"  - {t.get('label')} ({t.get('count')})")
            for q in t.get("evidence") or []:
                lines.append(f"    - {q.get('name')}: \"{q.get('text')}\"")
        for q in i.get("rawQuotes") or []:
            lines.append(f"  - (raw) {q.get('name')}: \"{q.get('text')}\"")
    for n in b.get("notAsked") or []:
        lines.append(f"- {n.get('name')}: {n.get('why')}.")
    lines += ["", f"- Pilot: {_q(b.get('pilot'))}", f"- Price: {_q(b.get('price'))}", ""]
    lines += ["## 4. Readings: the model's anchoring beside the file's", "",
              "| Person | Link | Gate | File | Model | Same |", "|---|---|---|---|---|---|"]
    for row in r.get("readings") or []:
        lines.append(f"| {row.get('person')} | {row.get('link')} | {_q(row.get('gate'))} | {_q(row.get('file anchoring'))}"
                     f" | {_q(row.get('model anchoring'))} | {_q(row.get('same'))} |")
    lines += ["", "## 5. Cost and time", "",
              f"- Summed: {c.get('micro_usd')} micro-USD (${c.get('usd')}), {c.get('jobs')} jobs, hosts {_q(c.get('hosts'))}",
              f"- Models: {_q(c.get('models'))}"]
    if host_door:
        lines += [f"- The CLI's own usage: {cli.get('words') or NOT_PRICED} -- "
                  f"{('$' + str(cli.get('usd'))) if cli.get('usd') is not None else '--'} over {cli.get('priced')} of "
                  f"{cli.get('envelopes')} envelopes; tokens {_q(cli.get('tokens'))}",
                  f"- The result events' usage, summed: {_q(cli.get('usage'))}",
                  "- keel-cloud priced nothing: on the host door the founder's own plan answers every job"]
        for row in cli.get("per_job") or []:
            u = row.get("usage") or {}
            lines.append(f"  - {row.get('screen') or '?'} `{row.get('job_id')}`: "
                         f"${round(row['usd'], 4) if isinstance(row.get('usd'), (int, float)) else '--'}, in {u.get('input_tokens')} / out {u.get('output_tokens')} / cache read "
                         f"{u.get('cache_read_input_tokens')} / cache write {u.get('cache_creation_input_tokens')}, "
                         f"{_q(row.get('models'))}, {row.get('num_turns')} turns"
                         + (" (error)" if row.get("is_error") else ""))
    for name, k in (c.get("by_class") or {}).items():
        lines.append(f"- {name}: {k.get('jobs')} jobs, ${k.get('usd')}, {_q(k.get('models'))}")
    if c.get("not settled"):
        lines.append(f"- Not settled: {_q(c.get('not settled'))}")
    lines.append(f"- {c.get('not on the wire', '')}")
    lines += ["", f"Wall time {r.get('wall_s')} s:"]
    for leg in r.get("legs") or []:
        lines.append(f"- {leg.get('leg')}: {leg.get('seconds')} s")
    if r.get("transcript_error"):
        lines += ["", f"Transcript error: {r['transcript_error']}"]
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------------------------------ FR-6: the runner's read

def run_dir_in(log_text: str) -> Path | None:
    """The run directory a `make backtest` log names (`corpus_scenario.run` prints `run bundle: <dir>` at its end)."""
    found = re.findall(r"run bundle: (\S+)", log_text or "")
    return Path(found[-1]) if found else None


def latest_run_dir(entry_id: str, log_path: Path | None = None, runs: Path | None = None) -> Path | None:
    """The run directory of a `make backtest` that passed: pytest -q prints no captured stdout for a green test, so the
    log names no `run bundle:` (2026-10-23: every clean host-door run printed `(no run directory)`). The newest
    `runs/<ts>-backtest-<id>` whose record was written while the log was being written (between the log file's birth and
    its last write); a run that stopped before its directory existed (a load refusal) matches nothing, and `None` says so."""
    root = Path(runs) if runs is not None else Path(__file__).resolve().parents[1] / "runs"
    found = sorted(d for d in root.glob(f"*-backtest-{entry_id}") if d.is_dir() and (d / RECORD).is_file())
    if not found:
        return None
    if log_path is None or not Path(log_path).is_file():
        return found[-1]
    st = Path(log_path).stat()
    start = getattr(st, "st_birthtime", None)
    fits = [d for d in found
            if (start is None or (d / RECORD).stat().st_mtime >= start - 5) and (d / RECORD).stat().st_mtime <= st.st_mtime + 5]
    return fits[-1] if fits else None


def summary(run_dir: Path | None, entry_id: str) -> dict:
    """FR-6's one line, as data: the id, the run directory, the steps and the bad ones (the transcript's `ok: false`),
    the decision label, and -- when `backtest.md` says the run stopped on the plan's limit -- that time."""
    out: dict = {"id": entry_id, "run_dir": str(run_dir) if run_dir else None, "steps": None, "bad": None,
                 "decision": None, "limit_stop": None}
    if run_dir is None or not Path(run_dir).is_dir():
        return out
    steps = bad = 0
    try:
        for line in (Path(run_dir) / "transcript.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                steps += 1
                bad += json.loads(line).get("ok") is False
        out["steps"], out["bad"] = steps, bad
    except (OSError, ValueError):
        pass
    out.update(run=Path(run_dir).name, door="KEEL", score=None, scope=DEFAULT_SCOPE)
    try:
        record = json.loads((Path(run_dir) / RECORD).read_text(encoding="utf-8"))
        out["decision"] = (((record.get("brief") or {}).get("decision")) or {}).get("label")
        out["run"] = record.get("run") or out["run"]
        out["door"] = "host" if (record.get("door") or {}).get("door") == "host" or record.get("spec") == "062+066" \
            else "KEEL"
        out["score"] = record.get("score")             # a judge's; a run's own record carries none today
        out["scope"] = record.get("scope") or DEFAULT_SCOPE     # spec 071 FR-4; a record from before it is ALL
    except (OSError, ValueError, AttributeError):
        pass
    try:
        out["limit_stop"] = limit_stop_in((Path(run_dir) / MARKDOWN).read_text(encoding="utf-8"))
    except OSError:
        pass
    return out


#: Spec 067 (keel-cloud 128 acceptance 4): the judgement register, keel-cloud's -- read here, never written.
REGISTER = Path("canon") / "designs" / "measured-beliefs" / "backtest" / "judgements" / "README.md"


def register_scores(text: str, entry_id: str) -> list[str]:
    """The *Score* cells of the register's rows for `entry_id`, in the table's order (the header names the column)."""
    header, scores = None, []
    for line in (text or "").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None and "Entry" in cells and "Score" in cells:
            header = cells
            continue
        if header and cells and cells[0] == entry_id and len(cells) == len(header):
            scores.append(cells[header.index("Score")])
    return scores


def rerun_row(row: dict, register_text: str) -> str:
    """Spec 067 (the register's *Re-run* column): the row a re-run on the 128 build adds -- entry, run id, door,
    decision, the score the run's record carries (none until judged), and the previous row's score for the entry read
    from the register. The parent session fills *Judged* and the judge's score and adds the row; nothing is written."""
    was = (register_scores(register_text, row["id"]) or [None])[-1]
    # spec 071 FR-4: the register names the stack a run walked in its Door column (KEEL / host); a study walked under a
    # scope other than ALL says so there, so a row is never read as the whole study's
    stack = row.get("door") or "--"
    if (row.get("scope") or DEFAULT_SCOPE) != DEFAULT_SCOPE:
        stack = f"{stack} · {row['scope']}"
    return (f"re-run row: | {row['id']} | (judged: to fill) | {row.get('run') or '--'} | {stack} | "
            f"{row.get('decision') or '--'} | {row.get('score') or 'to be judged'} | Re-run: after 128 · was "
            f"{was or 'no earlier row'} |")


def _register_text() -> str:
    try:
        from stack.config import load_config                           # noqa: PLC0415
        return (Path(load_config(validate=False).keel_cloud) / REGISTER).read_text(encoding="utf-8")
    except Exception:  # noqa: BLE001 - no register to read is a line that says so, never a failed summary
        return ""


def main(argv: list[str] | None = None) -> int:
    """`python -m evals.backtest summary <log> <id>` prints FR-6's line (and, spec 067, the register's re-run row); `... resume <log> <id>` prints the seconds to
    wait before a rerun when the run stopped on the plan's limit, and nothing when it did not. Reads run files only --
    never an environment, a key or a login."""
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3 or argv[0] not in ("summary", "resume"):
        print("usage: python -m evals.backtest {summary|resume} <make log> <entry id>", file=sys.stderr)
        return 2
    what, log, entry_id = argv
    try:
        log_text = Path(log).read_text(encoding="utf-8", errors="replace")
    except OSError:
        log_text = ""
    row = summary(run_dir_in(log_text) or latest_run_dir(entry_id, Path(log)), entry_id)
    if what == "summary":
        print(f"{row['id']}\t{row['run_dir'] or '(no run directory)'}\tsteps {row['steps']}\tbad {row['bad']}\t"
              f"{row['decision'] or '--'}" + (f"\tstopped by the plan's limit at {row['limit_stop'] or 'an unnamed time'}"
                                             if row["limit_stop"] is not None else ""))
        if row["run_dir"]:
            print(rerun_row(row, _register_text()))
    elif row["limit_stop"] is not None:
        print(int(max(60.0, resume_epoch(row["limit_stop"] or None) - time.time())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
