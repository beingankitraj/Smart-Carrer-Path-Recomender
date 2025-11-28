from pydantic import BaseModel
from typing import List, Optional

class Skill(BaseModel):
    name: str
    level: int  # 1-10

class StudentProfile(BaseModel):
    name: str
    gpa: float
    skills: List[str]
    interests: List[str]
    completed_courses: List[str]

class Course(BaseModel):
    id: str
    title: str
    provider: str
    difficulty: str
    skills_covered: List[str]
    url: str

class CareerPath(BaseModel):
    id: str
    title: str
    description: str
    required_skills: List[str]
    average_salary: str
    growth_outlook: str
    min_gpa: float

class RecommendationResponse(BaseModel):
    student_name: str
    recommended_careers: List[CareerPath]
    skill_gaps: List[str]
    recommended_courses: List[Course]
