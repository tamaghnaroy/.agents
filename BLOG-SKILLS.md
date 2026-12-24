# Research and engineering blog skills

This repository mirrors the Windows installation. The global research skill calls
a runner outside the skills discovery directory. Restoring only the skills
directory leaves the runner and its review hooks missing.

| Repository path | Windows destination |
| --- | --- |
| `skills/write-blog` | `%USERPROFILE%\.codex\skills\write-blog` |
| `skills/technical-blog-writing` | `%USERPROFILE%\.codex\skills\technical-blog-writing` |
| `blog-skill` including the hidden `.codex` folder | `C:\Code\blog-skill` |
| `blog-skill-archive/blog-writing-skills/regression-brownian.md` | `C:\Code\blog-skill-archive\blog-writing-skills\regression-brownian.md` |

Keep the two components under `blog-skill/internal` out of global skill directories.
If upgrading, retire any old standalone copy of `quant-blog-revision-loop` once
its contents are accounted for. Keep the regression fixture separate from the
temporary writer workspace.

See [runner setup, permissions and tests](blog-skill/README.md) before use.
The runner launches Codex with full filesystem permissions. Use only on a
trusted machine with your own Codex login.
