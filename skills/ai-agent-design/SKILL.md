---
name: ai-agent-design
description: Design and build reliable LLM agents and agentic workflows, covering when to use a simple prompt, a fixed workflow (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) or an autonomous agent, the agent loop (model, tools, observations, stopping conditions), tool design and documentation, context management (what goes in the prompt, memory, summarization, retrieval), planning and reflection, multi-agent setups and when they help, human-in-the-loop checkpoints and permissions for risky actions, sandboxing, guardrails against prompt injection, error handling and retries, cost and latency budgets, evaluation and observability, and frameworks vs. building directly on an API (Claude Agent SDK, LangGraph, OpenAI Agents SDK, CrewAI). Use when someone is designing an AI agent, choosing an architecture, making an agent more reliable, adding tools, or debugging an agent that loops, hallucinates tool calls or takes unsafe actions.
---

# AI Agent Design

## 1. Context

The task (who uses it, inputs, desired output, how success is judged), how predictable the steps are, what tools/systems it must touch, which actions are risky or irreversible, latency and cost limits, the model(s) available, and current failure examples.

## 2. Pick the simplest thing that works

1. **Single prompt** (maybe with retrieval): if one call can do it, stop here.
2. **Workflows** (predefined code paths, LLM at fixed steps): more predictable, easier to test.
   - Prompt chaining: step A → check → step B.
   - Routing: classify input, send to specialized prompts/models.
   - Parallelization: independent subtasks or multiple votes, then aggregate.
   - Orchestrator-workers: a model splits work dynamically and delegates.
   - Evaluator-optimizer: generate → critique → revise loop with clear criteria.
3. **Agent** (the model decides its own steps in a loop with tools): for open-ended tasks where steps can't be predicted (coding, research, operations). More capable, but costlier, slower and harder to make reliable.

## 3. The agent loop

```
messages = [system prompt, user task]
loop until done or budget exceeded:
    response = model(messages, tools)
    if response has tool calls:
        run each tool (with validation, permissions, timeouts)
        append results (concise; errors explained) to messages
    else:
        return final answer
```
Define explicit stopping conditions: task complete, max steps/turns, max tokens/cost, time limit, or a human checkpoint.

## 4. Tools are the interface: design them carefully

- Few, well-scoped tools with clear names and thorough descriptions (when to use, inputs with examples, outputs, limits); treat descriptions as prompt engineering.
- Strict input schemas; validate server-side.
- Concise, relevant outputs (paginate, summarize, return IDs); error messages that tell the model how to recover.
- Prefer formats models handle well (plain text, simple JSON), and absolute rather than relative identifiers.
- Test tools by watching transcripts of the model using them; fix the descriptions where it misuses them.

## 5. Context management

The context window is the agent's working memory: keep the system prompt focused (role, goals, constraints, tool-use guidance, output format), load documents on demand via tools/retrieval instead of stuffing everything in, summarize or trim old tool outputs in long runs, keep durable notes/memory files for multi-session work, and give subagents only what they need. Watch for degraded performance as context grows.

## 6. Planning, reflection and verification

Ask the model to plan before acting on complex tasks, check work against explicit criteria (tests, linters, schema validation, a second model as reviewer), and re-plan after failures. Verification by tools (tests passing, a query returning expected rows) beats self-assessment.

## 7. Multi-agent systems

Use multiple agents when work is genuinely parallel (broad research), when separate context windows help (each subagent explores and returns a summary), or when specialization with distinct tools matters. Costs: more tokens, coordination failures, lost detail in handoffs. Write clear briefs for subagents (goal, scope, output format, what not to do) and verify their results.

## 8. Safety and control

- **Permissions**: classify actions (read-only, reversible writes, irreversible/external: payments, emails, deletions, deployments); require human approval for the risky tiers.
- **Sandboxing**: run code and shell tools in containers/VMs with limited network and file access; least-privilege credentials scoped per task.
- **Prompt injection**: content from web pages, emails, documents and tool results may contain instructions; treat it as data, separate it clearly in the prompt, don't let it trigger privileged actions without confirmation, and limit exfiltration paths (e.g. no arbitrary outbound requests with secrets).
- **Audit logs** of every action; easy rollback where possible.

## 9. Reliability

Retries with backoff for transient tool errors; idempotent tools (safe to retry); timeouts; detection of loops (same call repeated) with a nudge or stop; fallbacks to a human; structured outputs validated with schemas; deterministic code for anything that doesn't need judgment.

## 10. Cost and latency

Route simple steps to smaller/faster models, cache stable prompt prefixes (prompt caching), parallelize independent tool calls, cap steps and tokens, and stream progress to users. Measure cost per successful task, not per call.

## 11. Evaluation and observability

Build a task suite with checkable end states and run each task multiple times (agents are non-deterministic); track success rate, steps, cost, time, and failure categories; trace every run (inputs, tool calls, outputs) with a tracing tool (LangSmith, Langfuse, Braintrust, OpenTelemetry-based) and read transcripts regularly: most improvements come from reading failures.

## 12. Frameworks

Building directly on a model API with your own loop is often simplest and most transparent. Frameworks help with state, persistence, human-in-the-loop and tracing: Claude Agent SDK (the harness behind Claude Code, with tools, permissions, subagents), LangGraph (graph-based state machines), OpenAI Agents SDK, CrewAI, and others. Choose based on control needs and team familiarity; avoid abstractions that hide the prompts and tool calls you need to debug.

## Output

An architecture recommendation (prompt, workflow pattern or agent) with reasons, a loop and stopping design, tool specifications, context strategy, permission tiers and safety controls, reliability measures, cost/latency budget, an evaluation plan, and debugging steps for observed failures.
