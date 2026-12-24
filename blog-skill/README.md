# Research article writer

Use the global `$write-blog` skill from any Codex session. The default is standard. For example:

```text
$write-blog https://arxiv.org/pdf/1203.4691 --audience "Probability students"
$write-blog --mode quant <primary-url> <additional-url> --output synthesis.md
```

Without an output path the skill chooses an unused blog.md or numbered variant in the current directory outside the template. For direct CLI use, supply --output explicitly.

`C:\Code\blog-skill` is the reusable, clean template. Run `run_blog.py` to give each request its own temporary workspace and Codex home. The workspace includes the research-article skill and Stop hook. The hook can maintain reports, evidence and revision state while that request runs. When the process finishes, the temporary files are removed and only the requested article is exported.

```powershell
python -B C:/Code/blog-skill/run_blog.py https://arxiv.org/pdf/1203.4691 --output C:/Code/article.md
```

## Choosing the workflow

Use `--mode standard` (default) for the research writer and its normal review hooks. Use `--mode quant` for a quantitative research article that needs specialist revision first. The runner never infers the mode from the topic.

```powershell
python -B C:/Code/blog-skill/run_blog.py --mode quant https://arxiv.org/pdf/1203.4691 --audience "Probability students" --brief "Keep the exposition light" --output C:/Code/article.md
```

Both component skills live under `internal/` in this template. The runner exposes only the active component in the temporary workspace. Three ephemeral sessions share a temporary workspace. The first writes a complete draft. The second uses the installed specialist skill with its default five-round limit. Both run with hooks disabled. Only a specialist READY and rubric pass advance to the final session, which requests review before making edits. The runner checks that the first hook review covered the specialist draft and that the final report covers the exported bytes.

A hold, stall, failed rubric or execution failure in quant mode stops the pipeline with a nonzero exit and exports the latest available draft if possible. Check `error` and `review_verdict` before using the article. A completed editorial review can still return a non-passing verdict. The JSON field `quant_review` includes the specialist report and its draft hash. If `matches_export` is false, the exported draft differs from the specialist-reviewed version. There is no automatic return to the specialist. The JSON goes to stdout, so redirect it outside the template if you want to keep the audit.

Provide multiple paper URLs before `--output` to write a synthesis. The first URL is the primary source for the hook; the remaining URLs are included in the review brief. The referee is instructed to open and check them, but only primary-source access is enforced by the hook. The combined brief and additional URLs must fit within 1,500 characters.

`--audience` and `--brief` override the skill defaults. `--model` changes the writer model; the hook's reviewer model remains configured in `.codex/judge/policy.json`. The runner refuses to overwrite an existing output unless `--overwrite` is specified and refuses to export into the template directory.

The runner emits progress on standard error and a JSON result on standard output. `review_verdict` is reported only when a final report matches the article's bytes and source; `UNCONFIRMED` means no matching report was found. A non-passing review is not publication clearance. The final review report and raw panel evidence are request-local and removed after completion.

The runner uses the local Codex `auth.json` in an isolated temporary Codex home and creates trust there for the temporary workspace. It runs the reviewed workspace hook using the invocation-level hook-trust bypass. It requires a working Codex login, Python 3.11+, `jsonschema`, network access, and permission to use the configured models. No prior request's drafts or reports are injected. A temporary workspace is input separation, not an operating-system security boundary: a writer with full filesystem access could inspect other files, and abrupt termination may leave temporary files behind.

The Brownian regression fixture is maintained outside the writer's workspace at `C:\Code\blog-skill-archive\blog-writing-skills\regression-brownian.md`. Previous experiment drafts and the mindmap are also in `C:\Code\blog-skill-archive` and are not copied into new requests. The skill instructs the writer not to inspect evaluator material.

The Stop hook conducts three independent reviews and an adjudication; it may request up to three revisions. Its verdict and the output are model judgments, not a mathematical proof. Run `python -B .codex/review_hook.py --check` and `python -B -m unittest discover -s tests -v` from the template directory to check the installation offline. Starting Codex directly in the template bypasses the disposable runner and can leave drafts and review state there.
