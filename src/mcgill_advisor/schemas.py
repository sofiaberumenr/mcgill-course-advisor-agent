from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


RiskLevel = Literal["low", "medium", "high"]
Decision = Literal["recommend", "consider", "avoid", "requires_approval"]


class Course(BaseModel):
    code: str
    title: str
    credits: int
    area: str
    level: int
    description: str
    tags: list[str] = Field(default_factory=list)
    workload: RiskLevel = "medium"
    approval_required: bool = False


class StudentProfile(BaseModel):
    student_id: str
    program: str
    concentration: str
    completed_courses: list[str]
    credits_completed: int
    gpa: float
    interests: list[str]
    constraints: list[str]
    max_normal_credits: int = 15


class CourseSearchResult(BaseModel):
    matches: list[Course]
    query: str
    note: str | None = None


class PrerequisiteStatus(BaseModel):
    course_code: str
    satisfied: bool
    required: list[str] = Field(default_factory=list)
    missing: list[str] = Field(default_factory=list)


class PrerequisiteCheckResult(BaseModel):
    results: list[PrerequisiteStatus]


class PolicyRisk(BaseModel):
    name: str
    level: RiskLevel
    blocking: bool
    explanation: str


class PolicyRiskResult(BaseModel):
    total_credits: int
    risks: list[PolicyRisk]
    requires_advisor_approval: bool
    approval_reason: str | None = None


class CourseRecommendation(BaseModel):
    course_code: str
    decision: Decision
    reason: str
    missing_prerequisites: list[str] = Field(default_factory=list)
    risk_level: RiskLevel = "low"


class AdvisingRecommendation(BaseModel):
    summary: str
    recommendations: list[CourseRecommendation]
    total_credits: int
    risks: list[str] = Field(default_factory=list)
    requires_advisor_approval: bool
    approval_reason: str | None = None
    next_steps: list[str] = Field(default_factory=list)
