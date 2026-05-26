-- Query 1: Total population by state / territory
-- Source: ABS 2021 Census

SELECT
    state,
    SUM(population)                                       AS total_population,
    ROUND(SUM(population) * 100.0 / SUM(SUM(population)) OVER (), 1) AS pct_of_australia
FROM population_by_state_age
GROUP BY state
ORDER BY total_population DESC;
