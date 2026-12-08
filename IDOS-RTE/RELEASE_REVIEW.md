# Release review — second-phase snapshot

## Evidence audit
The initial 16 archived entry points were rerun in RC2; their JSON outputs were byte-identical to the input archive. This is same-environment computational reproducibility, not independent validation.

The principal three scripts and result summaries were inspected. v1.18 uses a fixed ring of 12 cells, fixed actor identities and a fixed alternating schedule. Its removal contrasts are total effects, not inferred direct communication edges. At budget 24, A's presence increased B's move count in 45/100 seeds, decreased it in 34, and left it unchanged in 21. At budget 4 the counts are 9/12/79. v1.19 reuses that simulator; its 600 series are not independent samples. Its factorial contrast concerns cumulative counts, not changes to the simulator's rules. v1.20 uses distinct fixed observation functions and local reward functions; its learner estimates immediate action rewards, not a general world model. The energy budget is per actor, not a shared energy pool. Both actors use the same token substrate and clock. Random action selection is a weak baseline. Positive marginal effects for each actor do not establish joint mutual benefit in the same seed.

## Conceptual boundary
Distinguish (1) causal coupling, (2) use of coupling by a participant, and (3) formation and revision of usable connection mechanisms. The experiments illustrate (1) and limited adaptive behavior relevant to (2); The five later prototypes illustrate bounded mechanisms relevant to (3), but do not establish autonomous interface invention. The shared causal environment is a candidate substrate, not a definition of relational trajectory enactment. The proposed protocol is a hypothesis, not a completed interoperability standard.

## Outstanding checks
Full source-level comparison against the public v0.25 archive and primary-literature review remain pending. Author metadata and license must be confirmed by the owner. No external deposit or repository update has been made. No claim of novelty, superiority or ASI validation is made.

## RC2 update
The v0.25 conceptual foundations (sections 1–6) and overview were compared with this release; see CONTINUITY_WITH_V025.md. All sixteen scripts were rerun again. Author metadata and licensing remain subject to owner confirmation.

## Final package audit
All 21 experiment entry points were rerun in isolated temporary directories; all exited successfully and produced byte-identical results.json files matching the prior recorded hashes. The v1.19 helper's standalone output filename was changed to base_results.json to prevent overwriting the main experiment output. No simulation logic was changed. The helper is not counted as an experiment. See EXPERIMENTAL_REPORT.md for the five later prototypes and their limitations. No integrated end-to-end architecture or independent validation is claimed. Public title omits v0.26; internal identifiers remain for provenance.
