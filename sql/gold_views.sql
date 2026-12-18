CREATE VIEW gold.vw_daily_encounters AS
SELECT admission_date, department, COUNT(*) AS encounters,
       AVG(length_of_stay_days) AS avg_los
FROM gold.fact_encounters GROUP BY admission_date, department;
