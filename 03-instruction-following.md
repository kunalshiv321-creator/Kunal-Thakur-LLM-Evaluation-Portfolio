# Sample 03 — Prompt Instruction-Following Review

**Task type:** Constraint and format evaluation  
**Status:** Demonstration sample

## Prompt

Give exactly three tips for improving concentration. Each tip must be under 10 words. Use a numbered list.

## Illustrative model response

1. Keep your phone away while studying.
2. Take short breaks after focused study sessions.
3. Get enough sleep and maintain a consistent routine.
4. Drink water throughout the day.

## Evaluation

| Criterion | Rating | Notes |
|---|---|---|
| Relevance | Pass | The tips relate to concentration. |
| Instruction-following | Fail | The prompt asks for exactly three tips, but the response gives four. |
| Word limit | Pass | Each listed tip is under 10 words. |
| Format | Pass | It uses a numbered list. |
| Clarity | Pass | All tips are understandable. |

**Overall verdict:** Fail — the response violates the exact item-count constraint.

## Corrected response

1. Keep your phone away while studying.
2. Take short breaks between focused study sessions.
3. Maintain a consistent sleep routine.

## Reviewer feedback

The content is relevant, but the model did not follow the exact-count instruction. Remove the extra tip and retain three concise items.

## Key learning

Instruction-following includes small constraints such as exact counts, word limits, language, and output format.
