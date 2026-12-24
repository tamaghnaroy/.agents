---
name: write-blog
description: >-
  Write a research blog post explaining one paper or synthesizing multiple
  public sources into a Markdown article. Use for research explainers and
  source-based scientific or quantitative articles, including requests for
  specialist quant revision during drafting. Engineering implementation
  walkthroughs and architecture decision posts belong to technical-blog-writing.
---

# Write a research blog

Run the disposable article workflow once from the caller's directory. The runner
owns drafting, specialist revision, and review. Do not draft inline, call the
component skills separately, or edit the exported article after review.

- Accept one or more public HTTP(S) source URLs in order. Put a designated
  primary source first. If only local files or a topic are provided, obtain the
  corresponding public URLs before running. Never upload private files.
- Default to standard. Use quant only when the user explicitly selects quant mode
  or requests the quant revision loop. A mathematical topic alone stays standard.
- Pass the requested audience via --audience and depth, style, goal, and other
  preferences via --brief. Omit unspecified options. Keep additional URLs and
  brief within the runner's combined 1,500-character limit.
- Resolve --output against the caller's directory. Default to blog.md, then
  blog-2.md, blog-3.md, etc. if occupied. Keep exports outside the template
  and skill directories. Only use --overwrite when replacement is requested.

Example PowerShell invocation, substituting the user's arguments as literal values:

```powershell
python -B C:/Code/blog-skill/run_blog.py --mode standard 'https://arxiv.org/pdf/1203.4691' --audience 'Probability students' --brief 'Keep it light' --output './blog.md'
```

The runner uses temporary Codex sessions with full filesystem access. Keep
progress on stderr separate from the JSON on stdout. Read the result even on a
nonzero exit. Return a link to the Markdown, the selected mode, the final
review_verdict and any unresolved issues. For quant, include the specialist
status and mention when matches_export is false. Surface any error, including
holds and missing reviews. A saved draft alone does not establish a pass.
Do not publish.
