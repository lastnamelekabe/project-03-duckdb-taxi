import time
import duckdb

start = time.perf_counter()
con = duckdb.connect()

query = open('sql/analysis.sql').read()
df = con.execute(query).df()
elapsed = time.perf_counter() - start

print(df.to_string(index=False))
print(f'\nProcessed ~3M Parquet rows in {elapsed:.2f} seconds')
df.to_csv('data/hourly_summary.csv', index=False)
