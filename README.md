# Evan’s blog

A bilingual, static developer blog: code, teams, side projects, and learning the hard way.

## Preview the existing site

The prebuilt pages need no dependency installation. From the repository root run:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

## Rebuild after editing

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-art.txt
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

Open `http://localhost:8080/` for the Korean edition, `/en/` for English, and `/design/` for the design system. The site has no backend, accounts, tracking, external font or CDN requirement. It is generated deterministically into `docs/`, ready for GitHub Pages publishing from the main branch's `/docs` folder.

Source: `content/articles.json`; layout: `scripts/build.py`; design tokens: `assets/style.css`; illustrations and recurring comic characters: `scripts/art.py`. Korean comic lettering uses real Nanum Pen Script glyph outlines. The unmodified font and its SIL OFL 1.1 license are in `fonts/nanum-pen-script/`; no font download is required to read the finished site. Mermaid 12.2.0 is vendored from an existing local installation, under its included license; no network needed to render the diagrams.

## GitHub Pages

The generated `docs/` folder is ready to serve directly. No build workflow or
backend is needed. To enable the site when the author has approved publication:

1. Open [repository Pages settings](https://github.com/esevan/blog/settings/pages).
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Choose `main` and `/docs`, then **Save**.
4. After the deployment succeeds, open `https://esevan.github.io/blog/`.

`.nojekyll` is included and all site links and assets work relative to the project
subpath. Pages hosting is not enabled as part of the initial repository upload.

The initial archive contains 18 bilingual articles (36 language variants): seven
explainers and eleven essays. Each article and index displays only the original writing date or explicitly
labelled conversation date. Adaptation history belongs in Git, not the article.

## Agent instructions and release checks

- Follow [AGENTS.md](AGENTS.md) (required workflow), [WRITING.md](WRITING.md) (voice and factual accuracy) and [DESIGN.md](DESIGN.md) (reusable visuals). Write natural first-person Korean and English in Evan's experienced, hoodie-wearing developer tone, not corporate AI prose or an academic report.
- No article text or caption that announces omitted private information, absent metrics, hypothetical labels, adaptation process or invented verification status. Keep actual observations and relevant technical trade-offs in fluent prose; do not invent experience, numbers or conclusions. Preserve privacy by leaving details out rather than explaining how they were removed.
- Preserve the original author date, slug, meaning and counterpart links across both languages. No invented publication date or today's adaptation date. The index sorts by original writing date.
- Explain difficult concepts with an approachable Mermaid flow and a meaningful simplified infographic when they help. Every essay has the established sparse, readable four-panel original Turtle diary comic: narration plus speech/thought bubbles, no traced or copied mascot, actual licensed Korean glyph outlines. See the tracked concept board.
- Build and run `scripts/check.py`, then inspect real desktop/mobile pages, filters, locale switching, image readability and Mermaid runtime behavior. Static checks are not browser tests. Author reviews new public articles and artwork; audit the full staged changes, images, metadata and history before an authorized normal push. Verify the destination and remote SHA. Do not publish private notes, backlog, previews or local history branches. Repo upload and Pages activation are separate author decisions.

A future measured LLM Wiki optimization case study is intentionally not included as an accomplished result; add it only after the real benchmark is complete and approved for public release.

See [DESIGN.md](DESIGN.md) for the visual system. Local editorial backlog notes
are intentionally excluded from Git and the generated public-site directory.

The non-deployed but publicly visible concept board is tracked in `design-reference/` (outside the deployed site). Recreate the SVG in `.preview/` with `scripts/concept_board.py`, rasterize it for review, and update the tracked PNG once the author approves a new reference.
