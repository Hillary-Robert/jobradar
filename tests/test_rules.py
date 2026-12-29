from datetime import date

import pytest

from jobradar.models import JobAd, Profile
from jobradar.rules import Severity, find_issues

TODAY = date(2027, 1, 10)
PROFILE = Profile(languages=["English"], degree="bachelor", years_experience=1)


def issues_for(profile=PROFILE, **ad_fields):
    ad = JobAd(title="Trainee", company="Example Oy", **ad_fields)
    return find_issues(ad, profile, today=TODAY)


def test_good_match_has_no_issues():
    assert issues_for(min_degree="bachelor", min_years_experience=1, deadline=TODAY) == []


def test_required_language_depends_on_the_person():
    finnish = [{"language": "Finnish", "importance": "required"}]
    finnish_speaker = Profile(languages=["finnish", "English"])

    assert issues_for(languages=finnish)[0].severity is Severity.DEALBREAKER
    assert issues_for(profile=finnish_speaker, languages=finnish) == []


def test_nice_to_have_language_is_not_an_issue():
    assert issues_for(languages=[{"language": "Finnish", "importance": "nice_to_have"}]) == []


@pytest.mark.parametrize(
    "ad_fields, severity",
    [
        ({"min_degree": "master"}, Severity.DEALBREAKER),
        ({"min_years_experience": 2}, Severity.WARNING),
        ({"min_years_experience": 5}, Severity.DEALBREAKER),
        ({"deadline": "2027-01-09"}, Severity.DEALBREAKER),
    ],
)
def test_other_rules(ad_fields, severity):
    issues = issues_for(**ad_fields)
    assert [issue.severity for issue in issues] == [severity]