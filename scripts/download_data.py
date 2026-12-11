"""Download the Open University Learning Analytics Dataset (OULAD) into data/raw/."""

import io
import urllib.request
import zipfile
from pathlib import Path

URL = (
    "https://archive.ics.uci.edu/static/public/349/"
    "open+university+learning+analytics+dataset.zip"
)
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

EXPECTED_FILES = [
    "assessments.csv",
    "courses.csv",
    "studentAssessment.csv",
    "studentInfo.csv",
    "studentRegistration.csv",
    "studentVle.csv",
    "vle.csv",
]


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if all((RAW_DIR / name).exists() for name in EXPECTED_FILES):
        print(f"Data already in {RAW_DIR}, nothing to do.")
        return

    print(f"Downloading {URL} (~45 MB)...")
    with urllib.request.urlopen(URL) as response:
        content = response.read()

    with zipfile.ZipFile(io.BytesIO(content)) as zf:
        for member in zf.namelist():
            name = Path(member).name
            if name in EXPECTED_FILES:
                (RAW_DIR / name).write_bytes(zf.read(member))
                print(f"  {name}")

    missing = [name for name in EXPECTED_FILES if not (RAW_DIR / name).exists()]
    if missing:
        raise SystemExit(f"Missing files after extraction: {missing}")
    print("Done.")


if __name__ == "__main__":
    main()
