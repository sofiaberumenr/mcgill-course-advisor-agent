# case_05_ambiguous_data_course

Type: normal

## Prompt

I want one useful data course next term but not something too math-heavy. What would you suggest from the catalog?

## Structured Output

```json
{
  "summary": "For a useful data course that is not too math-heavy, I recommend MGSC 401 Data Analytics for Management. It focuses on applied analytics and decision support, fitting your preference. You have the prerequisites completed for this course. MGSC 401 has a high workload, so balance your schedule accordingly. An alternative is MGSC 472 Advanced Business Analytics, but you need to complete MGSC 401 first.",
  "recommendations": [
    {
      "course_code": "MGSC 401",
      "decision": "recommend",
      "reason": "Applied analytics course with completed prerequisites and moderate math intensity, suitable for your preference.",
      "missing_prerequisites": [],
      "risk_level": "low"
    },
    {
      "course_code": "MGSC 472",
      "decision": "consider",
      "reason": "Advanced analytics course requiring MGSC 401 as a prerequisite, which you have not completed yet.",
      "missing_prerequisites": [
        "MGSC 401"
      ],
      "risk_level": "medium"
    }
  ],
  "total_credits": 3,
  "risks": [],
  "requires_advisor_approval": false,
  "approval_reason": null,
  "next_steps": [
    "Enroll in MGSC 401 for a practical data analytics course with manageable math.",
    "Consider MGSC 472 in a future term after completing MGSC 401.",
    "Balance your course load to accommodate the high workload of MGSC 401."
  ]
}
```

## Eval Result

Passed: True
