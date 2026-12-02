SET memory_limit = '1GB';
SET threads = 2;

-- Query 1: Hourly trip volume, average fare, and tip percentage
WITH clean_trips AS (
    SELECT
        EXTRACT(HOUR FROM tpep_pickup_datetime) AS pickup_hour,
        trip_distance,
        fare_amount,
        tip_amount,
        total_amount,
        DATE_DIFF('minute', tpep_pickup_datetime, tpep_dropoff_datetime) AS duration_min
    FROM 'data/yellow_tripdata_2024-01.parquet'
    WHERE fare_amount > 0
      AND trip_distance > 0
      AND tpep_dropoff_datetime > tpep_pickup_datetime
)
SELECT
    pickup_hour,
    COUNT(*) AS total_trips,
    ROUND(AVG(trip_distance), 2) AS avg_miles,
    ROUND(AVG(fare_amount), 2) AS avg_fare_usd,
    ROUND(AVG(tip_amount / fare_amount) * 100, 1) AS avg_tip_pct,
    RANK() OVER (ORDER BY COUNT(*) DESC) AS busy_rank
FROM clean_trips
GROUP BY pickup_hour
ORDER BY pickup_hour;
