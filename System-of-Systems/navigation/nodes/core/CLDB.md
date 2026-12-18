[System of Systems](../../README.md) · [Source](../../core.json)

# CLDB

`core/CLDB`

A rebuildable index links alternatives, responses, criteria, comparisons and reasons for rejection.

### Four distinct identities

| Element | Question |
| --- | --- |
| Candidate | Which alternative? |
| Context | Under which physical conditions? |
| Rule | Which constraints and objectives apply? |
| Population | Which other alternatives form the basis for comparison? |

The complete evidence must remain available at its sources. The CLDB has no authority to modify configurations or publications.

## Outgoing relationships

- This node → reopens the comparison for → [Reactivation](REVIEW.md) · `REVIEW`

## Incoming relationships

- [AGES](AGES.md) → consults → This node · `AGES`
- [Evidence](EVIDENCE.md) → is indexed in → This node · `EVIDENCE`
- [Engineering analysis](ANALYSIS.md) → is traceable through → This node · `ANALYSIS`
- [Lifecycle Database List](../doc/LDBL.md) → defines the records indexed by → This node · `LDBL`
- [Verifiable journals](JOURNAL.md) → supplies evidence to → This node · `JOURNAL`
- [Lifecycle rules checker](../doc/WD08-CHECKER.md) → can consult past evidence in → This node · `WD08-CHECKER`
- [AGES · OWL ontology](../doc/AGES-OWL.md) → describes retained experience in → This node · `AGES-OWL`
