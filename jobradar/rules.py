from datetime import date
from enum import Enum

from pydantic import BaseModel

from jobradar.models import Degree, Importance, JobAd, Profile

DEGREE_RANK = {Degree.NOT_MENTIONED: 0, Degree.BACHELOR: 1, Degree.MASTER: 2}
SMALL_EXPERIENCE_GAP = 1  # years


class Severity(str, Enum):
    WARNING = "warning"
    DEALBREAKER = "dealbreaker"


class Issue(BaseModel):
    severity: Severity
    message: str


def find_issues(ad: JobAd, profile: Profile, today: date | None = None) -> list[Issue]:
    today = today or date.today()
    issues = []

    spoken = {language.casefold() for language in profile.languages}
    for wanted in ad.languages:
        if wanted.importance is Importance.REQUIRED and wanted.language.casefold() not in spoken:
            issues.append(Issue(severity=Severity.DEALBREAKER, message=f"{wanted.language} is required"))

    if DEGREE_RANK[profile.degree] < DEGREE_RANK[ad.min_degree]:
        issues.append(Issue(severity=Severity.DEALBREAKER, message=f"Needs a {ad.min_degree.value}'s degree"))

    gap = ad.min_years_experience - profile.years_experience
    if gap > 0:
        severity = Severity.WARNING if gap <= SMALL_EXPERIENCE_GAP else Severity.DEALBREAKER
        message = f"Asks for {ad.min_years_experience} years of experience, you have {profile.years_experience:g}"
        issues.append(Issue(severity=severity, message=message))

    if ad.deadline and ad.deadline < today:
        issues.append(Issue(severity=Severity.DEALBREAKER, message=f"Closed on {ad.deadline}"))

    return issues