#!/usr/bin/env python3
"""Tiny helper to record a structured LLM response evaluation.

This script does not call an LLM. It demonstrates a simple, transparent
review record that can be adapted for annotation practice.
"""

from dataclasses import dataclass, asdict
import json


@dataclass
class Evaluation:
    task_id: str
    accuracy: str
    relevance: str
    instruction_following: str
    clarity: str
    verdict: str
    reviewer_note: str


sample = Evaluation(
    task_id="demo-001",
    accuracy="fail",
    relevance="pass",
    instruction_following="pass",
    clarity="pass",
    verdict="fail",
    reviewer_note="The answer is clear but gives an incorrect factual answer.",
)

print(json.dumps(asdict(sample), indent=2, ensure_ascii=False))
