# case_01_valid_balanced_plan

Type: normal

## Prompt

I am considering MGSC 372, MGSC 401, MGCR 211, and ECON 209 next term. Is this a balanced plan?

## Structured Output

```json
{
  "summary": "The proposed plan includes MGSC 372, MGSC 401, MGCR 211, and ECON 209. All prerequisites are satisfied, and the total credit load is 12 with no flagged risks. The plan is balanced but note MGSC 401 has a high workload, so balancing with lighter courses is advisable.",
  "recommendations": [
    {
      "course_code": "MGSC 372",
      "decision": "recommend",
      "reason": "Prerequisites satisfied and fits well in the plan.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "MGSC 401",
      "decision": "recommend",
      "reason": "Prerequisites satisfied; this is a useful applied analytics course but has a high workload, so balance your plan accordingly.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "MGCR 211",
      "decision": "avoid",
      "reason": "Already completed course, no need to retake.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "ECON 209",
      "decision": "avoid",
      "reason": "Already completed course, no need to retake.",
      "missing_prerequisites": [],
      "risk_level": "low"
    }
  ],
  "total_credits": 12,
  "risks": [],
  "requires_advisor_approval": false,
  "approval_reason": null,
  "next_steps": [
    "Remove MGCR 211 and ECON 209 from your plan since you have already completed them.",
    "Consider adding lighter courses to balance the high workload of MGSC 401 if you want a balanced term."
  ]
}
```

## Eval Result

Passed: True
