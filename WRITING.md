# Writing Evan's blog

**Evan’s blog**: 코드 짜고, 팀 꾸리고, 삽질한 기록.
**English**: Writing code, building teams, learning the hard way.

This is the blog of a working developer who has built and operated things and helped
teams make decisions. It should read as the author's own thinking, not a generative
AI's generic view of engineering.

## Voice

- **First person, specific, modest.** What did I see? What did I change? Why? What
  happened next? What remains unresolved? Begin with the situation, not a grand claim.
- **Conversational, not juvenile.** A developer in his forties can use familiar words
  like 삽질, 막혔다, 일단, and 실제로. Use them when natural, not to imitate slang or
  force humor. English should sound like an experienced working engineer.
- Short sentences and paragraphs when the thought allows. Use technical terms when
  precise, then explain the ones a reader needs. Don't substitute polished prose for
  real trade-offs. Leave an unresolved conclusion unresolved.
- Avoid default AI phrases and essay scaffolding: “빠르게 변화하는 시대”, “단순한 X를
  넘어 Y”, “새로운 가능성을 열다”, “본질적으로 중요한”, “혁신적인 여정”, “결론적으로
  우리는...”, generic balanced three-point executive summaries, and invented dramatic
  anecdotes. Avoid grand titles disconnected from the actual story.
- Keep the author's distinctive expressions and ideas from the original note. Do not
  add autobiography, emotional interpretation or heroic self-praise. If a source is
  brief, draft a brief post rather than making up a longer narrative.

**Before:** “AI 시대, 기술과 사람 사이의 새로운 가치를 발견하는 여정.”
**After:** “코드는 빨리 나오는데, 검토할 스펙은 계속 쌓인다. 이게 정말 빨라진 걸까?”

**Before:** “This paradigm reshapes engineering excellence by unlocking productivity.”
**After:** “The code was ready, but the specs piled up. We hadn't removed the bottleneck.”

The second pair is a voice example, not a template for every article. Reuse the
author's actual experience; vary the structure naturally.

## Get the facts right without writing a paper

For each article, retain a local source note or clear attribution without publishing
raw private source content. The writer should be able to point to the source for
each consequential factual claim.

| Claim type | Treatment |
|---|---|
| Direct observation | State the specific situation and what was observed. |
| Experiment | Give the tested configuration, comparison, metric and limitation when known. |
| Uncontrolled experience | Say it was an individual observation, not a measured causal effect. |
| Proposed design | Label it as a proposal, not an implemented or proven system. |
| Hypothetical case | Make it unmistakably illustrative. |
| Unknown | Omit it or describe the open question in the author's own words; do not infer a result. |

Do not put nervous disclaimers, “scope of the record” boxes, methodology caveats, or source-editing commentary into a post. This is a developer’s journal, not a research paper. Write observations in the first person, a proposal as what I want to build, and an example as an ordinary hypothetical (“suppose…”). If a claim cannot be made accurately and naturally, cut it. Keep technical trade-offs in the story, not a legalistic apology. Read the entire article aloud: cut any paragraph that interrupts the flow to explain what was omitted, generalized, or not measured.

A good review asks whether the author actually said or observed the claim, whether
the decision/context were preserved, whether the text sounds like the author, whether
the examples expose private work or people, and whether both languages say the same thing.
The user reviews the draft and visuals privately before public publication.
Display only the original writing date (or explicitly labelled conversation date).
Adaptation and revision dates belong in Git history; never invent a publication date.

## Explain or reflect

**Explainers:** The article reads like a practical explanation. Make the important
flow visible with Mermaid, then show the useful relationship or comparison with a
smaller infographic. A figure should answer a specific question after the reader
reads the relevant prose: what changed, how does it connect, or what does the result
mean? Use evidence and its caveats, not generic boxes. If it only fills space, remove it.
Label diagrams clearly as actual implementation, conceptual flow, or hypothetical example.

**Essays:** Let the story breathe. A clean editorial cover fits the topic. Use exactly
four small black-and-white diary panels, original Turtle mascot geometry, readable handwritten narration and natural speech/thought bubbles, ample blank space,
and a quiet realization or joke that fits the article. Read the four panels in isolation:
a new reader should understand what happened, what went wrong, the decision and the result.
Don't leave the reader to decode one-word cues. Do not duplicate the whole essay in a comic. Refer to DESIGN.md and the tracked non-deployed concept board in design-reference/. The character, marks and situations must remain original.

## Bilingual parity

The approved source language leads. Translate intent, not the syntax of each sentence.
Both versions preserve the same section structure, evidence boundaries, dates, links,
uncertainty, visual facts, and the author's perspective. For a comic, localize the
short text and thought bubbles without changing the scene or character. The approved
Korean/English counterpart links must resolve to the same slug. Review them together.
