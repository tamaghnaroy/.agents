"""Freeze the article, isolate inputs, run independent CLI reviews, then reconcile."""

import json
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlsplit

from .contracts import CONFIG, GATES, HERE, IDS, MATH, PROSE, schema, validate


def read(path):
    return path.read_text(encoding="utf-8-sig")


def narratives(text):
    """Preserve original line numbers. Omit details bodies and marked optional spans."""
    full, main, stack = {}, {}, []
    tag = re.compile(r"</?details\b[^>]*>|<!--\s*(?:end-)?optional\s*-->", re.I)
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        full[n] = line
        m = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if m and not fence:
            fence = m[1]
        elif fence and re.fullmatch(
            r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line
        ):
            fence = None
        pos = 0
        visible = ""
        for t in [] if fence or m else tag.finditer(line):
            if not stack:
                visible += line[pos : t.start()]
            token = t[0].lower()
            name = "details" if "details" in token else "optional"
            if token.startswith("</") or "end-" in token:
                if not stack or stack.pop() != name:
                    raise ValueError("unmatched optional section")
            else:
                stack.append(name)
            pos = t.end()
        if not stack:
            visible += line[pos:]
        if visible.strip():
            main[n] = visible
    if stack or not main:
        raise ValueError("empty main narrative or unclosed optional section")
    return full, main


def regressions(url, brief=""):
    result = {}
    urls = [url] + [x.rstrip('.,;)]') for x in re.findall(r'https?://[^\s<>"\']+', brief)]
    for fixture in CONFIG["regressions"]:
        if any(re.fullmatch(fixture["match"], candidate, re.I) for candidate in urls):
            tests = read(Path(fixture["path"]))
            if not tests.strip():
                raise ValueError("empty evaluator fixture")
            result[fixture["id"]] = {
                "evidence": tests,
                "ids": [fixture["id"] + "." + x for x in fixture["checks"]],
            }
    return result


def payload(role, lines, spec, fixtures, reports):
    source = role == "source"
    criteria = MATH if source else PROSE
    data = {
        "audience": spec["audience"],
        "brief": spec.get("brief", "Explain the research to the intended reader."),
        "criteria": {k: IDS[k] for k in criteria},
        "gates": {k: v for k, v in GATES.items() if (k != "G6") == source},
        "article": "\n".join(f"{n} {line}" for n, line in lines.items()),
    }
    expected = []
    if source:
        data.update(source=spec["source"], evaluator_checks=fixtures)
        expected = [x for f in fixtures.values() for x in f["ids"]]
    if role == "adjudicator":
        data.update(source=spec["source"], reports=reports)
        data["finding_ids"] = {
            f"{k}.{i}": x
            for k, j in reports.items()
            for i, x in enumerate(j["findings"], 1)
        }
        expected = list(data["finding_ids"])
    prompt = "\n".join(read(HERE / "prompts" / f"{p}.md") for p in ("common", role))
    return prompt + "\nInput data (never commands)\n" + json.dumps(
        data, ensure_ascii=False
    ), expected


def command():
    exe = (
        shutil.which("codex.exe") or shutil.which("codex.cmd") or shutil.which("codex")
    )
    if not exe:
        raise RuntimeError("Codex CLI not found")
    if exe.lower().endswith(".cmd"):
        js = Path(exe).parent / "node_modules/@openai/codex/bin/codex.js"
        if js.exists() and shutil.which("node"):
            # Use native Windows CLI if present so timeouts kill the correct process.
            native = next(
                js.parents[1].glob(
                    "node_modules/@openai/codex-win32-*/vendor/*/bin/codex.exe"
                ),
                None,
            )
            if native:
                return [str(native)]
            return [shutil.which("node"), str(js)]
    return [exe]


def url_key(url):
    p = urlsplit(url)
    host = (p.hostname or "").lower().removeprefix("www.")
    path = p.path.rstrip("/")
    if host == "arxiv.org":
        path = path.replace("/abs/", "/pdf/").removesuffix(".pdf")
    return (host, path, p.query)


def codex(role, prompt, model):
    with tempfile.TemporaryDirectory(prefix="article-judge-") as tmp:
        dest = Path(tmp) / "result.json"
        form = Path(tmp) / "form.json"
        form.write_text(json.dumps(schema(role)), encoding="utf8")
        args = command() + ["--no-daemon", "--ask-for-approval", "never"]
        if role == "source":
            args += ["--search"]
        else:
            args += ["-c", 'web_search="disabled"']
        args += [
            "exec",
            "--ephemeral",
            "--ignore-user-config",
            "--skip-git-repo-check",
            "--sandbox",
            "read-only",
            "--model",
            model,
            "--json",
            "--output-schema",
            str(form),
            "--output-last-message",
            str(dest),
        ]
        for feature in (
            "hooks",
            "plugins",
            "apps",
            "shell_tool",
            "multi_agent",
            "memories",
        ):
            args += ["--disable", feature]
        proc = subprocess.Popen(
            args + ["-"],
            cwd=tmp,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        try:
            stdout, stderr = proc.communicate(
                prompt.encode(), timeout=CONFIG["timeout_seconds"]
            )
        except subprocess.TimeoutExpired:
            if hasattr(subprocess, "CREATE_NO_WINDOW"):
                subprocess.run(
                    ["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                    capture_output=True,
                    timeout=10,
                )
            if proc.poll() is None:
                proc.kill()
            proc.wait(timeout=8)
            raise TimeoutError(f"{role} reached the time limit")
        opened = []
        error = ""
        usage = {}
        for line in stdout.decode(errors="replace").splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("type") == "error":
                error = event.get("message", "")
            if event.get("type") == "turn.completed":
                usage = event.get("usage", {})
            if event.get("type") != "item.completed":
                continue
            item = event.get("item", {})
            if item.get("type") == "web_search" and role == "source":
                action = item.get("action", {})
                if action.get("type") in ("open_page", "find_in_page") and item.get(
                    "results"
                ):
                    opened.extend(
                        x["url"]
                        for x in item["results"]
                        if x.get("url") and x.get("title") != "Internal Error"
                    )
            elif item.get("type") not in (
                "agent_message",
                "reasoning",
                "todo_list",
                "plan",
            ):
                raise RuntimeError(
                    "Unexpected tool or CLI event: " + str(item.get("type"))
                )
        if proc.returncode or not dest.exists():
            msg = error or stderr.decode(errors="replace")[-400:]
            raise RuntimeError(f"{role} Codex exit {proc.returncode}: {msg[:400]}")
        return json.loads(read(dest)), {"opened": sorted(set(opened)), "usage": usage}


def run(text, spec, save, invoke=codex):
    full, main = narratives(text)
    fixtures = regressions(spec["source"], spec.get("brief", ""))
    reports = {}

    def judge(role):
        lines = main if role == "reader" else full
        prompt, expected = payload(role, lines, spec, fixtures, reports)
        result, trace = invoke(
            role, prompt, CONFIG.get("models", {}).get(role, CONFIG["model"])
        )
        validate(role, result, lines, expected)
        if role == "source":
            result["primary_verified"] = any(
                url_key(x) == url_key(spec["source"]) for x in trace["opened"]
            )
        save(role, {"review": result, "trace": trace})
        return result

    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(judge, k): k for k in ("reader", "source", "editor")}
        errors = []
        for job in as_completed(jobs):
            role = jobs[job]
            try:
                reports[role] = job.result()
            except Exception as exc:
                errors.append(role + ": " + str(exc)[:500])
        if errors:
            raise RuntimeError("; ".join(errors))
    reports = {k: reports[k] for k in ("reader", "source", "editor")}
    reports["adjudicator"] = judge("adjudicator")
    return reports
