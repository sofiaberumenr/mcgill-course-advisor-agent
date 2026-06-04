# case_02_missing_prerequisite

Type: edge

## Prompt

Can I take COMP 273 next term if I have only completed COMP 202?

## Structured Output

```json
{
  "summary": "The prerequisite for COMP 273 is COMP 250, which you have not completed yet. Since you only completed COMP 202, you do not meet the prerequisite requirements for COMP 273.",
  "recommendations": [
    {
      "course_code": "COMP 273",
      "decision": "avoid",
      "reason": "Missing prerequisite COMP 250.",
      "missing_prerequisites": [
        "COMP 250"
      ],
      "risk_level": "high"
    }
  ],
  "total_credits": 0,
  "risks": [
    "missing prerequisite for COMP 273"
  ],
  "requires_advisor_approval": true,
  "approval_reason": "Missing prerequisite COMP 250 for COMP 273 requires advisor approval.",
  "next_steps": [
    "Consider completing COMP 250 before enrolling in COMP 273.",
    "Consult an advisor for alternative course options or exceptions."
  ]
}
```

## Eval Result

Passed: True
