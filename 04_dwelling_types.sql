-- Query 4: Dwelling type breakdown by state
-- Uses conditional aggregation (CASE + MAX) to pivot rows to columns
-- Source: ABS 2021 Census

SELECT
    state,
    ROUND(MAX(CASE WHEN dwelling_type = 'Separate house' THEN pct END), 1) AS house_pct,
    ROUND(MAX(CASE WHEN dwelling_type = 'Apartment'      THEN pct END), 1) AS apartment_pct,
    ROUND(MAX(CASE WHEN dwelling_type = 'Semi-detached'  THEN pct END), 1) AS semi_pct
FROM dwelling_types
GROUP BY state
ORDER BY apartment_pct DESC;
