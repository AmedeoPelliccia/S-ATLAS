# AGENTS.md — rules for AI agents and automated contributors

Follow these rules step by step whenever you read, draft or change anything in S-ATLAS. Where they disagree with [README.md](README.md), README.md wins: report the disagreement.

## 1. Sources, in order

1. [README.md](README.md): what S-ATLAS is and what it is not.
2. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md): numbering, levels, closure groups and the Delta.
3. Ratified by the authority on 2026-12-09: the README model [SATLAS-RVW-PRP-002](studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md), decisions D1–D7 (D8, the stages to examine first of each profile, decided on 2026-12-10), and the SToST method [STOST-SPEC-001](studies/stost/STOST-SPEC-001.md) with its binding [SATLAS-STOST-BND-001](studies/stost/SATLAS-STOST-BND-001.md), decisions D-S1–D-S8. The [templates](studies/stost/templates/) apply them. Their entry page is [`000-090`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md). The definitions of [DEFINITIONS.md](DEFINITIONS.md) are proposals, not ratified.
4. The doctrine of each node: its text in Q-plus-A, at the commit that its stub names.

Keep three planes apart and say which one each statement belongs to: (1) published standards and established engineering; (2) the authority's doctrine and frameworks, everything in `studies/` included; (3) hypotheses. Never present plane 2 or 3 as plane 1.

## 2. Drafting the README of a node

1. **Pick an existing node** from [INDEX.md](INDEX.md). Never compose a code or a title. For a random node, run `python3 -B tools/draft_readme.py draw SEED`, or take a line of INDEX.md, and state the seed or the line.
2. **Read its stub.** The code, title, level, parent link, source line and children table come from the stub, unchanged. A README whose status is not `stub` was written by hand: do not replace it; report it. Then read the node's row in [DEFINITIONS.md](DEFINITIONS.md): the scope of the README expands a written definition and agrees with it; a blank definition is not yet written, so leave it blank and say so in **Checks**.
3. **Read the doctrine.** The source line of the stub opens the node's folder in Q-plus-A, which often holds only `.gitkeep`. The text is usually the node's line in the README of its chapter, with the register and the conventions in the README of its master range. GitHub `tree/` pages may refuse automated readers: use the GitHub API or a clone. If you cannot read the source, write `Not verified: source not read` where its content would go. Never fill a gap from general knowledge.
4. **Convert, never copy.** A doctrine text may name a programme, a configuration, a heritage aircraft, a value, an applicability or an effectivity. None of them enters S-ATLAS: state the need and leave the value to the programme.
5. **Choose the role**, then, for a home or a template, its profiles, primary first (PRP-002 §6.1):

   | Role | When |
   |---|---|
   | index | The node has children, each the home of one profile or an index itself, and nothing attaches to the node as a whole |
   | home | The node holds the authoritative description of its subject |
   | template | The node defines a record that a programme fills |
   | pointer | The subject lives elsewhere, under a condition that the README states |
   | closure | The group `NNN-900` of a chapter: its evidence classes, glossary and register |

   A mixed node with children gives each profile to the child that is its home. A mixed leaf takes its primary profile, and a secondary profile only when it brings a question that the primary does not answer; it then adds that profile's section. An index, a pointer or a closure may stay short.
6. **Write the skeleton.** `python3 -B tools/draft_readme.py skeleton CODE --role ROLE [--profile PRIMARY SECONDARY]` prints it from the stub; `--apply` writes it over the stub. Without a shell, copy the template of the role or of the primary profile from [studies/stost/templates](studies/stost/templates/).
7. **Answer every line in italics**, then delete it. Answer from the doctrine; where it is silent, write `Not verified: ` and what is missing. The [worked examples](studies/stost/templates/examples/) show finished READMEs.
8. **Cite external sources only through SToST.** A standard, a regulation or a guide enters as a reference of a SToST register, with its edition, locator, coverage and limit. Once the node has references, add it to the `trial` and `readme_blocks` of the register's binding and give the skeleton `--register` and `--views`. `python3 -B studies/stost/stost_check.py REGISTER --project-apply .` writes the block between the markers; never write inside it. `python3 -B tools/build_definitions.py . --apply` then updates the last two columns of DEFINITIONS.md, which list the decisions and references recorded at each node.
9. **Check.** Run `python3 -B tools/check_readme.py PATH`, then `python3 -B tools/build_stubs.py . --index --apply`, because the node leaves the stub status, and `python3 -B tools/satlas_lint.py .`. Without a shell, say that nothing was checked.

## 3. Closed vocabularies

| Field | Values |
|---|---|
| `level` | band, master range, chapter, group, subdivision |
| `role` | index, home, template, pointer, closure |
| `profile` | system, structure, function, interface, activity, information, governance, architecture class |
| `status` | stub, draft, reviewed |
| Stage | `LC-A` Conceptual Design · `LC-B` Preliminary Design · `LC-C` Detailed Design · `LC-D` Analysis / Verification Design · `LC-E` Release Candidate · `LC-F` PMA and Wind Tunnel · `LC-G` Qualification · `LC-H` Hardware and Software Embodiment · `LC-I` Installation and Interface · `LC-J` Certification · `LC-K` First Flight and Industrialization · `LC-L` Operations · `LC-M` MRO and Continuous Airworthiness · `LC-N` Nature Sustainment |

The stage names are those of the lifecycle model in Q-plus-A at `4da4efd`, as PRP-002 §8.2 quotes them.

## 4. Never

- Invent a code, a title, a parent, a source, an edition or a definition.
- Name a programme, or write a value, an applicability or an effectivity.
- Cite a standard by hand, or without its edition.
- Write TRL, or a stage number such as `LC01`.
- Edit by hand a generated block, a stub, `INDEX.md` or a template: their generators are in `tools/` and `studies/stost/`. In `DEFINITIONS.md` only the definitions, the source rows, the routes and the change log are written by hand; `tools/build_definitions.py` writes the rest.
- Overwrite text written by hand: report it instead.
- Claim that a README conforms without the checks of step 9.
- Set `status: reviewed` on a green lint alone. `reviewed` needs a review documented as the role requires: for an index, a reader who finds the right child; for a home, the technical answer (PRP-002 §6.2).

## 5. What to deliver

The node's path, the README, then a section **Checks**: what you read, what you verified, which commands ran, and what stayed `Not verified`.

## 6. Changing the repository

- Every file in English; diagrams in Mermaid.
- A move and an edit go in separate commits, and every commit passes `python3 -B tools/satlas_lint.py .`.
- A commit ratifies nothing: the authority ratifies at merge.

## 7. A prompt to test a model

```text
Read AGENTS.md in https://github.com/AmedeoPelliccia/S-ATLAS and follow it exactly.
Draft the README of node <CODE>, or of the node drawn with seed <SEED>.
Deliver the path, the README, and a section Checks: what you read, what you verified, what stayed Not verified.
```
