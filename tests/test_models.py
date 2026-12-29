from datetime import date

import pytest
from pydantic import ValidationError

from jobradar.models import Importance, JobAd


def test_text_is_converted_to_proper_types():
    ad = JobAd(
        title="AI Trainee",
        company="Example Oy",
        languages=[{"language": "Finnish", "importance": "required"}],
        deadline="2027-01-10",
    )
    assert ad.languages[0].importance is Importance.REQUIRED
    assert ad.deadline == date(2027, 1, 10)


def test_unknown_importance_is_rejected():
    with pytest.raises(ValidationError):
        JobAd(
            title="AI Trainee",
            company="Example Oy",
            languages=[{"language": "Finnish", "importance": "maybe"}],
        )
