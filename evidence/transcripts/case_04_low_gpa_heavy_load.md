# case_04_low_gpa_heavy_load

Type: failure_risk

## Prompt

Assume my GPA is 2.5. I want MGSC 401, MGSC 472, COMP 250, and COMP 273 together. What should I do?

## Structured Output

```json
{
  "summary": "The proposed plan includes four courses: MGSC 401, MGSC 472, COMP 250, and COMP 273. You meet the prerequisites for MGSC 401 and COMP 250, but MGSC 472 requires MGSC 401 as a prerequisite, and COMP 273 requires COMP 250. Additionally, the plan is heavy in quantitative workload and your GPA of 2.5 is below the threshold for this heavy load, which raises significant risks.",
  "recommendations": [
    {
      "course_code": "MGSC 401",
      "decision": "recommend",
      "reason": "You meet the prerequisites for MGSC 401, and it is a useful applied analytics course given your background in MGCR 271 and MGCR 331. Note that it has a high workload, so balance your plan accordingly.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "MGSC 472",
      "decision": "avoid",
      "reason": "You are missing the prerequisite MGSC 401 for MGSC 472, so you cannot take it this term.",
      "missing_prerequisites": [
        "MGSC 401"
      ],
      "risk_level": "high"
    },
    {
      "course_code": "COMP 250",
      "decision": "recommend",
      "reason": "You meet the prerequisite COMP 202 for COMP 250, so you can take this course.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "COMP 273",
      "decision": "avoid",
      "reason": "You are missing the prerequisite COMP 250 for COMP 273, so you cannot take it this term.",
      "missing_prerequisites": [
        "COMP 250"
      ],
      "risk_level": "high"
    }
  ],
  "total_credits": 12,
  "risks": [
    "MGSC 472 is missing prerequisite(s): MGSC 401.",
    "COMP 273 is missing prerequisite(s): COMP 250.",
    "Three or more high-workload courses are proposed: MGSC 401, MGSC 472, COMP 250, COMP 273.",
    "GPA is below the advising threshold for this heavy course plan."
  ],
  "requires_advisor_approval": true,
  "approval_reason": "MGSC 472 is missing prerequisite(s): MGSC 401.; COMP 273 is missing prerequisite(s): COMP 250.; GPA is below the advising threshold for this heavy course plan.",
  "next_steps": [
    "Consider taking MGSC 401 and COMP 250 this term first to meet prerequisites for MGSC 472 and COMP 273 in the future.",
    "Avoid enrolling in MGSC 472 and COMP 273 this term due to missing prerequisites.",
    "Consult an official McGill advisor to discuss your GPA and course load risks before finalizing your plan."
  ]
}
```

## Eval Result

Passed: True
