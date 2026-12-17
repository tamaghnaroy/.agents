# Site Conventions

## Repository and deployment

- Repository: `https://github.com/tamaghnaroy/blog`
- Live site: `https://tamaghnaroy.github.io/blog/`
- Stack: Jekyll with the `minima` theme and GitHub Pages deployment from `main`.
- Configuration: `baseurl: "/blog"`; use `relative_url` for site-local links and assets.

## Posts

- Location: `_posts/`
- Filename: `YYYY-MM-DD-slug.md`
- Required front matter:

  ```yaml
  ---
  layout: post
  title: "Clear, specific title"
  categories: [theory, math]
  ---
  ```

- Existing public categories include `theory` and `math`. Preserve category order because it appears in the generated URL.
- A post with categories `[theory, math]`, date `2026-08-30`, and slug `example` is expected at:
  `https://tamaghnaroy.github.io/blog/theory/math/2026/08/30/example.html`.

## Rendering

- MathJax 3 is loaded globally. Use `$...$` for inline math and `$$...$$` for display math; define variables and keep display equations readable on small screens.
- Mermaid blocks render on the live site. Use fenced `mermaid` blocks for diagrams.
- Tables are responsive with horizontal scrolling on narrow viewports.
- The site uses a sticky desktop sidebar and a single-column layout below approximately 900px.
- Prefer static chart assets under `assets/` for reliable publication. Embed them with:

  ```markdown
  ![Descriptive chart caption]({{ '/assets/filename.png' | relative_url }})
  ```

- Use Chart.js only when interactivity is necessary; include the script in the post and verify it locally and live.

## Post quality

- Start with the problem, mechanism, or conclusion; avoid a generic introduction.
- Use one main idea per section and give every formal result a prose interpretation.
- Cite direct, stable primary sources for substantial claims.
- Use a callout when an assumption, timing issue, data constraint, or failure mode materially changes the conclusion.
- Finish with references and, where useful, a concise takeaway list or practical implication.

## Local preview and publication

- If the local toolchain is already available, serve the site with `bundle exec jekyll serve` and inspect the local post URL with Playwright.
- Do not add a Gemfile, install dependencies, change the theme, or modify GitHub Pages configuration merely to preview a post.
- Publishing is: validate the isolated change, commit the intended post and assets, push `main`, wait for Pages deployment, then inspect the live URL with Playwright.
