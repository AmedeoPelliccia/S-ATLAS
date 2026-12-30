-- Run against the populated snapshot. Read-only SQL examples.
PRAGMA query_only=ON;
SELECT * FROM scenario_summary ORDER BY scenario;

-- Verify that A/B share one physical context and A/C one assessment rule.
SELECT scenario,execution,substr(ctx,1,12) AS physics,substr(rule_id,1,12) AS criteria,
       substr(pop,1,12) AS cohort,outcome FROM evaluation ORDER BY scenario;

-- Previously dominated designs on the new front, including evidence changes.
SELECT r.parent,r.scenario,r.candidate_id,r.previous,r.current,
       round(b.mass_g,3) AS mass_g,round(b.tip_mm,6) AS tip_mm
FROM reactivated r JOIN bracket b USING(scenario,candidate_id)
ORDER BY r.scenario,b.mass_g;

-- Earlier evidence for 869. Count all 21 dominators and the 11 on front A.
SELECT d.scenario,a.verdict,count(*) AS n
FROM dominance d JOIN assessment a
 ON d.scope_id=a.scope_id AND d.scenario=a.scenario AND d.better=a.candidate_id
WHERE d.worse=869 AND d.scenario='A' GROUP BY d.scenario,a.verdict;

SELECT d.better AS alternative_on_A, b.verdict AS status_in_C,b.reasons
FROM dominance d JOIN assessment a ON d.scope_id=a.scope_id AND d.scenario=a.scenario AND d.better=a.candidate_id
 JOIN assessment b ON d.scope_id=b.scope_id AND b.scenario='C' AND b.candidate_id=d.better
WHERE d.scenario='A' AND d.worse=869 AND a.verdict='pareto' ORDER BY 1;

-- An analytical change is distinct from an approved configuration change.
SELECT scenario,reason,reviewer_role,write_back,count(*) AS items FROM review_queue GROUP BY 1,2,3,4 ORDER BY 1,2;
SELECT * FROM transition_ref;
SELECT scenario,candidate_id,verdict,ctx,rule_id,pop,digest,event_key,new_revision
 FROM trace WHERE candidate_id IN (341,869) ORDER BY candidate_id,scenario;
