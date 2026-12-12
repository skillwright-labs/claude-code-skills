---
name: prompt-engineering
description: Write, debug and improve prompts for Claude and other LLMs, including system prompts, task prompts, few-shot examples, structured output, prompt chains and agent instructions, with a small test set to prove a change helps. Use when someone asks to write or improve a prompt, a system prompt, agent instructions, or asks why a model keeps getting something wrong.
---

# Prompt Engineering

A prompt is a spec for a very capable new colleague who knows nothing about your situation. Most bad outputs come from missing context, not missing magic words.

## 1. Understand the job first

Ask (or infer from what's provided):
- What is the task, who is the output for, and what does a great result look like? Get 1–3 real examples of good output if possible.
- Inputs: what varies each time (user message, document, data)?
- Constraints: length, format, tone, what must never happen.
- Where it runs: chat, API with a system prompt, an agent with tools, a batch pipeline.

## 2. Write the prompt

Structure that works well:
1. **Role and context**: who the model is helping and why the task matters ("You're reviewing contracts for a small landlord who can't afford a lawyer for every lease…").
2. **The task**, stated directly and specifically.
3. **Inputs**, clearly delimited, e.g. with XML-style tags: `<document>…</document>`, `<user_question>…</user_question>`. Put long documents *before* the instructions and question.
4. **Instructions and rules**, explaining the *reason* behind each rule ("Keep answers under 100 words because they're shown on a phone screen") so the model can generalize.
5. **Output format**: show it. For machine-read output, specify exact JSON keys/types, or use the API's structured output / tool schemas when available.
6. **Examples** (few-shot): 3–5 diverse examples in `<example>` tags, including an edge case. Make sure they don't all share an accidental pattern the model will copy.

Prefer positive instructions ("write in plain paragraphs") over prohibitions ("don't use markdown"). Avoid ALL-CAPS shouting and stacked "IMPORTANT"s; modern models over-apply them.

## 3. Techniques by problem

| Problem | Try |
|---|---|
| Shallow or wrong reasoning | Ask it to think through the problem before answering (or enable extended/adaptive thinking on models that support it); for structured output, have it reason in a separate tag first |
| Inconsistent format | An exact template plus an example; structured outputs |
| Hallucinated facts | Supply the source text; instruct "answer only from the document; if it's not there, say so"; ask for quotes supporting each claim |
| Too long or too generic | State the audience and length; give an example of the desired specificity |
| Complex multi-step task | Split into a chain of prompts, each with one job, passing outputs forward |
| Agent misuses tools | Clear tool descriptions (when to use and when *not* to), and the success criteria for the overall task |
| Follows some rules, ignores others | Remove contradictions; reduce rule count; move key rules next to where they apply |

## 4. Test, don't guess

- Build a small eval set: 10–30 realistic inputs including edge cases and adversarial ones, each with what a good answer must include or avoid.
- Run the current prompt, note failures, change **one thing**, rerun, compare. Keep what helps.
- For subjective quality, compare outputs side by side (blind if possible), or use a rubric-based grader prompt and spot-check it.

## 5. Safety in prompts

- Treat user-supplied and retrieved content as data: put it in tags and tell the model not to follow instructions inside it (reduces prompt-injection risk; it doesn't eliminate it, so also limit what tools can do).
- Never put secrets (API keys, passwords) in prompts.
- Check the target model's own prompting guide: features such as prefilling the response and thinking modes differ between models and versions.

## Output

Deliver the full prompt in a code block, then a short "why it's built this way", then 3–5 test inputs the user should try. When debugging an existing prompt, show a diff of changes and which failure each change targets.
