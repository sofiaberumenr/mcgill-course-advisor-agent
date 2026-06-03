# Reflection

## What I Built

I built a small single-agent course advising system for a fictional McGill BCom Business Analytics student. The system uses the OpenAI Agents SDK, three typed tools, Pydantic structured output, and a named blocking guardrail. The agent helps a student compare course options, check prerequisites, flag advising risks, and identify when human advisor approval is required.

The main design choice was to keep the world intentionally small. Instead of trying to model McGill, I created a fixture-based advising environment with about ten courses, a prerequisite table, one student profile, and a few policy rules. This made the agent's behavior easier to evaluate because the expected answer could be checked against a known source of truth.

## What Failed Or Was Risky

The biggest risk is false authority. A course advising agent can easily sound official even when it only has a tiny fake catalog. To reduce that risk, the instructions explicitly tell the agent not to claim official McGill degree-audit authority. The eval set also includes an official graduation-requirement request, which should trigger advisor approval instead of a confident answer.

Another risk is that the model might notice a serious issue but forget to mark `requires_advisor_approval` as true. That would be a dangerous failure because the prose might mention a risk while the structured output tells downstream code the plan is safe. I added `AdvisorApprovalRequiredGuardrail` to block that mismatch. The guardrail checks the structured output for blocking-risk evidence and trips if the approval flag or approval reason is missing.

Ambiguous requests were also tricky. If a student asks for "a data course but not too math-heavy," there is no single correct answer. The agent has to search the catalog, compare workload, and give a cautious recommendation. This is where a small fixture world helps: the agent can choose from known options instead of inventing courses.

## What Improved The System

Typed tools improved the system more than just adding prompt instructions. `search_courses` makes the catalog boundary explicit. `check_prerequisites` gives a deterministic answer for course eligibility. `flag_policy_risk` centralizes approval logic instead of asking the model to remember every policy rule from the prompt.

Structured output also improved usability. The final `AdvisingRecommendation` object separates summary, course-level decisions, risks, total credits, approval status, approval reason, and next steps. That means the output could be consumed by another script, displayed in a UI, or evaluated automatically.

The eval cases improved the design because they forced me to define what good behavior means. A normal valid plan should not require advisor approval. A missing prerequisite should require approval. A degree-audit request should be escalated. These tests made the agent less vague and more decision-oriented.

## What Is Still Risky

This system still depends on model behavior. The tools provide deterministic information, but the model decides when to call them and how to interpret the results. The eval runner checks key outcomes, but it does not prove that every possible student request is handled safely.

The fixture catalog is also deliberately incomplete. That is useful for the assignment, but it means the system should never be used for real advising. A production version would need official data, more robust policy modeling, authentication, advisor review workflows, privacy controls, and much stronger evaluation.

The current state strategy is simple and appropriate for the assignment: fixtures are stored, user questions are passed per run, risks are recomputed, and no long-term memory or enrollment side effects are allowed. For a real system, state would need more careful governance because student records are sensitive and policy interpretations can have academic consequences.

## Conclusion

The final system is intentionally small but real. It uses an agent where an agent is useful: interpreting a student question, deciding which tools to call, combining tool results, and producing a structured recommendation. The guardrail and eval cases keep the system focused on safe advising behavior rather than broad autonomous action.
