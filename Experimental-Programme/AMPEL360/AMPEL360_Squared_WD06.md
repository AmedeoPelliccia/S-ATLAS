# AMPEL360² · The aircraft programme and its automation model

**Amedeo Pelliccia’s experimental implementation of S-ATLAS**

Working draft 06 · 17 December 2026 · Research proposal

> Our ambition is to develop the first **AIircraft** of the AMPEL360 programme through a programmable engineering life cycle. We want every engineering claim to lead back to its source, every automated action to a rule and every configuration change to an accountable decision.

## Two meanings of AMPEL

| Programme identity | What it governs | A question the team must answer |
| --- | --- | --- |
| **AMPEL360** · Aircraft Master Programme for the Engineering Lifecycle | The aircraft, its requirements, engineering work, configuration and evidence | Which support belongs to this aircraft and what may we say about it? |
| **AMPEL360** · Automation Model for Programming an Executable Lifecycle | How tools perform repeatable work, exchange information and stop for review | Which checks establish that the right support reached the analyst and the technical author? |

**AMPEL360²** brings those two commitments together. The 360 expresses a whole-life ambition. The superscript distinguishes the two meanings of AMPEL. The existing programme code stays `AMPEL360` in KAMCs, CEPCs, TCNs and signed evidence. There is no renumbering of aircraft, assets or decisions.

S-ATLAS defines the common specification for **a programmable life cycle**. PLCS² defines how programmes select rules, control execution and preserve evidence. AMPEL360² tests those ideas on a particular aircraft programme. Other programmes can use the same specification with different tools, policies and products.

## What makes an AIircraft?

In this proposal, **AIircraft** means an aircraft developed through a governed engineering process in which AI can assist specific tasks. It implies no airborne autonomy, delegated airworthiness authority or certification status. “First” expresses the aim for this programme. No worldwide priority claim has been established.

Take one statement about a cooling pack bracket. An assistant can propose a sentence. Product structure identifies the parent assembly. Mechanical evidence identifies the load receiver. The source reviewer checks the installed occurrence and the limits of the engineering decision. An automatic check can expose an incorrect substitution. Only the responsible function may release the publication.

The current [21-50 experiment](demonstrators/wd06-21-50/README.md) tests that separation with synthetic source data. Two simulated AI requests exercise the policy. There was no live model invocation or aircraft build.

## What would make the model better?

For each activity, compare the proposed workflow with the existing manual or automated workflow on the same eligible inputs. Keep the independent review and refusal criteria fixed. Measure incorrect permissions, false holds, trace completeness, engineering effort, turnaround time and energy per completed task. Report unresolved evidence and uncertainty. Compare only alternatives that meet the required safety and quality constraints.

| Demonstration | Current evidence | Evidence still needed |
| --- | --- | --- |
| Preserve the configuration through a transfer | The trial detects a mismatched BOM, a changed retry and an extended aircraft scope | Independent exports from real engineering and publication tools |
| Re-evaluate a rule without rewriting the past | A proposed second BOM review changes four assessments on three packages | Independent authority review and observed change-management effort |
| Constrain AI assistance | A sourced draft reaches review. The direct-write request is blocked in the test. | A controlled trial with actual model outputs and independent technical review |
| Improve lifecycle performance | A measurement plan in WD06 §6.12 | Comparative results for quality, labour, cost, energy, rework and environmental impact |

The word **best** needs a declared comparison. Each programme can publish the evidence for its chosen balance of automation, resource use and accountable review.

[Technical specification](../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD06.md) · [Discipline guides](../../System-of-Systems/Lifecycle-Business-Rules/Guidance_WD06.md) · [Decision explorer](demonstrators/wd06-21-50/AMPEL360_21-50_PLCS2_WD06.html)
