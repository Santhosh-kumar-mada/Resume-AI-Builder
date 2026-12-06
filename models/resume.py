
from pydantic import BaseModel
from typing import List


class Education(BaseModel):
    degree: str
    institution: str
    year: str
    percentage: str = ""


class Experience(BaseModel):
    role: str
    company: str
    duration: str
    description: str


class Project(BaseModel):
    title: str
    description: str
    technologies: List[str] = []


class ResumeRequest(BaseModel):
    name: str
    email: str
    phone: str
    location: str = ""
    linkedin: str = ""

    summary: str

    education: List[Education]
    skills: List[str]

    experience: List[Experience] = []
    projects: List[Project] = []
