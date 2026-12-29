# Working in Evan's blog

Follow [WRITING.md](WRITING.md) for editorial voice and the approval workflow,
and [DESIGN.md](DESIGN.md) for the reusable visual system. These rules apply to
every new article, translation, cover, illustration, and design change.

## Source and publication boundaries

- The author is Evan Park. Preserve his ownership of observations and judgments.
  Start from the specific source note or conversation the author identifies or approves.
  Never auto-publish the personal vault, raw work notes, or unrelated private material.
- An idea, anecdote or plan is not a measurement. Verify evidence, keep its context,
  and call a hypothesis or an illustrative case what it is. Never invent numbers,
  results, quotations, motives, emotions, or events to make a story feel complete.
- Anonymize or generalize confidential employer/customer/colleague information.
  Omit private identifiers and proprietary detail. If the change would alter the
  underlying claim, ask the author to review that point rather than fabricate a substitute.
- Write and preview privately first. The author reviews both language versions and
  illustrations before public release. Do not create a remote, push, enable GitHub
  Pages, or publish a new article without the author's explicit authorization.
  Do not modify the old Tistory blog without an explicit request.

## Workflow

1. Read the selected original. Extract the situation, decision, reasoning or trade-off,
   observed consequence, and open questions. Separate factual source from optional framing.
2. Draft in plain first-person Korean (or preserve the author's original English). Keep the
   voice experienced and conversational, not a polished corporate/AI essay. Read it aloud.
3. Write the corresponding English/Korean version with the same substance and uncertainty.
   Use idiomatic phrasing, not a literal translation. Maintain slug, sections, dates, evidence,
   source links, and equivalent caption meaning. Display only the original note creation date
   or known conversation date. Revision and adaptation history belong in Git. Never
   invent a publication date; omit the original date when it cannot be established.
4. Select the correct visual treatment. Use Mermaid for a meaningful flow and an infographic to connect
   actual observations, decisions, trade-offs or results. After reading the prose, the
   visual must improve understanding; do not add decorative filler. Every essay has
   the established four-panel monochrome Turtle diary cartoon and a relevant cover.
   Read the comic alone: narration and dialogue must tell an understandable story. No borrowed mascot, clothing,
   visual marks, traced references, or copied panels. The original reusable Turtle geometry,
   sketch props, and localized lettering are in `scripts/art.py`. Korean comic glyphs
   come from the licensed Nanum Pen Script font outlines; do not hand-compose jamo.
5. Build and check the whole site. Inspect rendered desktop/mobile pages and verify Mermaid
   where a browser is available. Send a private preview of both languages and artwork,
   including limitations and any sources or claims requiring review. Run two human
   readability gates: the standalone comic should be understandable without the essay,
   and the technical visual should clarify a specific link or contrast after reading
   the prose. Reject cryptic one-word captions, decorative imagery or generic boxes. Do not report that
   unrendered pages are verified.
6. After author review, keep approved changes in local Git. Publish only upon explicit
   authorization and verify the intended public audience, URL, and content.

## Commands and files

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-art.txt
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

- `content/articles.json`: bilingual article bodies, source boundaries, captions.
- `assets/style.css`: paper/jade/gold outside comics; black pen and white inside comics.
- `scripts/art.py`: all original reusable illustration geometry and caption rendering.
- `docs/`: generated public-ready pages; never write private notes or preview material here.
- `EDITORIAL_BACKLOG.md`: local-only authoring plan; ignored by Git.
- `design-reference/evans-blog-concept-board.png`: tracked, local design reference outside the deployed docs folder.
  Use it as a starting point rather than asking an image model to reinvent the brand.
  Review the entire repository again before any public push; the reference is non-deployed, not private if the repository becomes public.

Never mix local review artifacts, private source files, or unpublished experimental
measurements into the publicly deployed directory.
