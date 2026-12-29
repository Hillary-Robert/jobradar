from datetime import date
from enum import Enum

from pydantic import BaseModel, Field


class Importance(str, Enum):
    NICE_TO_HAVE = "nice_to_have"
    REQUIRED = "required"


class LanguageRequirement(BaseModel):
    language: str
    importance: Importance


class Degree(str, Enum):
    NOT_MENTIONED = "not_mentioned"
    BACHELOR = "bachelor"
    MASTER = "master"


class JobAd(BaseModel):
    title: str
    company: str
    location: str | None = None
    languages: list[LanguageRequirement] = Field(default_factory=list)
    min_degree: Degree = Degree.NOT_MENTIONED
    min_years_experience: int = Field(default=0, ge=0)
    skills: list[str] = Field(default_factory=list)
    deadline: date | None = None
