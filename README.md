# Student Dropout Prediction

Early-warning model to identify university students at risk of not completing their
course (withdrawing or failing), using the
**Open University Learning Analytics Dataset (OULAD)**: 32,593 student enrolments and
more than 10 million daily interaction records from the virtual learning environment.

The goal is not just to predict who is at risk, but to find out **how early** in a
course the risk can be detected reliably enough to act on it.

> Work in progress.

## Dataset

OULAD contains anonymised data from 22 presentations of 7 modules at The Open University (UK):

| Table | Rows | Content |
|---|---:|---|
| `student_info` | 32,593 | Demographics and final result (Pass, Distinction, Fail, Withdrawn) |
| `student_registration` | 32,593 | Registration and unregistration dates |
| `student_assessment` | 173,912 | Scores and submission dates |
| `student_vle` | 10,655,280 | Daily clicks per student and learning resource |
| `assessments`, `vle`, `courses` | — | Course structure and metadata |

Source: Kuzilek, J., Hlosta, M., Zdrahal, Z. (2017). *Open University Learning Analytics dataset.*
Scientific Data 4, 170171. [doi:10.1038/sdata.2017.171](https://doi.org/10.1038/sdata.2017.171).
Licensed under CC BY 4.0. The raw data is not included in this repository.

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/download_data.py    # downloads the CSVs into data/raw/
python scripts/build_database.py   # loads them into data/oulad.duckdb
```

The whole dataset is loaded into a local [DuckDB](https://duckdb.org/) database, so the
10M-row interaction table can be queried with SQL in seconds without a database server.

## Project structure

```
├── data/               # raw CSVs and DuckDB database (not tracked)
├── docs/
│   └── DECISIONS.md    # modelling decisions and the reasoning behind them
├── notebooks/          # exploratory analysis and experiments
├── scripts/            # data download and database build
└── requirements.txt
```

## Roadmap

- [x] Data ingestion into DuckDB
- [ ] Exploratory data analysis
- [ ] Problem definition: target, prediction week, evaluation metric
- [ ] Weekly feature engineering from interaction and assessment data
- [ ] Baseline and model comparison, validated on a later course presentation
- [ ] Model interpretation
- [ ] Interactive dashboard

## License

Code released under the MIT License. The dataset belongs to The Open University and is
distributed under CC BY 4.0.
