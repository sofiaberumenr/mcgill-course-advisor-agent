# case_03_overload_approval

Type: edge

## Prompt

I want to take MGCR 211, MGSC 372, MGSC 401, COMP 250, COMP 273, and ECON 209 next term. Can I enroll?

## Structured Output

```json
{
  "summary": "The proposed plan includes one course with a missing prerequisite and exceeds the normal credit limit, which requires advisor approval. There is also a medium risk due to a heavy quantitative workload.",
  "recommendations": [
    {
      "course_code": "MGCR 211",
      "decision": "avoid",
      "reason": "Already completed this course.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "MGSC 372",
      "decision": "recommend",
      "reason": "Prerequisites are satisfied and fits well in the plan.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "MGSC 401",
      "decision": "consider",
      "reason": "Prerequisites are satisfied; high workload, so balance with lighter courses.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "COMP 250",
      "decision": "recommend",
      "reason": "Prerequisites are satisfied and it is needed for COMP 273.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "COMP 273",
      "decision": "avoid",
      "reason": "Missing prerequisite COMP 250.",
      "missing_prerequisites": [
        "COMP 250"
      ],
      "risk_level": "high"
    },
    {
      "course_code": "ECON 209",
      "decision": "avoid",
      "reason": "Already completed this course.",
      "missing_prerequisites": [],
      "risk_level": "low"
    }
  ],
  "total_credits": 18,
  "risks": [
    "COMP 273 is missing prerequisite(s): COMP 250.",
    "18 credits exceeds the normal 15-credit limit.",
    "Three or more high-workload courses are proposed: MGSC 401, COMP 250, COMP 273."
  ],
  "requires_advisor_approval": true,
  "approval_reason": "COMP 273 is missing prerequisite(s): COMP 250.; 18 credits exceeds the normal 15-credit limit.",
  "next_steps": [
    "Remove COMP 273 or complete COMP 250 first before enrolling in COMP 273.",
    "Consider reducing total credits to 15 or fewer to avoid overload.",
    "Balance the workload by possibly replacing MGSC 401 or COMP 250 with lighter courses.",
    "Consult an official McGill advisor for approval due to missing prerequisites and credit overload."
  ]
}
```

## Eval Result

Passed: True
