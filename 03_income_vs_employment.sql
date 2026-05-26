-- Query 3: Median household income vs employment/unemployment rate by state
-- Demonstrates JOIN across two tables
-- Source: ABS 2021 Census

SELECT
    lf.state,
    mi.median_weekly_income,
    ROUND(SUM(CASE WHEN lf.status LIKE 'Employed%' THEN lf.pct ELSE 0 END), 1) AS employment_rate,
    ROUND(SUM(CASE WHEN lf.status = 'Unemployed'   THEN lf.pct ELSE 0 END), 1) AS unemployment_rate
FROM labour_force lf
JOIN median_income mi ON lf.state = mi.state
GROUP BY lf.state, mi.median_weekly_income
ORDER BY mi.median_weekly_income DESC;
