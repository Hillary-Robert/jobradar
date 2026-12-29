from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from jobradar.extract import extract_job_ad
from jobradar.models import Importance


def fake_client(reply: str):
    """Stands in for Groq, so tests are free and need no internet."""
    message = SimpleNamespace(content=reply)
    response = SimpleNamespace(choices=[SimpleNamespace(message=message)])
    completions = SimpleNamespace(create=lambda **kwargs: response)
    return SimpleNamespace(chat=SimpleNamespace(completions=completions))


def test_reply_becomes_a_job_ad():
    reply = """{
        "title": "Data Trainee",
        "company": "Example Oy",
        "languages": [{"language": "Finnish", "importance": "nice_to_have"}]
    }"""
    ad = extract_job_ad("some ad", client=fake_client(reply))
    assert ad.title == "Data Trainee"
    assert ad.languages[0].importance is Importance.NICE_TO_HAVE


def test_bad_reply_is_rejected():
    with pytest.raises(ValidationError):
        extract_job_ad("some ad", client=fake_client('{"title": "Data Trainee"}'))


def test_empty_ad_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        extract_job_ad("   ", client=fake_client("{}"))
