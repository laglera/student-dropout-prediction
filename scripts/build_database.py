"""Load the raw OULAD CSVs into a local DuckDB database (data/oulad.duckdb).

Missing values in the original files are written as '?', so they are read as NULL.
"""

from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
DB_PATH = ROOT / "data" / "oulad.duckdb"

TABLES = {
    "courses": "courses.csv",
    "assessments": "assessments.csv",
    "vle": "vle.csv",
    "student_info": "studentInfo.csv",
    "student_registration": "studentRegistration.csv",
    "student_assessment": "studentAssessment.csv",
    "student_vle": "studentVle.csv",
}


def main() -> None:
    missing = [f for f in TABLES.values() if not (RAW_DIR / f).exists()]
    if missing:
        raise SystemExit(
            f"Missing {missing} in {RAW_DIR}. Run scripts/download_data.py first."
        )

    con = duckdb.connect(str(DB_PATH))
    for table, filename in TABLES.items():
        path = (RAW_DIR / filename).as_posix()
        con.execute(
            f"""
            CREATE OR REPLACE TABLE {table} AS
            SELECT * FROM read_csv('{path}', header = true, nullstr = '?')
            """
        )
        rows = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        print(f"{table:<22} {rows:>12,} rows")

    con.close()
    print(f"\nDatabase written to {DB_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
