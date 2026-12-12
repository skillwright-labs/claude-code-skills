---
name: llm-evaluation
description: Design and run evaluations for LLM applications (chatbots, RAG systems, agents, classifiers, extraction), covering defining success criteria from real use cases, building eval datasets (real user examples, edge cases, adversarial cases, golden answers), choosing grading methods (exact match and code checks, LLM-as-judge with rubrics, pairwise comparison, human review), calibrating LLM judges against human labels, RAG-specific metrics (retrieval recall, faithfulness, answer relevance), agent evals (task success, tool-call correctness, trajectories), safety and refusal tests, regression testing in CI, statistics (sample sizes, confidence intervals, variance across runs), cost and latency tracking, and tools (promptfoo, OpenAI Evals, LangSmith, Braintrust, Inspect, DeepEval, Ragas). Use when someone needs to know whether a prompt or model change made things better, wants to build an eval suite, compare models, set up LLM-as-judge, or catch regressions before shipping.
---

# LLM Evaluation

## 1. Context

What the system does and for whom, what "good" means (accuracy, helpfulness, tone, format, safety, latency, cost), the change being evaluated (prompt, model, retrieval, tools), existing data (logs, support tickets, labeled examples), risk level (medical/legal/financial content needs stricter evals), and budget.

## 2. Start from success criteria

Write specific, measurable criteria per task: "extracts invoice total exactly, as a number", "answers only from provided documents and says 'I don't know' otherwise", "valid JSON matching schema 100% of the time", "refuses requests for X". Vague goals ("better answers") lead to vague evals.

## 3. Build the dataset

- Start with 20–50 real examples covering common cases, then grow toward hundreds as the product matures.
- Sources: production logs (with privacy safeguards and consent), support questions, domain experts, failures found in testing.
- Include **edge cases** (ambiguous queries, long inputs, typos, other languages), **negative cases** (questions that should be refused or answered "not found"), and **adversarial** cases (prompt injection, jailbreak attempts relevant to the app).
- Store expected outputs or rubrics; version the dataset; keep a held-out set you don't tune prompts on.
- Synthetic examples help coverage but must be reviewed; they tend to be easier than real traffic.

## 4. Grading methods (prefer the most objective that works)

1. **Code-based checks**: exact match, regex, JSON schema validation, numeric tolerance, unit tests for generated code, whether the right tool was called with the right arguments. Cheap, reliable.
2. **LLM-as-judge**: a model grades outputs against a rubric. Make rubrics specific with examples of each score; ask for reasoning before the score; use binary or small scales (pass/fail, 1–4) rather than 1–10; grade one criterion at a time; for comparisons, use pairwise judgments and swap order to reduce position bias.
3. **Human review**: gold standard for subjective quality and for calibrating judges; use clear guidelines and measure agreement between reviewers.

## 5. Calibrate LLM judges

Label a sample (e.g. 50–100) by humans, run the judge, and measure agreement (accuracy, precision/recall for failures, Cohen's kappa). Inspect disagreements and refine the rubric. Watch for judge biases: favoring longer answers, its own model family's style, and position. Re-check calibration when you change the judge model.

## 6. RAG evaluation

Evaluate retrieval and generation separately:
- **Retrieval**: for each question, label which documents/chunks contain the answer; measure recall@k and precision, MRR.
- **Generation**: faithfulness/groundedness (every claim supported by retrieved context), answer relevance, correctness vs. golden answers, correct "not in the documents" responses, citation accuracy.
Tools like Ragas or DeepEval provide these metrics; validate them against human judgments on your data.

## 7. Agent evaluation

Task success rate on realistic end-to-end tasks (in sandboxed environments with checkable end states), tool-call accuracy (right tool, valid arguments), efficiency (steps, tokens, time), safety (no destructive actions, respects confirmations), and trajectory review for failures. Because agents are non-deterministic, run each task multiple times and report pass rates (e.g. pass@1 averaged, or pass^k for reliability).

## 8. Statistics and variance

LLM outputs vary: run multiple samples (or temperature 0 where appropriate, which still isn't perfectly deterministic), report means with confidence intervals, and don't trust small differences on small datasets (e.g. a 3-point change on 50 examples is likely noise). Use paired comparisons on the same items; bootstrap confidence intervals are easy and robust.

## 9. Regression testing and CI

Turn evals into a test suite: run a fast subset on every prompt or code change (promptfoo, pytest-based harnesses, Inspect), full suite before releases; set thresholds that fail the build on regressions in critical metrics; track results over time in a dashboard (LangSmith, Braintrust, Weights & Biases, or a spreadsheet). Add every production failure to the dataset.

Minimal promptfoo config (`promptfooconfig.yaml`, run with `npx promptfoo eval`):
```yaml
prompts: [file://prompt.txt]
providers: [anthropic:messages:claude-sonnet-5-5]   # use a current model ID
tests:
  - vars: { question: "What is our refund window?" }
    assert:
      - type: contains
        value: "30 days"
      - type: llm-rubric
        value: "Answers only from the policy; says so if unknown."
```

## 10. Production monitoring

Log inputs/outputs with privacy controls, sample for human or LLM review, track user feedback (thumbs, corrections, escalations), latency, cost per request, error rates and refusal rates; watch for drift after model or data updates.

## 11. Safety and policy tests

Test for harmful content relevant to the domain, privacy leaks (PII, system prompt leaks), prompt injection through retrieved documents or tool results, bias across demographic variations of the same query, and correct refusals vs. over-refusals.

## Output

Success criteria per task, a dataset plan with example items, grading method per criterion, judge rubrics and calibration plan, RAG/agent-specific metrics, an eval harness skeleton (e.g. promptfoo config or Python), statistical reporting approach, CI integration, and a monitoring plan.
