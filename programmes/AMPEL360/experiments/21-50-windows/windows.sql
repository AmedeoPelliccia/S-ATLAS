-- Read-only projection, locked synthetic CLDB 0.1.0, scope 21-50/G1.
-- This query uses A only. Consumers must intersect the result with [1,1.15].
WITH feasible AS (
    SELECT candidate_id AS id, min(0.55 / tip_mm, 140.0 / stress_mpa) AS hi
    FROM bracket
    WHERE scenario = 'A' AND obstructed = 0 AND tip_mm <= 0.55 AND stress_mpa <= 140
), bounds AS (
    SELECT b.id, coalesce(max(d.hi), 0.0) AS lower_exclusive, b.hi AS upper_inclusive,
           count(d.id) AS dominators
    FROM feasible b
    LEFT JOIN dominance g
      ON g.worse = b.id AND g.scope_id = '21-50/G1' AND g.scenario = 'A'
    LEFT JOIN feasible d ON d.id = g.better
    GROUP BY b.id, b.hi
)
SELECT id, lower_exclusive, upper_inclusive, dominators
FROM bounds
ORDER BY id;

