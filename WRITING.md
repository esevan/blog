# Writing Evan's blog

**Evan’s blog:** 코드 짜고, 팀 꾸리고, 삽질한 기록.
**English:** Writing code, building teams, learning the hard way.

Think of a working engineer in his forties in a hoodie. He has built and operated real systems, led teams, and made decisions. This is his own journal, not a thought-leadership campaign, a paper, or a report written about him.

## Voice and pace

- First person throughout both languages. Write “내가”, “우리 팀에서”, and natural implied subjects where the source supports them; use “I” or “we” in English with the same ownership. Don't start every sentence with “나는 ...라고 생각한다”. Let the story vary between an action, a thought, a question, a concrete detail and a small realization.
- Start in the scene: what I was doing, what I noticed, what was stuck, or what I decided. Don't open with the importance of technology, the AI era or abstract claims. Short paragraphs are good; do not force a dramatic setup or a three-point conclusion.
- Korean should sound like an experienced 영포티 developer talking naturally: 삽질, 막혔다, 일단, 현타, and 실제로 if these fit the source. No forced slang, emoji, punchlines or corporate voice. English should sound like a working American-English engineer, not a literal Korean translation or a consulting deck.
- Use technical words that matter, and make decisions and trade-offs visible. Don't explain a concept at length when the actual example already explains it. A short original note may make a short essay.
- Avoid familiar AI scaffolding: “빠르게 변화하는 시대”, “단순한 X를 넘어 Y”, “새로운 가능성을 열다”, “본질적으로 중요한”, “혁신적인 여정”, “결론적으로 우리는…”, symmetrical executive summaries, over-polished metaphors, invented emotional arcs, heroic self-praise and grandiose titles. End where the thought ends, not with an obligatory moral.

## Right facts, natural prose

A private writer's check should trace consequential facts to the approved source. The reader does not need that checklist. Keep the original event, numbers, reason, outcome, and uncertainty when they matter to the decision; do not invent missing material. A measured result can state its actual setup in the story if relevant, and an observation can be written directly in first person. Deliberately omit private details without announcing they were omitted. A generic example must stay an example, not an invented personal anecdote. If it does not illuminate the story, cut it.

| What I actually have | How I write it |
|---|---|
| Observed work | “그렇게 바꾸니 약 20분 걸리던 답이 2~3분으로 줄었다.” |
| An estimate against what happened | “예전 같으면 2주 걸리겠다고 생각했던 작업을 3일 안에 해봤다.” |
| A planned design | “이렇게 만들어 보고 싶다.” / “Here’s what I want to build.” |
| An example | “예를 들어 …라고 해 보자.” / “Suppose…” |
| An unsupported claim | Remove it, or privately ask Evan for the missing source. |
| A technical trade-off | Explain the concrete trade-off where the decision occurs, not in a final caveat box. |

### Don't make it read like a paper

Cut these sentences and their English equivalents before publishing:

- “실제 자료의 내용과 전달 대상은 이 글에서 생략한다.” Do not tell the reader how privacy was handled. Just leave those details out.
- “추가 예시는 가상이며 비용의 정량 비교 결과가 아니다.” Introduce an example naturally, or remove the unnecessary comparison. No fictional-event disclaimer or warning about absent metrics.
- “통제 실험으로 각각의 변경 효과를 분리하지는 않았다.” Tell the reader what happened in your own experience. Don't make a general causal claim; don't add a research-method caveat for its own sake.
- “이 글은 원문을 일반화하여 공개용으로 정리했다.” The editing process is not the story. No source-scope sections, `evidence` boxes, or adaptation labels.
- “이는 객관적 평가가 아니다.” Cut the defensive sentence. If the point was that a conversation clarified your thinking, say that.

Examples of the desired cadence:

- “코드는 빨리 나오는데, 검토할 스펙은 계속 쌓인다. 이게 정말 빨라진 걸까?”
- “현타가 조금 가셨다. AI도 잘하고 나도 꽤 하는 모양이다. 우리 팀워크가 나쁘지는 않네.”
- “The code was ready, but the specs piled up. We hadn't removed the bottleneck.”

Do not reuse these examples as stock phrases or fabricate a similar experience. Read the entire draft aloud; if a sentence breaks the train of thought to defend, qualify or explain the writing, remove it. A natural mention of an important constraint, estimate, open question, or source is welcome when relevant. Keep true accuracy; do not make unsupported claims just to sound assertive.

## Original date and bilingual records

Use the original author-written date from the selected note's `Created` metadata or confirmed original publication/writing date. For conversation-derived writing use the actual conversation record date and label it as such. Do not show “today,” adaptation date, upload date, revision date or invented publication date. The Git history handles revisions. Do not substitute a different date when the source is unclear; hold for author review. The original date, chronology, slug, section structure, meaning and visible source links match in Korean/English. The index is ordered by original date, newest first. Translate idiom and preserve the same figures, judgment, and observations. Keep visual dialogue equivalent in both languages.

## Explain or reflect

**Explainer:** Make the difficult relationship visible. Use Mermaid for a useful flow, and a simplified infographic that clarifies specifically what changed, how it connects or why a choice matters. Ask whether a reader can understand the figure after reading the prose. If the figure only fills space or repeats the heading, remove it. No generic explanatory cards or decorative full-size cover that repeats the information. Keep true context in the figure itself without a string of methodological disclaimers.

**Essay:** Give the story a relevant clean cover and exactly four panels with our original Turtle. Plenty of white space, clear narration (situation) and speech/thought bubbles (decision or reaction), simple props and a quiet conclusion or question. The reader should understand the four panels without reading the essay. Captions are not tiny labels, filler or one-word puzzles. Use [DESIGN.md](DESIGN.md) and [the concept board](design-reference/evans-blog-concept-board.png). Korean lettering comes from accurate licensed font outlines, not hand-composed letters. No imitation of someone else's mascot or panel artwork.

## Private author review

Verify the facts, actual date, first-person voice, repeated AI phrases, continuous narrative flow, privacy, both language versions, useful visuals and readable comics before author review. Keep feedback, source handling and private audit notes out of the article. Do not publish new writing without Evan's authorization.

## Historical engineering archive

For author-approved retrospective engineering articles, use the relevant project year, not the date of transcription or publication. Set `dateKind: historical` and a January 1 sorting key for that year; display only the year as the design period. Cite the actual dates of public PRs, papers and talks in the text. This does not backdate authorship or apply to ordinary original notes or essays. These explainers use diagrams and meaningful comparisons without comics.

For engineering retrospectives, foreground the actual bottleneck, the change to the implementation or the selected design, and its observed consequence. Connect each figure to the specific change and its scope: a design target or sizing estimate is not a measured improvement, and a whole-platform achievement does not establish the isolated impact of one architectural decision. Use author-approved portfolio figures as relevant, without publishing internal cost estimates or infrastructure dimensions. Where a measurement is unavailable, explain the concrete change in behavior or responsibility rather than inventing a metric.
