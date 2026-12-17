-- S-ATLAS X21, local projection. Always enable both pragmas on writer connections.
PRAGMA foreign_keys=ON;
PRAGMA recursive_triggers=ON;
CREATE TABLE event (
 seq INTEGER PRIMARY KEY,
 id TEXT NOT NULL UNIQUE,
 sha256 TEXT NOT NULL UNIQUE CHECK(length(sha256)=64),
 kind TEXT NOT NULL,
 series TEXT NOT NULL CHECK(series IN ('STD','CUSTOM')),
 body TEXT NOT NULL CHECK(json_valid(body)),
 CHECK(json_extract(body,'$.id') IS id AND json_extract(body,'$.kind') IS kind
   AND json_extract(body,'$.series') IS series AND json_extract(body,'$.sha256') IS sha256),
 CHECK(json_type(body,'$.simulation') IS 'true' AND json_type(body,'$.publish') IS 'false'
   AND json_type(body,'$.write_back') IS 'false')
) STRICT;
CREATE TRIGGER no_update BEFORE UPDATE ON event BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END;
CREATE TRIGGER no_delete BEFORE DELETE ON event BEGIN SELECT RAISE(ABORT,'APPEND_ONLY'); END;
CREATE TRIGGER no_replace BEFORE INSERT ON event
 WHEN EXISTS(SELECT 1 FROM event WHERE id=NEW.id OR seq=NEW.seq OR sha256=NEW.sha256)
 BEGIN SELECT RAISE(ABORT,'DUPLICATE'); END;
CREATE TRIGGER parents_present BEFORE INSERT ON event
 WHEN EXISTS(SELECT 1 FROM json_each(NEW.body,'$.parents') AS p WHERE NOT EXISTS(
 SELECT 1 FROM event WHERE id=json_extract(p.value,'$.id') AND sha256=json_extract(p.value,'$.sha256')))
 BEGIN SELECT RAISE(ABORT,'PARENT_MISSING'); END;
CREATE VIEW lineage AS SELECT e.id child,p.value ->> 'id' parent,p.value ->> 'sha256' parent_sha256
 FROM event e,json_each(e.body,'$.parents') p;
CREATE VIEW assessment AS SELECT id,series,body ->> '$.payload.stack' stack,
 body ->> '$.payload.layout' layout,body ->> '$.payload.design_key' design_key,
 body ->> '$.payload.stack_sha256' stack_sha256,body ->> '$.payload.interface' interface,
 body ->> '$.payload.rule_sha256' rule_sha256,body ->> '$.payload.context_sha256' context_sha256,
 body ->> '$.payload.peak_m_s2' peak_m_s2,body ->> '$.payload.margin_m_s2' margin_m_s2,
 body ->> '$.payload.frequency_hz' frequency_hz,body ->> '$.payload.failed' failed,
 body ->> '$.payload.verdict' verdict,body ->> '$.payload.response.ref' evidence
 FROM event WHERE kind='ASSESSMENT';
CREATE VIEW latent AS SELECT a.*,e.id disposition,'REQ-COMF-21-50-001' blocker FROM assessment a
 JOIN event e ON e.kind='DISPOSITION' AND e.series=a.series
 JOIN json_each(e.body,'$.payload.rejected') x ON x.value=a.stack WHERE a.verdict='FAIL';
CREATE VIEW reactivation AS SELECT e.id trigger_id,l.id original_id,l.interface prior_interface,
 l.stack,l.margin_m_s2 prior_margin,a.id new_id,a.interface new_interface,a.margin_m_s2 new_margin,
 a.verdict new_verdict, d.body ->> '$.payload.choice' selected_for_new_series
 FROM event e JOIN latent l ON l.id=e.body ->> '$.payload.original'
 JOIN assessment a ON a.stack_sha256=l.stack_sha256 AND a.series=e.series AND a.rule_sha256=l.rule_sha256
 JOIN event d ON d.kind='DISPOSITION' AND d.series=e.series
 WHERE e.kind='REACTIVATION' AND a.context_sha256<>l.context_sha256;
CREATE VIEW load_path_trace AS
 SELECT e.series, m.value msn,e.id draft_id,e.body ->> '$.payload.assessment' assessment_id,
 e.body ->> '$.payload.load_path.rule' rule,
 e.body ->> '$.payload.load_path.subject.occurrence' support_occurrence,
 e.body ->> '$.payload.load_path.part_of' plm_source,
 e.body ->> '$.payload.load_path.nha.occurrence' nha_occurrence,
 e.body ->> '$.payload.load_path.transfers_load_to' stress_source,
 e.body ->> '$.payload.load_path.receiver.occurrence' receiver_occurrence,
 e.body ->> '$.payload.load_path.mode' wording,e.body ->> '$.payload.load_path.sentences' sentences,
 r.id receipt_id,f.value ->> 'ref' current_dm, f.value ->> 'sha256' dm_sha256
 FROM event e JOIN json_each(e.body,'$.msns') m
 JOIN event r ON r.kind='RECEIPT' AND r.body ->> '$.payload.request'=e.id
 JOIN json_each(r.body,'$.payload.created') f
 WHERE e.kind='DRAFT_REQUEST' AND (f.value ->> 'ref') LIKE '%-21-50-%';
CREATE VIEW draft_trace AS SELECT e.series,m.value msn,e.body ->> '$.payload.choice' stack,
 a.id assessment,a.evidence,e.id receipt,f.value ->> 'ref' filename,f.value ->> 'sha256' digest
 FROM event e JOIN assessment a ON a.series=e.series AND a.stack=e.body ->> '$.payload.choice'
 JOIN json_each(e.body,'$.msns') m JOIN json_each(e.body,'$.payload.created') f
 WHERE e.kind='RECEIPT' AND a.verdict='PASS';
