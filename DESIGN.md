# Editorial design system

**Evan's blog** is an experienced developer's personal journal, not a corporate website or dashboard.
The composition is intentionally calm: warm paper, readable ink, large headings, clear
hierarchy, and compact visual explanations. Articles should be understandable from
a phone; never depend on hover, tiny labels, or a wide diagram.

## Tokens

| Token | Hex | Role |
|---|---|---|
| Paper | `#F9F7F1` | Background |
| Card | `#FFFDF8` | Reading and illustration surfaces |
| Ink | `#18362F` | Main headings and illustration outlines |
| Jade | `#176F60` | Links and flow |
| Mint | `#DCEBE0` | Diagram and illustration background |
| Gold | `#E6B75A` | Decision / highlight |
| Rust | `#A34A32` | Exception, trade-off, friction |

- Serif English headlines, Korean Sans headlines, system sans body and small monospace labels.
- 810px article max width, 1.88 line height, plain developer-journal labeling.
- 1px borders, restrained 6–12px radius, mostly flat surfaces rather than heavy shadows.

## Explanation article

Use a visual only when it helps the reader understand the article better. After reading,
the infographic should make a specific relationship, comparison, consequence, or decision
easier to grasp. Do not invent three generic cards to fill space.

- Use a meaningful Mermaid flow, clearly tied to the described design or experience. Keep it small: low-level details belong in prose or a reference. Use an ordinary caption, not a methodological disclaimer.
- Abstract complex ideas by connecting concrete evidence: observed symptom → change → result
  or next check; alternative → constraint → consequence; before → after. Keep the important
  numbers in their actual context, without defensive report-style commentary.
- Explanatory visual content must remain understandable on a phone. The comparison columns
  stack in sequence on mobile. Captions explain how to interpret the figures, rather than
  repeating the heading. The reader should be able to say what the diagram clarifies.
- Keep explanatory article body free of redundant decorative cover art. A small homepage
  thumbnail may help navigation, but don't add a full illustration if the diagram and
  infographic already do the job.
- If an infographic or diagram adds no clarity after the prose, remove it or replace it
  with the appropriate simpler visual before publishing. Never draw a picture just to fill
  the layout.

## Essay article

Every essay must have (maintain the approved concept board and the established original character):

- One clean custom cover based on its core metaphor, with a concise caption.
- Exactly four comic panels: establish situation; reveal friction; show the judgment;
  show the change or the unanswered question. Avoid merely parroting the article.
- Use readable, localized narration plus speech/thought dialogue in the panel itself,
  not cryptic labels. Test the strip without the surrounding essay: the reader must
  understand the situation, disruption, decision and outcome. The artwork is shared;
  alt text reproduces the narration/dialogue and longer descriptions remain accessible.

### Recurring character: Turtle

- An original little upright storybook turtle, drawn in lightly imperfect black pen. Big round
  head, dot eyes, visible shell with sparse hatch marks, tiny arms and legs. No borrowed
  clothing, recognizable trademark details, traced reference, colored fill, or glossy vector look.
- The same silhouette, character geometry and line style recur. Expression, gesture, and the
  tiny everyday props vary. Standing, thinking, walking and sitting illustrate the range.
- Draw the four panels as a personal diary: thin irregular rectangular pen frames in a 2×2
  grid (one-column on small mobile screens for reading), generous pure white space,
  one small scene per panel. Readable handwritten narration establishes what happens,
  while the speech/thought bubbles communicate judgment and response. Finish with a quiet observation,
  not a busy diagram or a forced punchline.
- Reuse `turtle()`, simple sketch props, and localized narration/dialogue rendering in
  `scripts/art.py`. Each language gets the same scene with its own short captions; accessible
  full descriptions remain in the article. Use font outlines from the official SIL OFL 1.1 Nanum Pen Script for Korean captions; license and unchanged upstream font are tracked, and SVG outlines need no browser webfont.
  Never synthesize Hangul by drawing the individual jamo; compound vowels and finals
  must retain their actual font composition. The original font and license are in `fonts/`. Validate every glyph against the source strings and visually inspect examples with 과, 권, 읽, 뛰 and other compound vowels/final consonants. Read text at phone size; readability beats a stylistic imitation of handwriting.
- Outside the comic, the architecture and editorial covers retain warm paper, jade and gold.

## Writing voice

Write as Evan, an experienced 영포티 developer in a hoodie, not an AI press release or research paper. Descriptions and captions remain direct and specific. No “we omitted details,” “hypothetical only,” “not quantitatively measured,” fabricated verification status, boilerplate disclaimers, or source-editing commentary. Follow WRITING.md. The article and image should complement each other.

## Bilingual publishing

The Korean and English versions use one canonical slug and the same section structure,
visuals, factual meaning, original writing date and source links. Translate meaning in the author's first person; do not invent experiences or observations. Prefer idiomatic English rather than literal translation. Show only the original note/writing date or labelled original conversation date; no adaptation/publication/revision labels. The language switch always returns the counterpart document.

## Build / check

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-art.txt
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
```

The checks cover both locales, original dates and index sorting, banned editorial labels, local links, paired visual fields, four narrated/dialogue panels, Korean glyph outlines and SVG validity. Static validation cannot establish narrative or visual clarity. In a real browser test representative desktop/mobile routes, language toggles, menu/search/filters, Mermaid rendering, image loading, metadata fit and page width. Read both comics independently; then look at diagrams after reading the relevant prose. Verify readability at phone size. Report any skipped browser check honestly. Ask for author review and scan source/commit/image history for private material before an authorized public push.

The tracked design reference (not in the deployed site, but visible in the public repository) is [design-reference/evans-blog-concept-board.png](design-reference/evans-blog-concept-board.png). It is outside the deployed docs folder. Review it and the rest of the repository again before any public GitHub push.

## Historical engineering archive

For author-approved retrospective engineering articles, use the relevant project year, not the date of transcription or publication. Set `dateKind: historical` and a January 1 sorting key for that year; display only the year as the design period. Cite the actual dates of public PRs, papers and talks in the text. This does not backdate authorship or apply to ordinary original notes or essays. These explainers use diagrams and meaningful comparisons without comics.
