import sys
from pathlib import Path

from dotenv import load_dotenv

from jobradar.extract import extract_job_ad


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python -m jobradar ads/sample.txt")

    load_dotenv()
    ad_text = Path(sys.argv[1]).read_text(encoding="utf-8")
    print(extract_job_ad(ad_text).model_dump_json(indent=2))


if __name__ == "__main__":
    main()
