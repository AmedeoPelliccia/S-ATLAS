-- Open output/cldb.sqlite in read-only mode.
PRAGMA query_only=ON;
-- Join the load-transfer statement to the technical sources and the selected XML for each installed scope.
SELECT msn,plm_source,nha_occurrence,stress_source,receiver_occurrence,wording,current_dm FROM load_path_trace ORDER BY msn;
-- Original negative verdict, design anchor, blocker and evidence.
SELECT id,stack,layout,design_key,interface,blocker,failed,margin_m_s2,disposition,evidence FROM latent;
-- Link the old verdict and the new assessment. The original remains in latent.
SELECT * FROM reactivation;
-- All the recorded choices, including the feasible reserve without a draft.
SELECT a.id,a.series,a.stack,a.verdict,a.margin_m_s2,
 CASE WHEN a.verdict='FAIL' THEN 'REJECTED' WHEN r.id IS NULL THEN 'RESERVE' ELSE 'DRAFT' END AS outcome
 FROM assessment a LEFT JOIN event r ON r.kind='RECEIPT' AND a.series=r.series
 AND r.body ->> '$.payload.choice'=a.stack ORDER BY a.id;
-- Receipts inventory files created at each stage. The first PCT has since moved to history.
SELECT * FROM draft_trace WHERE msn IN ('001','004') ORDER BY msn,filename;
-- Trace a custom receipt to both decisions through the reactivation event.
WITH RECURSIVE ancestry(id) AS (
 SELECT 'X21-015'
 UNION SELECT lineage.parent FROM ancestry JOIN lineage ON lineage.child=ancestry.id
)
SELECT id,kind,series,sha256 FROM event JOIN ancestry USING(id) ORDER BY seq;
