# Trace Notes

The OpenAI Agents SDK records traces for agent runs when tracing is enabled in the runtime environment. For this assignment, the evidence packet is organized around reproducible run transcripts and eval logs:

- `evidence/transcripts/*.md` contains prompt-by-prompt structured outputs.
- `evidence/logs/eval_results.json` contains pass/fail results for the six eval cases.

Suggested trace review checklist:

1. Confirm the agent invokes `check_prerequisites` for proposed course lists.
2. Confirm the agent invokes `flag_policy_risk` for course-load or approval questions.
3. Confirm `AdvisorApprovalRequiredGuardrail` is present in traces.
4. Confirm final outputs are instances of `AdvisingRecommendation`.

If dashboard traces are available, paste trace IDs or screenshots into this folder before submission.
