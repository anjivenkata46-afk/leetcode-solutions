# Write your MySQL query statement below
SELECT
    t.request_at AS `Day`,
    ROUND(
        SUM(t.status != 'completed') / COUNT(*),
        2
    ) AS `Cancellation Rate`
FROM Trips AS t
JOIN Users AS uc
    ON t.client_id = uc.users_id
   AND uc.banned = 'No'
JOIN Users AS ud
    ON t.driver_id = ud.users_id
   AND ud.banned = 'No'
WHERE t.request_at BETWEEN '2013-10-01' AND '2013-10-03'
GROUP BY t.request_at;