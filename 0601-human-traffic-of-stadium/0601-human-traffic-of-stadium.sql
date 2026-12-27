# Write your MySQL query statement below
WITH FilteredStadium AS (
    SELECT
        id,
        visit_date,
        people,
        id - ROW_NUMBER() OVER (ORDER BY id) AS grp
    FROM Stadium
    WHERE people >= 100
),
ValidGroups AS (
    SELECT
        grp
    FROM FilteredStadium
    GROUP BY grp
    HAVING COUNT(*) >= 3
)
SELECT
    s.id,
    s.visit_date,
    s.people
FROM FilteredStadium s
JOIN ValidGroups g
    ON s.grp = g.grp
ORDER BY s.visit_date ASC;