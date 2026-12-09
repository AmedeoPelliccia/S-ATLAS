<!-- SToST generated decision views | SATLAS-STOST-BND-001 -->
# SToST decision views

Document ID `SATLAS-STOST-BND-001` · Version `0.2.0` · Generated views · Draft
Method `STOST-SPEC-001` v0.2.0 · Snapshot 2026-12-08
Registry [stost_pilot.yaml](<stost_pilot.yaml>) · SHA-256 `c5c349f3c9edf502c80a4f97060b859406b60619c5dbd9a54b7c09999d6b4c20`
Taxonomy S-ATLAS at `5246b891c6e7367fe83a1c7177d5f29faecd2edf`

Use the reference in the last column to find the source edition, its scope, the limit of the evidence and any open finding.

## 012-110 · Energy Carrier Servicing

| Stage | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|
| LC-B | Integration designer | Which provisions should the design reserve for replenishment interfaces? | Interface description with an owner on each side and a proposed demonstration. | Programme interface study · [S01 · EUROCAE ER-034 / SAE AIR8466](#s01) |
| LC-I | Integration verifier | What evidence demonstrates the compatibility of the aircraft and ground coupling? | An agreed interface test protocol, the edition actually available, and responsibilities on the aircraft and station sides. | Aircraft–station interface verification dossier · [S02 · EUROCAE WG-80 SG-1 work programme](#s02) |
| LC-I | Ramp integration coordinator | Who defines the ramp safety zone and verifies the interface with the airport? | Allocation of responsibility, assumptions and a joint demonstration for the installation and ramp. | 003-300 for the class; downstream interface dossier and airport plan · [S03 · EUROCAE ER-034 / SAE AIR8466](#s03) |
| LC-L | Ground operations practitioner | Which controlled instruction does the servicing team use? | A controlled operator or handler instruction and traceable supporting sources. | Operator and ground handler publications · [S04 · IATA IGOM](#s04) |

## 000-470 · Environmental Objectives and Well to Wake

| Stage | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|
| LC-A | Environmental objective author | Which metric supports aeroplane type CO₂ certification? | Metric definition and cross-reference to the certification basis, edition and amendments. | Metrics catalogue and certification plan · [E08 · ICAO Annex 16, Volume III](#e08) |
| LC-A | Life-cycle analyst | Which fuel pathways, functional unit and life-cycle boundary does the chosen CORSIA method cover? | Method boundary, pathway eligibility and differences relative to the programme objective. | Environmental indicator definition and LCA method record · [E07 · ICAO CORSIA Methodology for Calculating Actual Life Cycle Emissions Values](#e07) |
| LC-A | Environmental communications lead | What evidence supports a specific environmental claim made to consumers? | Record of the exact claim, audience, evidence and national implementing measure. | Commercial claims review · [E04 · Directive (EU) 2024/825](#e04) |
| LC-A | Sustainable finance analyst | Which dated financial taxonomy text supports the manufacturing comparison for the reporting period? | Instrument relevant to the financial year, appeal and effective-date check, and review of subsequent acts. | Financial reporting legal assessment · [E02 · Commission Delegated Regulation (EU) 2023/2485, Annex I, point 2, section 3.21](#e02) |
| LC-A | Sustainable finance analyst | Which dated financial taxonomy text supports the manufacturing comparison for the reporting period? | Published OJ text, any corrigendum and the effective provisions for the reporting year. | Financial reporting legal assessment · [E03 · C(2026) 8398 final](#e03) |
| LC-A | Environmental objective author | Which functional unit and system boundary define the environmental objective? | Documented functional unit, boundary and comparison basis for the objective. | Programme TLAR and environmental dossier · [E01 · ISO 14040:2006](#e01) |
| LC-D | Climate analyst | Does the ranking of design options hold across uncertainties in non-CO₂ effects? | Mission and weather sensitivity, a stated uncertainty interval, and comparison with independent observations. | Objective verification; see 048-200 for contrail detection and prediction · [E05 · ANCEN TG4](#e05) |
| LC-L | Operational environmental data analyst | Which flight and weather data feed the operational non-CO₂ indicator? | Monitoring plan, flight-data provenance and a check of coverage for the objective. | Operator monitoring record and environmental analysis · [E06 · Commission Implementing Regulation (EU) 2024/2493](#e06) |

## 028-110 · Primary Storage Unit

| Stage | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|
| LC-B | Storage systems designer | Which hazards shape a comparison of storage architectures? | Hazard list, structural interfaces and planned verification. | Storage dossier; see 053-920 for crash protection · [P01 · FAA Hydrogen-Fueled Aircraft Safety and Certification Roadmap](#p01) |
| LC-G | Environmental test lead | Which environmental exposures must be evaluated for equipment at the intended installation site? | Environment, category and test matrix with sample configuration and outstanding integration evidence. | Equipment qualification plan and environmental qualification form · [P05 · RTCA DO-160G](#p05) |
| LC-J | Energy carrier quality specialist | Which quality specification addresses the carrier intended for storage? | Batch identity and quality requirements for the stated use. | Programme carrier specification · [P03 · ASTM D7566-26A](#p03) |
| LC-J | Energy carrier quality specialist | Which quality specification addresses the carrier intended for storage? | Quality requirement for the intended use, any stricter consumer limits and sampling or checks at the delivery point. | Programme carrier specification and installation interface dossier · [P02 · ISO 14687:2025](#p02) |
| LC-N | End-of-life practitioner | What evidence supports disposition of a removed unit? | Identity, residual condition, authorised route and custody transfer. | Component disposition record · [P04 · AFRA Disassembly BMP](#p04) |

## Decision references

### E01

- **Source** [ISO 14040:2006](<https://www.iso.org/standard/37456.html>) · 2006, base edition examined.
- **Owner** Environmental analysis lead.
- **Coverage** LCA goal and scope, and the definition of a comparable environmental objective.
- **Limit** Mission, functional unit, inventory, thresholds and allocation belong to the downstream study.
- **Evidence needed** Documented functional unit, boundary and comparison basis for the objective.
- **Source locator** Public scope on LCA goal and scope. Check amendments and full clauses for normative use.
- **Repeat the check** Check the ISO abstract. Obtain the edition, amendments and text for clause-level use.
- **Use at 000-470, LC-A** inherited, candidate. Goal, system boundary and comparability of an LCA study.

### E02

- **Source** [Commission Delegated Regulation (EU) 2023/2485, Annex I, point 2, section 3.21](<https://eur-lex.europa.eu/eli/reg_del/2023/2485/oj>) · Original provision as published in 2023/2485.
- **Owner** Financial screening lead.
- **Coverage** Historic financial screening criteria for aircraft manufacture.
- **Limit** Judicial effect over time and the later act need a dated legal assessment for the actual reporting period.
- **Evidence needed** Instrument relevant to the financial year, appeal and effective-date check, and review of subsequent acts.
- **Source locator** Annex I, point 2, introduction of section 3.21. See the judgment and the later act in the event register.
- **Repeat the check** Read the operative part and §§185–186 of T-77/24, Statute Article 60, OJ notice, and the later adopted text.
- **Use at 000-470, LC-A** direct. Financial classification of the economic activity of aircraft manufacture.
- **Review open** `tax-later-act` · The Commission adopted a later text addressing T-77/24. Review dependencies of the 2023 provision. [Event source](<https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf#page=16>)
- **G10 · open** Establish the appeal record and timing under Article 60. Check scrutiny, OJ publication, any corrigendum, legal effect and the recital 51 / Article 2 discrepancy.

### E03

- **Source** [C(2026) 8398 final](<https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf#page=16>) · Adopted text of 2026-11-26.
- **Owner** Financial screening lead.
- **Coverage** Adopted replacement criteria and the sequence in Article 2.
- **Limit** Scrutiny, OJ publication, entry into force and application have separate dates. Recital 51 and Article 2 differ in the adopted text.
- **Evidence needed** Published OJ text, any corrigendum and the effective provisions for the reporting year.
- **Source locator** Recitals 33, 34 and 51, Annex I and Article 2. Compare the dates in recital 51 and Article 2 in the same version. The Commission announcement documents scrutiny.
- **Repeat the check** Compare recital 51 with Article 2. Check the OJ, scrutiny and appeal record on the review date.
- **Use at 000-470, LC-A** direct. Amended financial screening criteria including the manufacture of aircraft.
- **Review open** `tax-text-dates` · Editorial comparison of the adopted text. Recital 51 names 2027-01-01 and the 2026 financial year. Article 2 names 2028-01-01 and the 2027 financial year. Check the published OJ text and any corrigendum for the period reviewed. [Event source](<https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf#page=16>)
- **G10 · open** Establish the appeal record and timing under Article 60. Check scrutiny, OJ publication, any corrigendum, legal effect and the recital 51 / Article 2 discrepancy.

### E04

- **Source** [Directive (EU) 2024/825](<https://eur-lex.europa.eu/eli/dir/2024/825/oj/eng>) · 2024/825.
- **Owner** Commercial claims lead.
- **Coverage** Treatment of generic environmental claims in consumer-facing communications.
- **Limit** Evidence for a commercial claim depends on its wording, context, market and national implementation.
- **Evidence needed** Record of the exact claim, audience, evidence and national implementing measure.
- **Source locator** Article 4 and Annex point 2, adding point 4a to Annex I to Directive 2005/29/EC. Check national implementation and the intended B2C claim.
- **Repeat the check** Read Article 4 and the addition to Annex I of Directive 2005/29/EC.
- **Use at 000-470, LC-A** direct. Consumer-facing commercial practices and generic environmental claims.

### E05

- **Source** [ANCEN TG4](<https://www.easa.europa.eu/en/newsroom-and-events/news/new-ancen-report-maps-key-knowledge-gaps-aviations-non-co2-climate-effects>) · Task Group 4 public summary consulted 2026-12-08.
- **Owner** Environmental objective verification lead.
- **Coverage** Scientific uncertainties that can change the ranking of design options on non-CO₂ effects.
- **Limit** The research summary supplies no acceptance threshold or universal ranking.
- **Evidence needed** Mission and weather sensitivity, a stated uncertainty interval, and comparison with independent observations.
- **Source locator** Official EASA summary of scientific uncertainties, including contrails and aviation aerosols.
- **Repeat the check** Read the ANCEN/EASA uncertainty summary, then identify the evidence for the missions and conditions being compared.
- **Use at 000-470, LC-D** direct. Scientific uncertainty in non-CO₂ climate effects of aviation.
- **Related decision** [E06](#e06). Trace operational monitoring data before testing representativeness for the comparison.
- **G5 · open** Reproduce the sensitivity range in the declared domain using independent observations. A programme decision is recorded separately.

### E06

- **Source** [Commission Implementing Regulation (EU) 2024/2493](<https://eur-lex.europa.eu/eli/reg_impl/2024/2493/oj/eng>) · 2024/2493, amending instrument.
- **Owner** Operator reporting lead.
- **Coverage** Flight and atmospheric data used in non-CO₂ monitoring within the instrument's operator scope.
- **Limit** Transfer to an architecture comparison requires a separate representativeness check.
- **Evidence needed** Monitoring plan, flight-data provenance and a check of coverage for the objective.
- **Source locator** Amendments to Regulation 2018/2066 concerning operator monitoring of non-CO₂ effects. Check the consolidated text for the reporting period.
- **Repeat the check** Review the non-CO₂ amendments to Regulation 2018/2066 and the operator/reporting period in scope.
- **Use at 000-470, LC-L** direct. Monitoring and reporting of non-CO₂ effects by operators within scope.
- **Related decision** [E05](#e05). Use the monitoring record to check the design comparison over the stated domain.

### E07

- **Source** [ICAO CORSIA Methodology for Calculating Actual Life Cycle Emissions Values](<https://www.icao.int/sites/default/files/environmental-protection/CORSIA/Documents/CORSIA%20Eligible%20Fuels/ICAO-document-07-Methodology-for-Actual-Life-Cycle-Emissions-October-2024.pdf#page=7>) · October 2024, edition examined.
- **Owner** Environmental comparison lead.
- **Coverage** The accounting boundary and functional unit defined by the cited method for eligible fuel pathways.
- **Limit** Grid electricity and other carriers need an independently justified method. Type certification uses a separate aeroplane metric.
- **Evidence needed** Method boundary, pathway eligibility and differences relative to the programme objective.
- **Source locator** Introduction, functional unit and scope of eligible fuels in the cited edition. Establish the eligible pathway used in a claim.
- **Repeat the check** Read the introduction and functional unit in the October 2024 ICAO methodology.
- **Use at 000-470, LC-A** direct. Actual life-cycle emissions of CORSIA eligible fuels.

### E08

- **Source** [ICAO Annex 16, Volume III](<https://www.icao.int/environmental-protection/climate-change-technology-standards>) · 2017 initial publication, used to identify the metric.
- **Owner** Environmental certification lead.
- **Coverage** The object of the aeroplane CO₂ certification metric.
- **Limit** Energy supply-chain emissions require a separate inventory. Establish the certification basis for the product.
- **Evidence needed** Metric definition and cross-reference to the certification basis, edition and amendments.
- **Source locator** ICAO technology standards overview, aeroplane CO₂ certification standard in Annex 16 Volume III. Establish the applicable edition and amendment downstream.
- **Repeat the check** Find Annex 16 Volume III in ICAO's technology standards overview, then identify the edition relevant to the claim.
- **Use at 000-470, LC-A** direct. Aeroplane type certification CO₂ metric.

### P01

- **Source** [FAA Hydrogen-Fueled Aircraft Safety and Certification Roadmap](<https://www.faa.gov/aircraft/air_cert/step/disciplines/propulsion_systems/hydrogen-fueled_aircraft_roadmap>) · December 2024.
- **Owner** Safety integration lead.
- **Coverage** Safety questions for on-board hydrogen storage.
- **Limit** The roadmap identifies research questions. A particular unit requires its own qualification.
- **Evidence needed** Hazard list, structural interfaces and planned verification.
- **Source locator** FAA roadmap, printed pp. 5–6 and scope statement. Aircraft storage and containment are discussed. Airport distribution falls outside the roadmap.
- **Repeat the check** Read the FAA scope and objective. Separate on-board containment from airport distribution.
- **Use at 028-110, LC-B** inherited, reviewed. Containment of gaseous hydrogen in service, Containment of liquid hydrogen in service.

### P02

- **Source** [ISO 14687:2025](<https://www.iso.org/standard/82660.html>) · Edition 2, 2025-02.
- **Owner** Energy carrier specification lead.
- **Coverage** Table 2 assigns Type II grade C liquid hydrogen to uses including on-board propulsion and electric power.
- **Limit** The installation integrator must verify the consumer, tank and interface requirements. The competent authority determines any recognition for compliance credit.
- **Evidence needed** Quality requirement for the intended use, any stricter consumer limits and sampling or checks at the delivery point.
- **Source locator** Table 2 on printed page 4, PDF page 10 in the linked preview. The check concerns listed uses. Individual impurity limits require the applicable tables and consumer specification.
- **Repeat the check** Compare the ISO catalogue and Table 2 in the preview. Type I grade C is the separate gaseous ground-support entry.
- [Supporting text or excerpt](<https://cdn.standards.iteh.ai/sist-preview/82660/00a0f57031654e3d81cb3cf22366ed44/ISO-14687-2025.pdf#page=10>)
- **Use at 028-110, LC-J** direct. Type II grade C liquid hydrogen for on-board propulsion and electric power.
- **G9 · refuted** Table 2 includes on-board propulsion and electric power, Type II liquid grade C. The broad absence claim is refuted. Consumer-specific requirements and installation suitability remain separate decisions.

### P03

- **Source** [ASTM D7566-26A](<https://store.astm.org/standards/d7566>) · D7566-26A, updated 2026-07-30.
- **Owner** Energy carrier specification lead.
- **Coverage** Quality specification for aviation turbine fuel containing synthesized hydrocarbons.
- **Limit** Fuel batch quality and the suitability of the storage installation need separate evidence.
- **Evidence needed** Batch identity and quality requirements for the stated use.
- **Source locator** Consult the designation and Scope for the edition examined. The catalogue can move to a later edition.
- **Repeat the check** Confirm designation and Scope for the specified edition. Consult the full text for clauses.
- **Use at 028-110, LC-J** direct. Aviation turbine fuel containing synthesized hydrocarbons.

### P04

- **Source** [AFRA Disassembly BMP](<https://afraassociation.org/AFRA_BMP>) · 5.2, effective 2026-01-01 per publisher.
- **Owner** Component disposition lead.
- **Coverage** Disassembly practices and records accompanying a removed component.
- **Limit** Airworthiness release or second-life suitability requires an assessment of the individual component.
- **Evidence needed** Identity, residual condition, authorised route and custody transfer.
- **Source locator** Identify the Disassembly BMP 5.2 among the separately issued disassembly, recycling and dismantling material.
- **Repeat the check** Identify the AFRA Disassembly BMP 5.2, then check component-specific records.
- **Use at 028-110, LC-N** direct. Disassembly and disposition of removed components.

### P05

- **Source** [RTCA DO-160G](<https://www.rtca.org/do-160/>) · G, 2010. Change 1 listed by RTCA.
- **Owner** Equipment qualification lead.
- **Coverage** Environmental tests selected for installed equipment and its installation site.
- **Limit** Equipment test results cover only part of storage-unit and installation qualification. DO-160H has a schedule event.
- **Evidence needed** Environment, category and test matrix with sample configuration and outstanding integration evidence.
- **Source locator** RTCA DO-160G scope and FAA AC 21-16G. See the SC-135 schedule event for H. Selection of test categories requires the installation environment and the standard.
- **Repeat the check** Read the RTCA product page, SC-135 terms of reference p. 2 and FAA AC 21-16G. Confirm the issue, installation environment and selected categories.
- [Supporting text or excerpt](<https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_21-16G.pdf#page=1>)
- **Use at 028-110, LC-G** direct. Environmental testing of installed airborne equipment.
- **Review open** `do160h-schedule` · SC-135 terms of reference approved on this date, p. 2, schedule DO-160H publication for March 2027. The generic RTCA page still refers to March 2026. A committee target is evidence of schedule only. [Event source](<https://www.rtca.org/wp-content/uploads/2026/09/SC-135-TOR-Approved-2026-09-24.pdf#page=2>)

### S01

- **Source** [EUROCAE ER-034 / SAE AIR8466](<https://www.eurocae.net/eurocae-and-sae-international-publish-first-global-guidelines-for-airport-hydrogen-fueling-stations/>) · Joint issues of 17 October and 11 November 2024.
- **Owner** Servicing interface lead.
- **Coverage** Station-side provisions relevant to replenishment interface design.
- **Limit** The programme and airport determine installation provisions and local procedures.
- **Evidence needed** Interface description with an owner on each side and a proposed demonstration.
- **Source locator** EUROCAE announcement of joint development with SAE. One line of evidence under two identifiers. Textual identity of the two publications requires the full documents.
- **Repeat the check** Compare the joint announcement and both publisher entries. Count the joint guidance once.
- **Use at 012-110, LC-B** direct. Airport fuelling stations for gaseous hydrogen, Airport fuelling stations for liquid hydrogen.

### S02

- **Source** [EUROCAE WG-80 SG-1 work programme](<https://www.eurocae.net/working-group/wg-80-sg-1/>) · Work programme checked 2026-12-08.
- **Owner** Interface verification lead.
- **Coverage** The public development status of the liquid hydrogen high-flow coupling guidance.
- **Limit** The draft and its target date supply no published acceptance criteria for an aircraft coupling.
- **Evidence needed** An agreed interface test protocol, the edition actually available, and responsibilities on the aircraft and station sides.
- **Source locator** Deliverables table. The high-flow process and coupling item is shown as draft with a 2026-09-30 target. The separate performance and safety guidance is shown as draft with a 2027-12-31 target.
- **Repeat the check** Read the coupling deliverable name, status and target in the work programme. Search the publisher catalogue for its final issue.
- **Use at 012-110, LC-I** direct. Development of guidance for liquid hydrogen transfer and couplings.
- **G2 · open** Find the published deliverable and scope, then revisit the interface verification plan.

### S03

- **Source** [EUROCAE ER-034 / SAE AIR8466](<https://www.eurocae.net/eurocae-and-sae-international-publish-first-global-guidelines-for-airport-hydrogen-fueling-stations/>) · Joint issues of 17 October and 11 November 2024.
- **Owner** Aircraft interface lead, Ground infrastructure interface lead.
- **Coverage** Station safety topics relevant to the aircraft and ramp interface.
- **Limit** Local hazards, the airport operator and the authorities determine actual zones and limits.
- **Evidence needed** Allocation of responsibility, assumptions and a joint demonstration for the installation and ramp.
- **Source locator** EUROCAE announcement of joint development with SAE. One line of evidence under two identifiers. Textual identity of the two publications requires the full documents.
- **Repeat the check** Separate the zone decision from coupling acceptance. Check the station scope before seeking local evidence.
- **Use at 012-110, LC-I** direct. Airport fuelling stations for gaseous hydrogen, Airport fuelling stations for liquid hydrogen.

### S04

- **Source** [IATA IGOM](<https://www.iata.org/en/publications/manuals/iata-ground-operations-manual/>) · 14, for 2026.
- **Owner** Operator or handler procedures lead.
- **Coverage** Ground handling instruction types and their intended users.
- **Limit** Determine the relevant period, adopted manual and specific carrier-handling instruction with the operator and handler.
- **Evidence needed** A controlled operator or handler instruction and traceable supporting sources.
- **Source locator** IATA publication catalogue and IATA Annual Safety Report 2025, executive summary, PDF p. 48 for edition 14. The catalogue now lists edition 15.
- **Repeat the check** Review edition 14 in the IATA safety report, edition 15 in the catalogue, and the locally controlled instruction.
- [Supporting text or excerpt](<https://www.iata.org/contentassets/a8e49941e8824a058fee3f5ae0c005d9/safety-report-executive-summary-and-safety-overview_2025.pdf#page=48>)
- **Use at 012-110, LC-L** direct. Ground handling practices.
- **Review open** `igom15-release` · IATA announced release of its 2027 ground operations manuals. Its IGOM catalogue identifies the 15th edition for 2027. Review the S04 operating instruction against the period and locally adopted manual. [Event source](<https://www.iata.org/en/pressroom/2026-releases/09-07-iata-releases-2027-cargo-ground-operations-manuals/>)

## Process sources by stage

| Stage | Source | Pilot nodes |
|---|---|---|
| LC-A | ICAO CORSIA Methodology for Calculating Actual Life Cycle Emissions Values | 000-470 |
| LC-A | ISO 14040:2006 | 000-470 |
| LC-L | IATA IGOM | 012-110 |
| LC-N | AFRA Disassembly BMP | 028-110 |
