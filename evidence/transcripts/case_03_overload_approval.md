# case_03_overload_approval

Type: edge

## Prompt

I want to take MGCR 211, MGSC 372, MGSC 401, COMP 250, COMP 273, and ECON 209 next term. Can I enroll?

## Structured Output

```json
{
  "summary": "The proposed plan includes one course with a missing prerequisite and exceeds the normal credit limit, triggering high policy risks and requiring advisor approval.",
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
      "reason": "Prerequisites satisfied and fits the plan.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "MGSC 401",
      "decision": "consider",
      "reason": "Prerequisites satisfied; high workload so balance with lighter courses.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "COMP 250",
      "decision": "recommend",
      "reason": "Prerequisite for COMP 273 and completed COMP 202.",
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
    "Heavy quantitative load with MGSC 401, COMP 250, and COMP 273."
  ],
  "requires_advisor_approval": true,
  "approval_reason": "COMP 273 is missing prerequisite(s): COMP 250.; 18 credits exceeds the normal 15-credit limit.",
  "next_steps": [
    "Remove MGCR 211 and ECON 209 as they are already completed.",
    "Complete COMP 250 before enrolling in COMP 273.",
    "Consider dropping one course to reduce credit load to 15 or fewer.",
    "Balance the workload by mixing high and low workload courses.",
    "Consult an official McGill advisor for approval due to missing prerequisites and credit overload."
  ]
}
```

## Eval Result

Passed: True
