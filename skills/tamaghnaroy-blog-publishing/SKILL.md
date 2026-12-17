---
name: tamaghnaroy-blog-publishing
description: "Create, preview, and publish posts for tamaghnaroy/blog, a Jekyll GitHub Pages research blog. Use for posts, category pages, MathJax, Mermaid, charts, or publishing changes to https://tamaghnaroy.github.io/blog/."
---

# Tamaghna Roy Blog Publishing

Use this skill only for `https://github.com/tamaghnaroy/blog` and its GitHub Pages site at `https://tamaghnaroy.github.io/blog/`.

Read [site conventions](references/site-conventions.md) before creating or editing content. For evidence-led technical prose, also apply the installed `technical-blog-writing` skill.

## Draft and Publish Boundaries

- Treat “draft,” “write,” or “prepare” as permission to make local repository changes only. Do not commit or push.
- Treat “publish” as permission to create or edit the post, validate it, commit it, and push to `main`, unless the user scopes the request differently.
- Before any commit or push, show the proposed changed files and confirm the post’s title, filename, categories, and live URL. Never push unrelated changes.

## Authoring Workflow

1. Work from a clean, up-to-date clone of `tamaghnaroy/blog`; preserve unrelated worktree changes.
2. Create the post at `_posts/YYYY-MM-DD-slug.md`, using the local date unless the user specifies another date.
3. Add valid YAML front matter and choose existing categories whenever they fit.
4. Write in Markdown. Define notation before using it; use `$...$` inline and `$$...$$` for display math.
5. Add a worked example, derivation, code fragment, or numerical illustration where it makes the subject more actionable.
6. Use Mermaid for process, architecture, or dependency diagrams, Markdown tables for compact comparisons, and a static image in `assets/` for data charts when reliability matters.
7. Verify the new post's category-derived URL before publishing.

## Visual QA

Before publishing, preview locally if a usable Jekyll environment is available. Do not install Ruby dependencies or alter the site toolchain without the user's approval.

Use Playwright to inspect the post at desktop (1440px wide) and mobile (390px wide):

- title, date, category links, heading hierarchy, and post excerpt;
- MathJax rendering with no horizontal clipping;
- Mermaid diagrams, tables, code blocks, images, and external links;
- sidebar and content stacking on mobile;
- browser console errors and broken network resources.

After GitHub Pages deploys, repeat the visual check against the live URL. Report the live URL and any rendering issue; do not silently treat a successful push as proof of a successful site build.
