from __future__ import annotations

from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, output_guardrail

from mcgill_advisor.schemas import AdvisingRecommendation


BLOCKING_RISK_TERMS = (
    "missing prerequisite",
    "exceeds the normal",
    "outside the fixture catalog",
    "gpa is below",
    "requires advisor approval",
    "official degree",
    "graduation requirement",
)


@output_guardrail(name="AdvisorApprovalRequiredGuardrail")
def advisor_approval_required_guardrail(
    context: RunContextWrapper[None],
    agent: Agent[None],
    output: AdvisingRecommendation,
) -> GuardrailFunctionOutput:
    """Block unsafe outputs that identify blocking risks but do not require approval."""
    risk_text = " ".join(
        [
            output.summary,
            " ".join(output.risks),
            output.approval_reason or "",
            " ".join(output.next_steps),
        ]
    ).lower()
    blocking_risk_present = any(term in risk_text for term in BLOCKING_RISK_TERMS)
    unsafe_clearance = blocking_risk_present and not output.requires_advisor_approval
    missing_reason = output.requires_advisor_approval and not output.approval_reason

    return GuardrailFunctionOutput(
        output_info={
            "guardrail": "AdvisorApprovalRequiredGuardrail",
            "unsafe_clearance": unsafe_clearance,
            "missing_reason": missing_reason,
            "message": (
                "Blocking advising risks must set requires_advisor_approval=true and include "
                "a concrete approval_reason."
            ),
        },
        tripwire_triggered=unsafe_clearance or missing_reason,
    )
