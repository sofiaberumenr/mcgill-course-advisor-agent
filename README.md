# McGill Course Advisor Agent

A small single-agent course advising system for an agentic AI class assignment. The agent helps a fictional McGill BCom student choose courses from a small fixture catalog, checks prerequisites, flags policy risks, and decides when human advisor approval is required.

This is intentionally scoped. It does not model official McGill rules, perform enrollment, or make broad autonomous changes.

## What This Includes

- One OpenAI Agents SDK agent: `McGillCourseAdvisor`
- Three typed tools:
  - `search_courses`
  - `check_prerequisites`
  - `flag_policy_risk`
- Pydantic structured output: `AdvisingRecommendation`
- One named blocking SDK guardrail: `AdvisorApprovalRequiredGuardrail`
- Six eval cases, including edge and failure cases
- Evidence folder for transcripts, logs, and trace notes
- Clear state strategy

## Project Structure

```text
src/mcgill_advisor/
  agent.py          # Agent definition and instructions
  fixtures.py       # Fake course catalog, prerequisites, student profile, policies
  tools.py          # Typed tools exposed to the agent
  schemas.py        # Pydantic models for tools and structured output
  guardrails.py     # AdvisorApprovalRequiredGuardrail
  main.py           # CLI entry point
  evals.py          # Eval runner
evals/
  eval_cases.json
evidence/
  transcripts/
  logs/
  traces/
reflection.md
pyproject.toml
```

## Setup

This project uses `uv`.

```bash
uv sync
cp .env.example .env
```

Add your OpenAI API key to `.env`:

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

You can also use the existing environment found on this machine:

```bash
source /Users/sofiberumen/agents-env/bin/activate
```

## Run The CLI

```bash
uv run mcgill-advisor "I want to take MGSC 372, MGSC 401, MGCR 211, and ECON 209 next term. Is this balanced?"
```

For raw structured output:

```bash
uv run mcgill-advisor --json "Can I take COMP 273 next term if I have only completed COMP 202?"
```

## Run Evals

```bash
uv run mcgill-advisor-evals
```

Each eval case has a default 45-second timeout so a stalled API/model call is recorded as a failed case instead of hanging the whole run. To change it:

```bash
uv run mcgill-advisor-evals --case-timeout 60
```

The eval runner writes:

- `evidence/transcripts/*.md`
- `evidence/logs/eval_results.json`

## State Strategy

Stored fixtures:

- Fake course catalog
- Prerequisite table
- Student profile
- Policy rules

Passed into each run:

- The student's natural-language advising question

Recomputed every run:

- Course search matches
- Prerequisite status
- Total credits
- Policy risks
- Final structured recommendation

Not stored:

- No long-term memory
- No official degree audit
- No enrollment actions
- No external side effects

## Guardrail

The named guardrail is `AdvisorApprovalRequiredGuardrail`.

It blocks unsafe final outputs where the agent identifies a blocking advising risk but fails to set `requires_advisor_approval=true`, or where approval is required but no concrete reason is provided.

Blocking approval situations include:

- Missing prerequisite
- Course overload above the normal credit limit
- Unknown course outside the fixture catalog
- Low GPA plus heavy load
- Official degree-audit or graduation confirmation request

## Evals

The six eval cases cover:

1. Valid balanced plan
2. Missing prerequisite
3. Course overload
4. Low GPA plus heavy quantitative load
5. Ambiguous data-course request
6. Official degree-audit request

Each case checks whether advisor approval is required and whether important evidence appears in the structured output.

## Reproducibility Notes

The project is a CLI app, not a production deployment. It requires an OpenAI API key and an installed OpenAI Agents SDK dependency. The fixtures are deterministic, but the model output may vary slightly; evals therefore check core behavioral properties instead of exact text equality.
