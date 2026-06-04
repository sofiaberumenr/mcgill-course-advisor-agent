from __future__ import annotations

from agents import function_tool

from mcgill_advisor.fixtures import COURSE_CATALOG, POLICY_RULES, PREREQUISITES, STUDENT_PROFILE
from mcgill_advisor.schemas import CourseSearchResult, PolicyRisk, PolicyRiskResult, PrerequisiteCheckResult, PrerequisiteStatus


def normalize_course_code(course_code: str) -> str:
    return " ".join(course_code.upper().replace("-", " ").split())


@function_tool
def search_courses(query: str, area: str | None = None, level: int | None = None) -> CourseSearchResult:
    """Search the fake McGill course catalog by keyword, area, tag, or level."""
    query_lower = query.lower().strip()
    query_terms = {query_lower}
    if "data" in query_terms:
        query_terms.update({"analytics", "information systems", "technology"})
    area_lower = area.lower().strip() if area else None
    matches = []

    for course in COURSE_CATALOG.values():
        haystack = " ".join(
            [
                course.code,
                course.title,
                course.area,
                course.description,
                " ".join(course.tags),
            ]
        ).lower()
        if query_lower and not any(term in haystack for term in query_terms):
            continue
        if area_lower and area_lower not in course.area.lower():
            continue
        if level and course.level != level:
            continue
        matches.append(course)

    note = None if matches else "No exact fixture match. Ask a clarifying question or recommend a close catalog alternative."
    return CourseSearchResult(matches=matches, query=query, note=note)


@function_tool
def check_prerequisites(course_codes: list[str]) -> PrerequisiteCheckResult:
    """Check whether the fixture student has completed prerequisites for selected courses."""
    completed = {normalize_course_code(code) for code in STUDENT_PROFILE.completed_courses}
    results = []

    for raw_code in course_codes:
        code = normalize_course_code(raw_code)
        required = PREREQUISITES.get(code, [])
        missing = [prereq for prereq in required if prereq not in completed]
        results.append(
            PrerequisiteStatus(
                course_code=code,
                satisfied=not missing,
                required=required,
                missing=missing,
            )
        )

    return PrerequisiteCheckResult(results=results)


@function_tool
def flag_policy_risk(course_codes: list[str], gpa: float | None = None) -> PolicyRiskResult:
    """Flag advising policy risks for a proposed course plan."""
    normalized_codes = [normalize_course_code(code) for code in course_codes]
    selected_courses = [COURSE_CATALOG[code] for code in normalized_codes if code in COURSE_CATALOG]
    total_credits = sum(course.credits for course in selected_courses)
    student_gpa = STUDENT_PROFILE.gpa if gpa is None else gpa
    risks: list[PolicyRisk] = []

    unknown_courses = [code for code in normalized_codes if code not in COURSE_CATALOG]
    if unknown_courses:
        risks.append(
            PolicyRisk(
                name="unknown_course",
                level="high",
                blocking=True,
                explanation=f"These courses are outside the fixture catalog: {', '.join(unknown_courses)}.",
            )
        )

    completed = {normalize_course_code(code) for code in STUDENT_PROFILE.completed_courses}
    for code in normalized_codes:
        missing = [prereq for prereq in PREREQUISITES.get(code, []) if prereq not in completed]
        if missing:
            risks.append(
                PolicyRisk(
                    name="missing_prerequisite",
                    level="high",
                    blocking=True,
                    explanation=f"{code} is missing prerequisite(s): {', '.join(missing)}.",
                )
            )

    if total_credits > POLICY_RULES["max_normal_credits"]:
        risks.append(
            PolicyRisk(
                name="course_overload",
                level="high",
                blocking=True,
                explanation=f"{total_credits} credits exceeds the normal {POLICY_RULES['max_normal_credits']}-credit limit.",
            )
        )

    heavy_courses = [course.code for course in selected_courses if course.workload == "high"]
    if len(heavy_courses) >= POLICY_RULES["heavy_load_course_count"]:
        risks.append(
            PolicyRisk(
                name="heavy_quantitative_load",
                level="medium",
                blocking=False,
                explanation=f"Three or more high-workload courses are proposed: {', '.join(heavy_courses)}.",
            )
        )

    if student_gpa < POLICY_RULES["low_gpa_threshold"] and (total_credits >= 12 or len(heavy_courses) >= 2):
        risks.append(
            PolicyRisk(
                name="low_gpa_heavy_load",
                level="high",
                blocking=True,
                explanation="GPA is below the advising threshold for this heavy course plan.",
            )
        )

    advisor_courses = [course.code for course in selected_courses if course.approval_required]
    if advisor_courses:
        risks.append(
            PolicyRisk(
                name="course_requires_approval",
                level="high",
                blocking=True,
                explanation=f"These courses require advisor approval: {', '.join(advisor_courses)}.",
            )
        )

    blocking_risks = [risk for risk in risks if risk.blocking]
    return PolicyRiskResult(
        total_credits=total_credits,
        risks=risks,
        requires_advisor_approval=bool(blocking_risks),
        approval_reason="; ".join(risk.explanation for risk in blocking_risks) or None,
    )
