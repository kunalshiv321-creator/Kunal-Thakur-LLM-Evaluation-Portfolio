# LLM Evaluation & AI Data Annotation Portfolio — Kunal Thakur

Hands-on demonstration portfolio showcasing structured **LLM Response Evaluation**, **Prompt & Rubric Assessment**, **Side-by-Side (SxS) Model Comparison**, and **Quality Assurance (QA)** workflows.

> **Disclaimer:** All prompts, datasets, rubrics, and scripts in this repository are original, synthetic demonstration samples created to illustrate evaluation methodology. No proprietary client data, internal tooling, or NDA-protected materials are included.

---

## Core Competencies
- **LLM Response Evaluation:** Factual accuracy verification, hallucination detection, and instruction-following audits.
- **Side-by-Side (SxS) & RLHF Rating:** Multi-criteria scoring across helpfulness, truthfulness, constraint adherence, and tone.
- **Bilingual Quality Review:** Evaluating English and Hindi/Hinglish prompts and model outputs for naturalness and intent alignment.
- **Structured QA & Scripting:** Organizing annotation datasets (`.csv`) and automating basic rubric validation with Python.

---

## Repository Contents

| File | Description |
| :--- | :--- |
| [`evaluation-rubric.md`](./evaluation-rubric.md) | Multi-dimensional scoring rubric covering accuracy, instruction adherence, clarity, and safety. |
| [`01-factual-accuracy.md`](./01-factual-accuracy.md) | Sample audit catching confident factual hallucinations and verifying claims. |
| [`03-instruction-following.md`](./03-instruction-following.md) | Constraint-checking sample (word count limits, formatting rules, negative constraints). |
| [`sample_comparison.md`](./sample_comparison.md) | Side-by-side (Model A vs. Model B) preference evaluation with evidence-based rationale. |
| [`sample_annotations.csv`](./sample_annotations.csv) | Sample structured annotation dataset demonstrating consistent labeling. |
| [`sample_ratings.csv`](./sample_ratings.csv) | Sample multi-dimension rating log across test prompts. |
| [`evaluate_sample.py`](./evaluate_sample.py) | Python demonstration script for programmatic constraint and rubric checks. |
| [`skills_summary.md`](./skills_summary.md) | Overview of evaluation workflows, QA practices, and domain experience. |

---

## Operational QA Checklist
- **Pre-Evaluation:** Verify prompt intent, explicit/implicit constraints, and applicable rubric criteria.
- **During Evaluation:** Fact-check verifiable claims independently; score strictly against rubric evidence rather than surface fluency.
- **Post-Evaluation:** Audit ratings for consistency, clear justification, and formatting completeness before submission.
