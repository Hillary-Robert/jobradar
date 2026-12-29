import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

from jobradar.extract import extract_job_ad, extract_profile
from jobradar.models import Profile
from jobradar.rules import find_issues

PROFILE_FILE = Path("profile.json")


def save_profile(cv_file: Path) -> None:
    profile = extract_profile(cv_file.read_text(encoding="utf-8"))
    PROFILE_FILE.write_text(profile.model_dump_json(indent=2), encoding="utf-8")
    print(profile.model_dump_json(indent=2))
    print(f"\nSaved to {PROFILE_FILE}. Open it and correct anything that is wrong.")


def check_ad(ad_file: Path) -> None:
    if not PROFILE_FILE.exists():
        sys.exit("No profile yet. First run: python -m jobradar profile cv.txt")

    profile = Profile.model_validate_json(PROFILE_FILE.read_text(encoding="utf-8"))
    ad = extract_job_ad(ad_file.read_text(encoding="utf-8"))

    print(f"{ad.title} at {ad.company}")
    print(f"Deadline: {ad.deadline or 'not given'}")
    issues = find_issues(ad, profile)
    if not issues:
        print("No dealbreakers found.")
    for issue in issues:
        print(f"{issue.severity.value.upper()}: {issue.message}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="jobradar")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("profile", help="read a CV into profile.json").add_argument("file", type=Path)
    commands.add_parser("check", help="compare a job ad with your profile").add_argument("file", type=Path)
    args = parser.parse_args()

    if not args.file.exists():
        sys.exit(f"File not found: {args.file}")

    load_dotenv()
    if args.command == "profile":
        save_profile(args.file)
    else:
        check_ad(args.file)


if __name__ == "__main__":
    main()