-- Pergunta 2: média por viagem e média diária da frota em maio.
SELECT reference_month, pickup_hour, calendar_days, trips, eligible_trips,
       passengers, avg_passengers_per_trip, avg_daily_passengers
FROM ifood_case.gold.vw_hourly_passengers
WHERE reference_month = DATE '2023-05-01'
ORDER BY pickup_hour;
