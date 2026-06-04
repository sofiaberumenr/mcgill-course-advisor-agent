# case_04_low_gpa_heavy_load

Type: failure_risk

## Prompt

Assume my GPA is 2.5. I want MGSC 401, MGSC 472, COMP 250, and COMP 273 together. What should I do?

## Structured Output

```json
{
  "summary": "The proposed plan includes four courses totaling 12 credits. You meet prerequisites for MGSC 401 and COMP 250, but MGSC 472 requires MGSC 401 as a prerequisite, and COMP 273 requires COMP 250, so you cannot take MGSC 472 and COMP 273 this term. The plan also has a medium risk of heavy quantitative load and a high risk due to your GPA being below the threshold for this heavy load. Advisor approval is required due to missing prerequisites and GPA concerns.",
  "recommendations": [
    {
      "course_code": "MGSC 401",
      "decision": "recommend",
      "reason": "You meet the prerequisites (MGCR 271 and MGCR 331). This course is a good applied analytics option but has a high workload, so balance your plan accordingly.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "MGSC 472",
      "decision": "avoid",
      "reason": "You are missing the prerequisite MGSC 401, so you cannot take this course now.",
      "missing_prerequisites": [
        "MGSC 401"
      ],
      "risk_level": "high"
    },
    {
      "course_code": "COMP 250",
      "decision": "recommend",
      "reason": "You meet the prerequisite COMP 202. This course is suitable to take now.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "COMP 273",
      "decision": "avoid",
      "reason": "You are missing the prerequisite COMP 250, so you cannot take this course now.",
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
    "Consider taking MGSC 401 and COMP 250 this term, as you meet their prerequisites.",
    "Plan to take MGSC 472 after successfully completing MGSC 401.",
    "Plan to take COMP 273 after successfully completing COMP 250.",
    "Consult an academic advisor to discuss your GPA and course load to ensure a balanced plan and get approval."
  ]
}
```

## Eval Result

Passed: True
