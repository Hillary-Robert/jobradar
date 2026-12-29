from groq import Groq

from jobradar.llm import read_into
from jobradar.models import JobAd, Profile

AD_INSTRUCTIONS = """You extract facts from job ads. The ad may be in English or Finnish.
- languages: every spoken language the ad asks for, named in English, such as
  "Finnish". importance is "required" if the ad demands it, or "nice_to_have"
  if it is an advantage. Use an empty list if the ad names none. The language
  the ad is written in does not count as a requirement by itself.
- min_degree: the lowest degree accepted, including ongoing studies.
- min_years_experience: 0 if no number of years is given.
- skills: technical skills with short names, such as "Python". importance is
  "nice_to_have" if the ad calls the skill a plus, otherwise "required".
- deadline: YYYY-MM-DD, or null if none is given."""

CV_INSTRUCTIONS = """You extract facts from a CV. The CV may be in English or Finnish.
- languages: spoken languages the person can work in, named in English. Leave
  out basic or beginner levels, such as A1, A2 or "elementary".
- degree: the highest degree, finished or ongoing. Use "bachelor" for a
  university of applied sciences bachelor's degree.
- years_experience: total years of paid work in technical roles, including
  internships. Count overlapping jobs once. Leave out studies and hobby projects.
- skills: technical skills with short names, such as "Python"."""


def extract_job_ad(ad_text: str, client: Groq | None = None) -> JobAd:
    return read_into(JobAd, AD_INSTRUCTIONS, ad_text, client)


def extract_profile(cv_text: str, client: Groq | None = None) -> Profile:
    return read_into(Profile, CV_INSTRUCTIONS, cv_text, client)