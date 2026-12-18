# AGES and the OASIS PLCSlib templates

The [review register](template-map.csv) covers all 83 templates in the supplied [OASIS PLCSlib 1.0 CS01 context](https://docs.oasis-open.org/plcs/plcslib/v1.0/cs01/data/contexts/OASIS/context_index.html). Each row links to the template specification. The context itself is excluded from the count.

## Read a mapping

Nine rows marked `candidate` identify possible connections to the [AGES vocabulary](../ages.ttl). The `ages_terms` column lists relevant classes and properties separated by spaces. The condition describes what the receiver needs to establish. The limitation identifies information or authority that cannot be inferred. The remaining 74 rows are `pending` and intentionally have no target terms.

| Template | Question for the receiver |
| --- | --- |
| StateAssessment | Is the state an unconfirmed observation or hypothesis? A candidate ranking alone is insufficient. |
| StatePrediction | Which item and predicted state does the evidence support? |
| StateAssertion | Which evidence confirms the observed state and how is it assigned to the item? |
| ProductConfiguration and Baseline | Which identifier denotes the family or variant? Which baseline version, view, status and members apply? |
| PropertyValueNumeric and Applicability | Which property, unit, context and item relationships give the value its meaning? |
| Justification and Approval | What supports the assertion? Who recorded that the applicable criteria were met? |

For example, the predicted response of the 21-50 bracket can supply a numeric property value. A state prediction also needs a stated condition and supporting evidence. Confirmation of an observed state requires its own evidence. An approval record alone cannot ratify an AGES configuration change.

## Reference data and exchange tests

The **Reference data** section of the OASIS context recommends importing the [base OWL reference data library](http://docs.oasis-open.org/plcs/ns/plcslib/v1.0/data/contexts/OASIS/refdata/plcs-rdl/plcs-rdl-en.owl) into a separate ontology when a data exchange needs additional reference data. Keep that dependency outside the standalone AGES core.

Template specifications describe modelling patterns. Treat each proposed connection as a review record. Before using it for an exchange, agree on the identifiers, assignment roles and permitted losses. Test a valid example, an ambiguous input and a round trip. This register establishes neither OWL equivalence nor exchange conformance.

## Optional OWL module

[ages-plcs.owl](ages-plcs.owl) is a draft ontology with 83 local review individuals and annotation links to relevant AGES terms. It declares imports for the AGES core and the OASIS reference data library (RDL). The hyperlinks to template pages are documentation references. The module contains no asserted vocabulary equivalence across standards. A template is a modelling pattern with entities, assignments and reference data. It is not automatically an OWL class.

For offline review, use the CSV or load the local file as RDF without resolving imports. For a future integrated test, map the ontology IRI `https://s-atlas.example/ages` to the supplied [ages.owl](../ages.owl). Obtain the RDL from the [PLCSlib CS01 distribution](https://docs.oasis-open.org/plcs/plcslib/v1.0/cs01/sys/plcslib_frontpage_content.html), verify the distribution and its dependencies, and configure a local catalogue for the exact import IRI. The RDL and its import closure are outside this package. The reported tests cover only the declared import identifiers and local review annotations. Do not equate this check with a test of a Data Exchange Specification (DEX).
