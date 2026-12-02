# NYC Taxi Trip Analysis with DuckDB

Analyzed ~3 million NYC Yellow Taxi Parquet trip records in-process using DuckDB and SQL window functions on a 4 GB RAM machine without standing up a database server.

![Verification Output](screenshots/check_it_works.png)

## Key Insights (January 2024)
- **Peak Demand:** 6:00 PM (`pickup_hour = 18`) ranks #1 with **206,258 trips**.
- **Longest Trips:** Early morning airport commutes at 6:00 AM average **13.47 miles** ($22.03 avg fare).
- **Quiet Period:** 4:00 AM (`pickup_hour = 4`) is the slowest hour with **15,274 trips**.

## Project Structure
- `sql/analysis.sql` - DuckDB SQL query using CTEs, `DATE_DIFF`, and `RANK() OVER (...)` window functions
- `src/run_analysis.py` - Python runner that executes the SQL against the Parquet file and exports `data/hourly_summary.csv`
- `data/hourly_summary.csv` - Aggregated 24-hour output table
- `screenshots/check_it_works.png` - Terminal execution output and runtime benchmark
- `LESSONS.md` - Memory tuning and data engineering notes

## How to Run
1. Create a virtual environment and install dependencies:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   pip install duckdb pandas requests
   ```
2. Download the January 2024 Yellow Taxi Parquet dataset into `data/`:
   ```cmd
   python -c "import requests; url = '''https://''' + '''d37ci6vzurychx''' + '''.cloudfront.net''' + '''/trip-data/yellow_tripdata_2024-01.parquet'''; open('''data/yellow_tripdata_2024-01.parquet''', '''wb''').write(requests.get(url).content)"
   ```
3. Run the analytical query:
   ```cmd
   python src/run_analysis.py
   ```
