from __future__ import annotations

from mcgill_advisor.schemas import Course, StudentProfile


COURSE_CATALOG: dict[str, Course] = {
    "MGCR 211": Course(
        code="MGCR 211",
        title="Introduction to Financial Accounting",
        credits=3,
        area="management core",
        level=200,
        description="Accounting concepts for management decisions.",
        tags=["accounting", "core", "business"],
        workload="medium",
    ),
    "MGCR 271": Course(
        code="MGCR 271",
        title="Business Statistics",
        credits=3,
        area="management core",
        level=200,
        description="Statistical reasoning, regression, and data summaries for managers.",
        tags=["statistics", "quantitative", "analytics", "core"],
        workload="medium",
    ),
    "MGCR 331": Course(
        code="MGCR 331",
        title="Information Systems",
        credits=3,
        area="management core",
        level=300,
        description="Information systems, digital transformation, and analytics platforms.",
        tags=["information systems", "analytics", "technology", "core"],
        workload="medium",
    ),
    "MGSC 372": Course(
        code="MGSC 372",
        title="Operations Management",
        credits=3,
        area="management science",
        level=300,
        description="Process analysis, capacity, quality, and operations decisions.",
        tags=["operations", "quantitative", "core"],
        workload="medium",
    ),
    "MGSC 401": Course(
        code="MGSC 401",
        title="Data Analytics for Management",
        credits=3,
        area="business analytics",
        level=400,
        description="Applied analytics, dashboards, and decision support for managers.",
        tags=["analytics", "data", "python", "management"],
        workload="high",
    ),
    "MGSC 472": Course(
        code="MGSC 472",
        title="Advanced Business Analytics",
        credits=3,
        area="business analytics",
        level=400,
        description="Predictive modeling and optimization for business decisions.",
        tags=["analytics", "machine learning", "optimization", "quantitative"],
        workload="high",
    ),
    "COMP 202": Course(
        code="COMP 202",
        title="Foundations of Programming",
        credits=3,
        area="computer science",
        level=200,
        description="Programming fundamentals for students outside computer science.",
        tags=["programming", "python", "technology"],
        workload="medium",
    ),
    "COMP 250": Course(
        code="COMP 250",
        title="Introduction to Computer Science",
        credits=3,
        area="computer science",
        level=200,
        description="Algorithms, data structures, and core computer science concepts.",
        tags=["programming", "algorithms", "quantitative"],
        workload="high",
    ),
    "COMP 273": Course(
        code="COMP 273",
        title="Introduction to Computer Systems",
        credits=3,
        area="computer science",
        level=200,
        description="Computer architecture, systems, and low-level representation.",
        tags=["systems", "computer science", "quantitative"],
        workload="high",
    ),
    "ECON 209": Course(
        code="ECON 209",
        title="Macroeconomic Analysis and Applications",
        credits=3,
        area="economics",
        level=200,
        description="Macroeconomic models and policy applications.",
        tags=["economics", "policy", "core"],
        workload="medium",
    ),
}


PREREQUISITES: dict[str, list[str]] = {
    "MGCR 331": ["MGCR 271"],
    "MGSC 372": ["MGCR 271"],
    "MGSC 401": ["MGCR 271", "MGCR 331"],
    "MGSC 472": ["MGSC 401"],
    "COMP 250": ["COMP 202"],
    "COMP 273": ["COMP 250"],
}


STUDENT_PROFILE = StudentProfile(
    student_id="demo-student",
    program="BCom",
    concentration="Business Analytics",
    completed_courses=["MGCR 211", "MGCR 271", "MGCR 331", "COMP 202", "ECON 209"],
    credits_completed=54,
    gpa=3.1,
    interests=["analytics", "technology", "consulting"],
    constraints=["prefers balanced quantitative load", "needs full-time status"],
)


POLICY_RULES = {
    "normal_full_time_minimum": 12,
    "max_normal_credits": 15,
    "low_gpa_threshold": 2.7,
    "heavy_load_course_count": 3,
}
