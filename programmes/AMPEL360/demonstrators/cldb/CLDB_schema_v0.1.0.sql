-- S-ATLAS / CLDB 0.1.0. SQLite >= 3.38 with JSON functions. Apply to a new file.
-- All evidence tables are append-only. Authority tables are external projections.
PRAGMA foreign_keys=ON;
PRAGMA recursive_triggers=ON;
PRAGMA user_version=100;
BEGIN;
CREATE TABLE scope(
 scope_id TEXT PRIMARY KEY, system_id TEXT NOT NULL, sns TEXT NOT NULL,
 applicability TEXT NOT NULL, owner_role TEXT NOT NULL
) STRICT;
CREATE TABLE source_revision(
 ref TEXT PRIMARY KEY, uri TEXT NOT NULL, revision TEXT NOT NULL, sha256 TEXT NOT NULL CHECK(length(sha256)=64),
 role TEXT NOT NULL CHECK(role IN ('INPUT','POLICY','ENGINE','AUTHORITY')),
 UNIQUE(uri,revision)
) STRICT;
CREATE TABLE dependency(
 scope_id TEXT NOT NULL REFERENCES scope, ref TEXT NOT NULL REFERENCES source_revision,
 purpose TEXT NOT NULL CHECK(purpose IN ('PHYSICS','ASSESSMENT','ACCESS','TRIGGER','PROFILE')),
 PRIMARY KEY(scope_id,ref,purpose)
) STRICT;
CREATE TABLE candidate(
 scope_id TEXT NOT NULL REFERENCES scope, candidate_id INTEGER NOT NULL,
 design_key TEXT NOT NULL, definition TEXT NOT NULL CHECK(json_valid(definition)),
 PRIMARY KEY(scope_id,candidate_id), UNIQUE(scope_id,design_key)
) STRICT;
CREATE TABLE physical_context(
 scope_id TEXT NOT NULL REFERENCES scope, ctx TEXT NOT NULL CHECK(length(ctx)=64),
 model_ref TEXT NOT NULL REFERENCES source_revision, solver_ref TEXT NOT NULL REFERENCES source_revision,
 inputs TEXT NOT NULL CHECK(json_valid(inputs)), units TEXT NOT NULL CHECK(json_valid(units)),
 PRIMARY KEY(scope_id,ctx)
) STRICT;
CREATE TABLE response(
 scope_id TEXT NOT NULL, ctx TEXT NOT NULL, candidate_id INTEGER NOT NULL,
 measures TEXT NOT NULL CHECK(json_valid(measures)), digest TEXT NOT NULL CHECK(length(digest)=64),
 PRIMARY KEY(scope_id,ctx,candidate_id),
 FOREIGN KEY(scope_id,ctx) REFERENCES physical_context,
 FOREIGN KEY(scope_id,candidate_id) REFERENCES candidate
) STRICT;
CREATE TABLE assessment_rule(
 scope_id TEXT NOT NULL REFERENCES scope, rule_id TEXT NOT NULL CHECK(length(rule_id)=64),
 criteria TEXT NOT NULL CHECK(json_valid(criteria)), evaluator_ref TEXT NOT NULL REFERENCES source_revision,
 PRIMARY KEY(scope_id,rule_id)
) STRICT;
CREATE TABLE population(
 scope_id TEXT NOT NULL REFERENCES scope, pop TEXT NOT NULL CHECK(length(pop)=64),
 n INTEGER NOT NULL CHECK(n>0), PRIMARY KEY(scope_id,pop)
) STRICT;
CREATE TABLE member(
 scope_id TEXT NOT NULL, pop TEXT NOT NULL, candidate_id INTEGER NOT NULL,
 PRIMARY KEY(scope_id,pop,candidate_id),
 FOREIGN KEY(scope_id,pop) REFERENCES population,
 FOREIGN KEY(scope_id,candidate_id) REFERENCES candidate
) STRICT;
-- Event identity includes applicable revisions and the parent. Receipt IDs are separate.
CREATE TABLE change_event(
 event_key TEXT PRIMARY KEY CHECK(length(event_key)=64), scope_id TEXT NOT NULL REFERENCES scope,
 scenario TEXT NOT NULL, parent TEXT, old_revision TEXT, new_revision TEXT NOT NULL,
 payload TEXT NOT NULL CHECK(json_valid(payload)), delta TEXT NOT NULL CHECK(json_valid(delta)),
 CHECK((parent IS NULL)=(old_revision IS NULL)), CHECK(parent IS NULL OR parent<>scenario),
 UNIQUE(scope_id,scenario), UNIQUE(scope_id,new_revision),
 UNIQUE(scope_id,scenario,new_revision),
 UNIQUE(scope_id,scenario,event_key),
 FOREIGN KEY(scope_id,parent,old_revision) REFERENCES change_event(scope_id,scenario,new_revision)
) STRICT;
CREATE TABLE delivery(
 message_id TEXT PRIMARY KEY, event_key TEXT NOT NULL REFERENCES change_event
) STRICT;
-- A refused attempt can exist without an accepted change. No protected values are logged.
CREATE TABLE gate_log(
 attempt_key TEXT PRIMARY KEY, message_id TEXT NOT NULL, payload_digest TEXT NOT NULL,
 result TEXT NOT NULL CHECK(result IN ('HOLD','OUT_OF_SCOPE')), reason TEXT NOT NULL
) STRICT;
CREATE TABLE evaluation(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, event_key TEXT NOT NULL UNIQUE,
 ctx TEXT NOT NULL, rule_id TEXT NOT NULL, pop TEXT NOT NULL,
 execution TEXT NOT NULL CHECK(execution IN ('SOLVE','REUSE')),
 outcome TEXT NOT NULL CHECK(outcome IN ('REFERENCE','PROPOSED','NO_ACTION')),
 rationale TEXT NOT NULL, PRIMARY KEY(scope_id,scenario),
 UNIQUE(scope_id,scenario,ctx,pop),
 FOREIGN KEY(scope_id,scenario,event_key) REFERENCES change_event(scope_id,scenario,event_key),
 FOREIGN KEY(scope_id,ctx) REFERENCES physical_context,
 FOREIGN KEY(scope_id,rule_id) REFERENCES assessment_rule,
 FOREIGN KEY(scope_id,pop) REFERENCES population
) STRICT;
CREATE TABLE assessment(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, ctx TEXT NOT NULL, pop TEXT NOT NULL,
 candidate_id INTEGER NOT NULL, verdict TEXT NOT NULL CHECK(verdict IN ('reject','dominated','pareto')),
 reasons TEXT NOT NULL CHECK(json_valid(reasons) AND json_type(reasons)='array'),
 CHECK((verdict='reject')=(json_array_length(reasons)>0)),
 PRIMARY KEY(scope_id,scenario,candidate_id),
 FOREIGN KEY(scope_id,scenario,ctx,pop) REFERENCES evaluation(scope_id,scenario,ctx,pop),
 FOREIGN KEY(scope_id,ctx,candidate_id) REFERENCES response(scope_id,ctx,candidate_id),
 FOREIGN KEY(scope_id,pop,candidate_id) REFERENCES member
) STRICT;
CREATE TABLE dominance(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, better INTEGER NOT NULL, worse INTEGER NOT NULL,
 CHECK(better<>worse), PRIMARY KEY(scope_id,scenario,better,worse),
 FOREIGN KEY(scope_id,scenario,better) REFERENCES assessment,
 FOREIGN KEY(scope_id,scenario,worse) REFERENCES assessment
) STRICT;
CREATE INDEX by_worse ON dominance(scope_id,scenario,worse);
CREATE TABLE proposal(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, proposal_id TEXT NOT NULL UNIQUE,
 reviewer_role TEXT NOT NULL, state TEXT NOT NULL CHECK(state='PROPOSED'),
 write_back INTEGER NOT NULL DEFAULT 0 CHECK(write_back=0),
 PRIMARY KEY(scope_id,scenario), FOREIGN KEY(scope_id,scenario) REFERENCES evaluation
) STRICT;
CREATE TABLE subject(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, candidate_id INTEGER NOT NULL,
 reason TEXT NOT NULL CHECK(reason IN ('REACTIVATED','LOST_SUPPORT','REMOVED','NEW_OPTION')),
 PRIMARY KEY(scope_id,scenario,candidate_id),
 FOREIGN KEY(scope_id,scenario) REFERENCES proposal,
 FOREIGN KEY(scope_id,candidate_id) REFERENCES candidate
) STRICT;
-- Read-only pointers into a separately governed product history. Never seeded by this experiment.
CREATE TABLE configuration_ref(
 scope_id TEXT NOT NULL REFERENCES scope, config_id TEXT NOT NULL, source_ref TEXT NOT NULL REFERENCES source_revision,
 PRIMARY KEY(scope_id,config_id)
) STRICT;
CREATE TABLE disposition_ref(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, ref TEXT NOT NULL REFERENCES source_revision,
 decision TEXT NOT NULL CHECK(decision IN ('DEFER','REJECT','ACCEPT')),
 authority TEXT NOT NULL, rationale TEXT NOT NULL, decided_at TEXT NOT NULL,
 PRIMARY KEY(scope_id,scenario,ref),
 FOREIGN KEY(scope_id,scenario) REFERENCES proposal
) STRICT;
CREATE TABLE transition_ref(
 scope_id TEXT NOT NULL, scenario TEXT NOT NULL, disposition TEXT NOT NULL,
 predecessor TEXT NOT NULL, successor TEXT NOT NULL, effective_from TEXT NOT NULL,
 applicability TEXT NOT NULL, evidence_ref TEXT NOT NULL REFERENCES source_revision,
 PRIMARY KEY(scope_id,scenario,disposition), CHECK(predecessor<>successor),
 FOREIGN KEY(scope_id,scenario,disposition) REFERENCES disposition_ref,
 FOREIGN KEY(scope_id,predecessor) REFERENCES configuration_ref,
 FOREIGN KEY(scope_id,successor) REFERENCES configuration_ref
) STRICT;
CREATE TRIGGER disposition_external BEFORE INSERT ON disposition_ref
WHEN (SELECT role FROM source_revision WHERE ref=NEW.ref) IS NOT 'AUTHORITY'
BEGIN SELECT RAISE(ABORT,'external disposition required'); END;
CREATE TRIGGER configuration_external BEFORE INSERT ON configuration_ref
WHEN (SELECT role FROM source_revision WHERE ref=NEW.source_ref) IS NOT 'AUTHORITY'
BEGIN SELECT RAISE(ABORT,'external configuration required'); END;
CREATE TRIGGER transition_external BEFORE INSERT ON transition_ref
WHEN (SELECT decision FROM disposition_ref WHERE scope_id=NEW.scope_id AND scenario=NEW.scenario AND ref=NEW.disposition) IS NOT 'ACCEPT'
 OR (SELECT role FROM source_revision WHERE ref=NEW.evidence_ref) IS NOT 'AUTHORITY'
BEGIN SELECT RAISE(ABORT,'accepted disposition and external ratification required'); END;

CREATE VIEW trace AS
 SELECT a.scope_id,a.scenario,e.parent,a.candidate_id,c.design_key,c.definition,
 a.ctx,v.rule_id,a.pop,v.execution,a.verdict,a.reasons,r.measures,r.digest,
 x.units,x.model_ref,x.solver_ref,u.criteria,v.event_key,e.new_revision
 FROM assessment a JOIN candidate c USING(scope_id,candidate_id)
 JOIN response r USING(scope_id,ctx,candidate_id)
 JOIN evaluation v USING(scope_id,scenario,ctx,pop)
 JOIN change_event e USING(scope_id,scenario,event_key)
 JOIN physical_context x USING(scope_id,ctx)
 JOIN assessment_rule u USING(scope_id,rule_id);
CREATE VIEW change_set AS
 SELECT e.scope_id,e.scenario,e.parent,c.candidate_id,a.verdict AS previous,b.verdict AS current,
 CASE WHEN a.verdict IS NULL AND b.verdict='pareto' THEN 'NEW_OPTION'
      WHEN b.verdict='pareto' AND a.verdict IN ('dominated','reject') THEN 'REACTIVATED'
      WHEN a.verdict='pareto' AND b.verdict IS NULL THEN 'REMOVED'
      WHEN a.verdict='pareto' AND b.verdict<>'pareto' THEN 'LOST_SUPPORT' END AS reason
 FROM change_event e JOIN candidate c USING(scope_id)
 LEFT JOIN assessment a ON a.scope_id=e.scope_id AND a.scenario=e.parent AND a.candidate_id=c.candidate_id
 LEFT JOIN assessment b ON b.scope_id=e.scope_id AND b.scenario=e.scenario AND b.candidate_id=c.candidate_id
 WHERE e.parent IS NOT NULL AND a.verdict IS NOT b.verdict;
CREATE VIEW reactivated AS SELECT * FROM change_set WHERE reason='REACTIVATED';
CREATE VIEW scenario_summary AS
 SELECT v.scope_id,v.scenario,v.execution,v.outcome,count(*) AS assessed,
 sum(a.verdict<>'reject') AS feasible,sum(a.verdict='pareto') AS front,
 sum(a.verdict='dominated') AS dominated,sum(a.verdict='reject') AS rejected
 FROM evaluation v JOIN assessment a USING(scope_id,scenario) GROUP BY v.scope_id,v.scenario;
CREATE VIEW review_queue AS
 SELECT p.proposal_id,p.reviewer_role,p.state,p.write_back,c.*
 FROM proposal p JOIN subject s USING(scope_id,scenario)
 JOIN change_set c USING(scope_id,scenario,candidate_id,reason)
 WHERE NOT EXISTS(SELECT 1 FROM disposition_ref d WHERE d.scope_id=p.scope_id AND d.scenario=p.scenario);
CREATE TRIGGER proposal_guard BEFORE INSERT ON proposal
WHEN (SELECT outcome FROM evaluation WHERE scope_id=NEW.scope_id AND scenario=NEW.scenario) IS NOT 'PROPOSED'
 OR NOT EXISTS(SELECT 1 FROM change_set WHERE scope_id=NEW.scope_id AND scenario=NEW.scenario AND reason IS NOT NULL)
BEGIN SELECT RAISE(ABORT,'no actionable assessment'); END;
CREATE TRIGGER subject_guard BEFORE INSERT ON subject
WHEN NOT EXISTS(SELECT 1 FROM change_set WHERE scope_id=NEW.scope_id AND scenario=NEW.scenario
 AND candidate_id=NEW.candidate_id AND reason=NEW.reason)
BEGIN SELECT RAISE(ABORT,'inconsistent subject'); END;

-- Profile-specific convenience view. The core stores versioned measures and their units.
CREATE VIEW bracket AS
 SELECT scenario,candidate_id,verdict,reasons,
 json_extract(measures,'$.mass') AS mass_g,json_extract(measures,'$.cost') AS cost_index,
 json_extract(measures,'$.tip') AS tip_mm,json_extract(measures,'$.stress') AS stress_mpa,
 json_extract(measures,'$.access') AS obstructed,ctx,rule_id,pop
 FROM trace WHERE scope_id='21-50/G1';

-- Immutable assertions. Corrections enter as new revisions.
CREATE TRIGGER scope_update BEFORE UPDATE ON scope BEGIN SELECT RAISE(ABORT,'append-only scope'); END;
CREATE TRIGGER scope_delete BEFORE DELETE ON scope BEGIN SELECT RAISE(ABORT,'append-only scope'); END;
CREATE TRIGGER source_revision_update BEFORE UPDATE ON source_revision BEGIN SELECT RAISE(ABORT,'append-only source_revision'); END;
CREATE TRIGGER source_revision_delete BEFORE DELETE ON source_revision BEGIN SELECT RAISE(ABORT,'append-only source_revision'); END;
CREATE TRIGGER dependency_update BEFORE UPDATE ON dependency BEGIN SELECT RAISE(ABORT,'append-only dependency'); END;
CREATE TRIGGER dependency_delete BEFORE DELETE ON dependency BEGIN SELECT RAISE(ABORT,'append-only dependency'); END;
CREATE TRIGGER candidate_update BEFORE UPDATE ON candidate BEGIN SELECT RAISE(ABORT,'append-only candidate'); END;
CREATE TRIGGER candidate_delete BEFORE DELETE ON candidate BEGIN SELECT RAISE(ABORT,'append-only candidate'); END;
CREATE TRIGGER physical_context_update BEFORE UPDATE ON physical_context BEGIN SELECT RAISE(ABORT,'append-only physical_context'); END;
CREATE TRIGGER physical_context_delete BEFORE DELETE ON physical_context BEGIN SELECT RAISE(ABORT,'append-only physical_context'); END;
CREATE TRIGGER response_update BEFORE UPDATE ON response BEGIN SELECT RAISE(ABORT,'append-only response'); END;
CREATE TRIGGER response_delete BEFORE DELETE ON response BEGIN SELECT RAISE(ABORT,'append-only response'); END;
CREATE TRIGGER assessment_rule_update BEFORE UPDATE ON assessment_rule BEGIN SELECT RAISE(ABORT,'append-only assessment_rule'); END;
CREATE TRIGGER assessment_rule_delete BEFORE DELETE ON assessment_rule BEGIN SELECT RAISE(ABORT,'append-only assessment_rule'); END;
CREATE TRIGGER population_update BEFORE UPDATE ON population BEGIN SELECT RAISE(ABORT,'append-only population'); END;
CREATE TRIGGER population_delete BEFORE DELETE ON population BEGIN SELECT RAISE(ABORT,'append-only population'); END;
CREATE TRIGGER member_update BEFORE UPDATE ON member BEGIN SELECT RAISE(ABORT,'append-only member'); END;
CREATE TRIGGER member_delete BEFORE DELETE ON member BEGIN SELECT RAISE(ABORT,'append-only member'); END;
CREATE TRIGGER change_event_update BEFORE UPDATE ON change_event BEGIN SELECT RAISE(ABORT,'append-only change_event'); END;
CREATE TRIGGER change_event_delete BEFORE DELETE ON change_event BEGIN SELECT RAISE(ABORT,'append-only change_event'); END;
CREATE TRIGGER delivery_update BEFORE UPDATE ON delivery BEGIN SELECT RAISE(ABORT,'append-only delivery'); END;
CREATE TRIGGER delivery_delete BEFORE DELETE ON delivery BEGIN SELECT RAISE(ABORT,'append-only delivery'); END;
CREATE TRIGGER gate_log_update BEFORE UPDATE ON gate_log BEGIN SELECT RAISE(ABORT,'append-only gate_log'); END;
CREATE TRIGGER gate_log_delete BEFORE DELETE ON gate_log BEGIN SELECT RAISE(ABORT,'append-only gate_log'); END;
CREATE TRIGGER evaluation_update BEFORE UPDATE ON evaluation BEGIN SELECT RAISE(ABORT,'append-only evaluation'); END;
CREATE TRIGGER evaluation_delete BEFORE DELETE ON evaluation BEGIN SELECT RAISE(ABORT,'append-only evaluation'); END;
CREATE TRIGGER assessment_update BEFORE UPDATE ON assessment BEGIN SELECT RAISE(ABORT,'append-only assessment'); END;
CREATE TRIGGER assessment_delete BEFORE DELETE ON assessment BEGIN SELECT RAISE(ABORT,'append-only assessment'); END;
CREATE TRIGGER dominance_update BEFORE UPDATE ON dominance BEGIN SELECT RAISE(ABORT,'append-only dominance'); END;
CREATE TRIGGER dominance_delete BEFORE DELETE ON dominance BEGIN SELECT RAISE(ABORT,'append-only dominance'); END;
CREATE TRIGGER proposal_update BEFORE UPDATE ON proposal BEGIN SELECT RAISE(ABORT,'append-only proposal'); END;
CREATE TRIGGER proposal_delete BEFORE DELETE ON proposal BEGIN SELECT RAISE(ABORT,'append-only proposal'); END;
CREATE TRIGGER subject_update BEFORE UPDATE ON subject BEGIN SELECT RAISE(ABORT,'append-only subject'); END;
CREATE TRIGGER subject_delete BEFORE DELETE ON subject BEGIN SELECT RAISE(ABORT,'append-only subject'); END;
CREATE TRIGGER configuration_ref_update BEFORE UPDATE ON configuration_ref BEGIN SELECT RAISE(ABORT,'append-only configuration_ref'); END;
CREATE TRIGGER configuration_ref_delete BEFORE DELETE ON configuration_ref BEGIN SELECT RAISE(ABORT,'append-only configuration_ref'); END;
CREATE TRIGGER disposition_ref_update BEFORE UPDATE ON disposition_ref BEGIN SELECT RAISE(ABORT,'append-only disposition_ref'); END;
CREATE TRIGGER disposition_ref_delete BEFORE DELETE ON disposition_ref BEGIN SELECT RAISE(ABORT,'append-only disposition_ref'); END;
CREATE TRIGGER transition_ref_update BEFORE UPDATE ON transition_ref BEGIN SELECT RAISE(ABORT,'append-only transition_ref'); END;
CREATE TRIGGER transition_ref_delete BEFORE DELETE ON transition_ref BEGIN SELECT RAISE(ABORT,'append-only transition_ref'); END;
COMMIT;

