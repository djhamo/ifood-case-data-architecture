-- Pergunta 1: média dos totais mensais da frota e média por viagem.
SELECT reference_month, trips, eligible_trips, total_amount, avg_trip_amount
FROM ifood_case.gold.vw_monthly_revenue
WHERE reference_month BETWEEN DATE '2023-01-01' AND DATE '2023-05-01'
ORDER BY reference_month;

SELECT COUNT(*) AS months, COUNT(total_amount) AS months_with_amount,
       SUM(total_amount) AS total_amount,
       CASE WHEN COUNT(*) = 5 AND COUNT(total_amount) = 5
            THEN AVG(total_amount) END AS avg_monthly_amount,
       SUM(total_amount) / NULLIF(SUM(eligible_trips), 0) AS avg_trip_amount
FROM ifood_case.gold.vw_monthly_revenue
WHERE reference_month BETWEEN DATE '2023-01-01' AND DATE '2023-05-01';
