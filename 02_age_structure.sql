-- Query 2: Age structure by state — proportion in each broad age band
-- Source: ABS 2021 Census

SELECT
    state,
    ROUND(SUM(CASE WHEN age_group IN ('60-74','75+') THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_60_plus,
    ROUND(SUM(CASE WHEN age_group IN ('15-29','30-44','45-59') THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_working_age,
    ROUND(SUM(CASE WHEN age_group = '0-14' THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_children
FROM population_by_state_age
GROUP BY state
ORDER BY pct_60_plus DESC;
