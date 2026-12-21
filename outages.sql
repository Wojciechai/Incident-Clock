WITH ordered AS (
  SELECT *, MAX(finish) OVER (
    PARTITION BY service ORDER BY start, finish, rowid
    ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING
  ) AS prior_end, rowid AS seq
  FROM incidents
), numbered AS (
  SELECT *, SUM(CASE WHEN prior_end IS NULL OR start > prior_end THEN 1 ELSE 0 END)
    OVER (PARTITION BY service ORDER BY start, finish, seq) AS outage
  FROM ordered
), merged AS (
  SELECT service, outage, MAX(finish) - MIN(start) AS minutes
  FROM numbered GROUP BY service, outage
)
SELECT service, COUNT(*) AS outages, SUM(minutes) AS downtime_minutes
FROM merged GROUP BY service ORDER BY service;
