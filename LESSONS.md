# Lessons Learned & Troubleshooting

1. **Running Multi-Million-Row Analytics on 4 GB RAM:**
   - Capping DuckDB with `SET memory_limit = '''1GB''';` and `SET threads = 2;` allowed full columnar scans and window functions across ~3M Parquet rows without exhausting system memory or needing a background database server.
2. **Parquet Column Pruning:**
   - Querying `data/yellow_tripdata_2024-01.parquet` directly let DuckDB read only the 4 required columns (`tpep_pickup_datetime`, `tpep_dropoff_datetime`, `trip_distance`, `fare_amount`, `tip_amount`) instead of loading the entire dataset into pandas.
3. **Data Cleaning Before Ratios:**
   - Filtering out zero/negative fares (`fare_amount > 0`) and zero distances (`trip_distance > 0`) prevented division-by-zero errors when computing `tip_amount / fare_amount`.
