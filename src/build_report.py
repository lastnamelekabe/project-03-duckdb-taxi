import duckdb

con = duckdb.connect()
con.execute('SET memory_limit = "1GB"; SET threads = 2;')

kpis = con.execute("""
    SELECT
        COUNT(*) AS trips,
        ROUND(SUM(total_amount) / 1e6, 2) AS rev_m,
        ROUND(AVG(trip_distance), 2) AS avg_mi,
        ROUND(AVG(fare_amount), 2) AS avg_fare
    FROM 'data/yellow_tripdata_2024-01.parquet'
    WHERE fare_amount > 0
      AND trip_distance > 0
""").fetchone()

hourly = con.execute("""
    SELECT
        EXTRACT(HOUR FROM tpep_pickup_datetime)::INT AS hr,
        COUNT(*) AS trips,
        ROUND(AVG(fare_amount), 2) AS fare,
        ROUND(AVG(tip_amount / fare_amount) * 100, 1) AS tip
    FROM 'data/yellow_tripdata_2024-01.parquet'
    WHERE fare_amount > 0
      AND trip_distance > 0
    GROUP BY 1
    ORDER BY 1
""").fetchall()

max_t = max(r[1] for r in hourly)
rows = "".join(
    f'<tr><td>{r[0]:02d}:00</td><td>{r[1]:,}</td>'
    f'<td><div style="background:#2563eb;height:14px;width:{int(r[1]/max_t*180)}px;border-radius:3px"></div></td>'
    f'<td>${r[2]:.2f}</td><td>{r[3]:.1f}%</td></tr>'
    for r in hourly
)

html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>NYC Taxi Jan 2024 Report</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 900px; margin: 30px auto; padding: 0 20px; color: #1e293b; }}
  .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 20px 0; }}
  .card {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 16px; }}
  .card h3 {{ margin: 0; font-size: 13px; color: #64748b; }}
  .card p {{ margin: 8px 0 0; font-size: 24px; font-weight: 700; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 16px; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #e2e8f0; text-align: left; font-size: 14px; }}
  th {{ background: #f1f5f9; }}
</style>
</head>
<body>
  <h1>NYC Yellow Taxi Trip Analysis (Jan 2024)</h1>
  <p>Generated with DuckDB in-process columnar SQL (~3M Parquet rows)</p>
  <div class="grid">
    <div class="card"><h3>Valid Trips</h3><p>{kpis[0]:,}</p></div>
    <div class="card"><h3>Total Revenue</h3><p>${kpis[1]}M</p></div>
    <div class="card"><h3>Avg Distance</h3><p>{kpis[2]} mi</p></div>
    <div class="card"><h3>Avg Base Fare</h3><p>${kpis[3]}</p></div>
  </div>
  <h2>Hourly Demand & Fare Breakdown</h2>
  <table>
    <thead><tr><th>Hour</th><th>Trips</th><th>Volume</th><th>Avg Fare</th><th>Avg Tip %</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
</body>
</html>
"""

with open("reports/taxi_report.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Saved reports/taxi_report.html")
