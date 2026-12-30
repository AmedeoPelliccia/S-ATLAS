# AGES — An ontology of engineering evolution

**Artificial General Evolutive System · S-ATLAS · Proposed definition · 16 December 2026**

[S-ATLAS](../readme.md) · [Reference architecture](ARCHITECTURE.md) · [Glossary](GLOSSARY.md)

## Identity through change

AGES defines an ontology for describing how engineered systems retain their identity as their configurations evolve. A configuration describes a system at a particular point in its history. The system’s identity persists through the authorised, evidence-backed transitions that connect its ratified configurations over time.

Each transition must be reconstructable. A reviewer must be able to establish what changed, why it changed, who authorised it, which evidence supported the decision, and when and where the change applies.

## Experience beyond the decision

> AGES preserves engineering experience beyond the validity of individual decisions. Every rejected alternative remains a potentially valuable knowledge asset, available for contextual re-evaluation whenever requirements, resources, technologies or operating conditions evolve.

A system can therefore learn from paths it never took. By retaining the reasons for earlier decisions, AGES makes it possible to test whether a later change actually improves the system and to show which trade-offs made that improvement possible.

## Two histories, one traceable relationship

| Record | What it preserves | What a reviewer can establish |
|---|---|---|
| Configuration history | Ratified configurations, authorised transitions and their applicability | Which configuration applies to a particular system, at a given time, and why |
| Engineering experience | Candidates, analyses, assumptions, uncertainties, rejections and superseded decisions | What was considered, what ruled it out and which changes justify reconsideration |

A proposal links the two histories. When an authority ratifies a change, the transition record cites the proposal and its evidence. The earlier assessment remains available in its original context. If configurations coexist across variants or serial numbers, applicability identifies the relevant branch.

## The role of the Common Latent Database

The **Common Latent Database (CLDB)** is a proposed, reconstructable index of engineering experience. It holds references to versioned records in the responsible engineering, configuration and publication systems. Preserving the underlying evidence is essential. An index alone cannot recover a discarded analysis.

The word *latent* describes the potential future relevance of a recorded alternative. Within delegated limits an AGES implementation may detect a change, check whether previous evidence is still applicable, rerun affected analyses and issue a proposal for review. Incomplete evidence or a change outside those limits requires review before reuse. The authority responsible for the configuration records any resulting approval. For S1000D publications, the Common Source Data Base (CSDB) governs the corresponding publication objects and their applicability.

## A test of the distinction

Suppose an alternative satisfied all mandatory constraints but other candidates performed better. A revised operating requirement may disqualify those competitors. Retain the original comparison, identify which responses remain valid and assess the eligible alternatives again. A new recommendation changes the engineering record. An authorised transition changes the configuration record.

| Question | Evidence required |
| --- | --- |
| Why was the candidate set aside? | Original objectives, feasible alternatives and dominance comparison |
| Why reconsider it? | Changed assumptions, applicability of retained responses, any new calculations and the revised comparison population |
| Did the configuration change? | An authorised transition identifying the predecessor, successor, decision, evidence, effective date and applicability |
| Was the change an improvement? | A comparison under equivalent conditions against explicit objectives, constraints and uncertainty bounds |

**Continuity makes the system identifiable. Memory makes its decisions revisitable. Evidence makes improvement demonstrable.**
