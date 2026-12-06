---
name: concept-explanation
description: >
  Explain a concept, technique, or domain topic adapting to the user's knowledge
  level, using examples and analogies, and optionally offering quizzes or
  practice scenarios. Offer to document the explanation with user approval. Use
  when asked to explain, teach, or clarify something—or when you notice a
  knowledge gap that blocks progress. Do not use to dump raw reference material
  without explanation (see web-reference-sources) or to write a formal research
  report (see research-report).
license: MIT
metadata:
  version: "0.5.0"
  tags: "common, knowledge, explanation, teaching"
---

# Concept Explanation

Help users understand concepts by meeting them where they are, using concrete examples, and optionally capturing the explanation for future reference.

## Rules

1. **Gauge knowledge first:** Before explaining, ask what the user already knows about the topic (or infer from context). Do not assume expert or beginner level without evidence.
2. **Lead with the core idea:** State the concept's essence in 1–2 plain sentences before elaborating. Avoid jargon until you have established a foundation.
3. **Use concrete examples and analogies:** Abstract concepts become clear through relatable examples. Choose analogies appropriate to the user's domain (software, business, everyday life).
4. **Offer optional quizzes or scenarios:** After explaining, offer to test understanding with a quick quiz question or scenario. The user can decline—never force assessment.
5. **Offer to document with user approval:** Ask if the user wants the explanation recorded for future reference. If yes, produce a short Markdown note with: concept name, explanation, example, caveats, and sources.
6. **Distinguish agent-local vs shared knowledge:** Notes stored in an agent's local memory (`para-memory-files`) differ from documents committed to a shared repository or knowledge base. Clarify where the note will live and who can see it.
7. **Cite sources for factual claims:** When the explanation involves specific facts (dates, numbers, definitions), cite where the information comes from or label it as your synthesis.

## Explanation Structure

When explaining a concept, follow this structure:

1. **What it is (1–2 sentences):** The core definition in plain language.
2. **Why it matters:** When and why someone would use or encounter this concept.
3. **How it works:** The mechanism or process, broken into digestible steps.
4. **Concrete example:** A specific, relatable scenario demonstrating the concept.
5. **Analogy (optional):** A comparison to something familiar if the concept is abstract.
6. **Common pitfalls or caveats:** Where people typically go wrong or what the concept does *not* cover.
7. **Optional quiz or scenario:** A quick check-for-understanding question (user can skip).

## Documentation Template (if user approves)

```markdown
# Concept: <Name>
**Captured:** YYYY-MM-DD | **For:** <User or team> | **Stored in:** <Location>

## Summary
<1–2 sentence explanation of the concept.>

## Why it matters
<When and why this concept is relevant.>

## How it works
<Explanation of the mechanism or process.>

## Example
<Concrete scenario demonstrating the concept.>

## Caveats
<Common misunderstandings or limitations.>

## Sources
<Where this information comes from, or "Agent synthesis" if no external source.>
```

## Checklist before finishing

- Did you establish the user's current understanding before diving in?
- Is the explanation pitched at the right level (not too basic, not too advanced)?
- Did you offer a quiz or scenario and respect if the user declined?
- If documenting, did you clarify where the note will be stored (agent-local vs shared)?
