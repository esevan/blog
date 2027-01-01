# Working in Evan's blog

This is Evan Park's personal bilingual engineering blog: **코드 짜고, 팀 꾸리고, 삽질한 기록.** Follow [WRITING.md](WRITING.md) for voice and [DESIGN.md](DESIGN.md) for visuals. The [concept board](design-reference/evans-blog-concept-board.png) is the reusable design reference, not a screenshot. These rules apply to every writer, translator, illustrator, and coding agent.

## Non-negotiable editorial decisions

- Write as Evan in the first person, in Korean and English: an experienced developer in a hoodie (영포티), technically precise, conversational, self-aware, and occasionally dry or funny. Start with the actual moment, not broad AI-era rhetoric. Never write like a case-study generator, researcher defending a paper, or a polished management consultant.
- **No AI disclaimers or editing commentary.** Do not announce that sensitive details were omitted, an example was fictional, data was not measured, or the note was adapted. Leave the unwanted detail out silently. No “기록의 범위”, methodology caveat box, fabricated verification status, repeated qualifications, filler conclusion, or meta description of the editing process. If a statement needs such a disclaimer to be true, remove it or make it an ordinary, accurate first-person sentence.
- Preserve real events, figures, chronology, decisions and the author's reasoning. A result is an observed result, a proposal is what I want to build, and an example can start with “예를 들어…” / “Suppose…”. Never invent personal experience, feelings, explanations, quotations, causal claims, numbers, or outcomes. Do not turn a thought experiment into a claimed event. Technical caveats that affect an actual decision belong in the narrative rather than a defensive aside.
- Use the actual original author date only, from the source's `Created` or known original writing date; for conversation-derived essays, label the date as conversation record. No upload, adaptation, revision, AI processing, or fabricated publication date in the post, index, or metadata. Sort by original date. If the date cannot be established, hold the draft for the author's review rather than assigning today's date.
- Protect privacy by omission, not by telling the reader that information was omitted. Do not copy raw notes or identifiers, employer secrets, customer data, internal metrics, colleague names, personal/family information, or private file/share links. If removing them changes the claim, ask Evan privately or leave the claim out.

## Workflow

1. Read the specific authorized source note/conversation. Extract the situation, decision, trade-off, observed consequence, and the author's distinctive phrasing. Keep any verification notes in private working material, not the public repository.
2. Draft one coherent first-person post. Use short natural paragraphs; jargon only where useful. Read the full article like a human reader and eliminate anything that interrupts the flow to explain the act of writing it. A brief source can be a brief post.
3. Write the equivalent Korean/English counterpart. Translate intent, not sentence syntax. Keep one slug, identical original dates, factual meaning, logical sections, correct numbers, source links, and equivalent artwork/dialogue. Read both versions aloud.
4. Choose useful visual treatment. Explainers use Mermaid for the relevant flow and a simplified infographic when it makes a difficult relationship or comparison clearer after reading. No decorative filler. Essays have a relevant editorial cover and exactly four sparse monochrome original Turtle diary panels. Narration and speech/thought dialogue must let a reader understand the comic on its own, without reading the article. No generic labels or cryptic one-word captions. Reuse original character geometry; never trace/copy a recognizable mascot, reference drawing, clothes, logo, or panel.
5. Korean lettering must use real composed glyph outlines from the licensed Nanum Pen Script in `fonts/nanum-pen-script/`; never hand-compose jamo. The generator checks full modern Hangul coverage, and static checks verify all narration/dialogue labels and their outline counts. Inspect actual rasterized panels for readability (including compound vowels/final consonants such as 과, 권, 읽, 뛰). Check English dialogue too. Follow the tracked style and palette; preserve white space without sacrificing text.
6. Generate `docs/` and run the static tests. Inspect representative desktop/mobile pages using a real browser, test search/category/format filters, language switching, navigation, images and actual Mermaid SVG rendering. At the mobile width check heading/metadata fit, no horizontal page overflow, readable comic speech/narration, stacked comparison rows and legible diagram. Test reciprocal locale routes and dates. Read a comic alone, then a technical visual with its prose. Static checks do not prove visual comprehension or browser rendering; report any unverified part privately.
7. Review both languages and visuals with Evan before a new public article, along with any information that requires a private author decision. Public repo upload and GitHub Pages activation are separate. Only push or activate the site when explicitly authorized. The public repo is `esevan/blog`; do not push the local editorial-history branch, private backlog, raw vault, preview artifacts, hidden metadata, or unaudited Git history. Scan the exact staged changes and commit history for sensitive content and ensure the remote SHA matches after a normal non-force push. Never modify the old Tistory blog without explicit authorization.

## Repository and commands

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-art.txt
python3 scripts/art.py
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs
```

- `content/articles.json`: canonical bilingual text, original date/dateKind, visual data, captions and public reference links. Never insert evidence/disclaimer boxes, editing dates or private source notes here.
- `assets/style.css`: consistent paper/jade/gold outside comics; monochrome comic artwork.
- `scripts/art.py`: original Turtle geometry, comic props, licensed Korean glyph outlines and editorial covers.
- `scripts/build.py`: both locales, accessible site, original date metadata, local links and prebuilt site.
- `scripts/check.py`: structural, date, editorial, visual, glyph, and link validations.
- `docs/`: generated public-ready GitHub Pages site with `.nojekyll` and relative links. No backend, CDN or build workflow required for deployment.
- `fonts/nanum-pen-script/`: upstream unmodified font and OFL license; generated SVG outlines avoid web-font dependencies.
- `EDITORIAL_BACKLOG.md`, `.preview/`, `.venv/`: local-only ignored files; never commit them.
- `design-reference/`: tracked non-deployed reference. It is still publicly visible in GitHub, so audit the image and text as public content; use it rather than reinventing the brand.

## Historical engineering archive

For author-approved retrospective engineering articles, use the relevant project year, not the date of transcription or publication. Set `dateKind: historical` and a January 1 sorting key for that year; display only the year as the design period. Cite the actual dates of public PRs, papers and talks in the text. This does not backdate authorship or apply to ordinary original notes or essays. These explainers use diagrams and meaningful comparisons without comics.
