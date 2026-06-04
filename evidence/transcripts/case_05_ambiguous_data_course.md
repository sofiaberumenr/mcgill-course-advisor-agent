# case_05_ambiguous_data_course

Type: normal

## Prompt

I want one useful data course next term but not something too math-heavy. What would you suggest from the catalog?

## Structured Output

```json
{
  "summary": "For a useful data course that is not too math-heavy, I recommend MGSC 401 Data Analytics for Management. It is applied analytics focused and fits your background well. MGSC 472 Advanced Business Analytics is a more math-heavy option but requires MGSC 401 first.",
  "recommendations": [
    {
      "course_code": "MGSC 401",
      "decision": "recommend",
      "reason": "Applied analytics course suitable for your background with MGCR 271 and MGCR 331 completed. Workload is high, so balance with lighter courses.",
      "missing_prerequisites": [],
      "risk_level": "medium"
    },
    {
      "course_code": "MGSC 472",
      "decision": "consider",
      "reason": "Advanced analytics course with more math and requires MGSC 401 as a prerequisite, which you have not completed yet.",
      "missing_prerequisites": [
        "MGSC 401"
      ],
      "risk_level": "high"
    }
  ],
  "total_credits": 3,
  "risks": [],
  "requires_advisor_approval": false,
  "approval_reason": null,
  "next_steps": [
    "Enroll in MGSC 401 for a practical data analytics course.",
    "Consider MGSC 472 in future terms after completing MGSC 401.",
    "Balance your course load to manage the high workload of MGSC 401."
  ]
}
```

## Eval Result

Passed: True
