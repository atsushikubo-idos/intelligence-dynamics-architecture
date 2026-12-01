# Internal critical review — v0.21
The v0.20 numerical model is unchanged. The concept diagram is included as an illustrative target architecture, not an implementation diagram. In the diagram, organization O conflicts with observation O; use Org for organization in future figures. Description and direct action are parallel conceptual channels, not a required sequential pipeline. Only two persistent scalar agents are implemented. Collective memory is not an independent organization. Authority is not institutional governance. The observer is a fixed selection heuristic. Generator permission changes are not unrestricted self-modification; the interpreter and score remain fixed. The guard guarantees only nonzero mask, not participation or adaptation. The fixed model's mask is not usable. The report perturbations bypass access constraints and can enter the history only at shared contacts; phase matters. No claim of independent review or novelty is made.

## Additional audit
`python src/audit.py` checks 4,164 directed graph/initial-mask pairs for n=1..3 and runs paired positive and negative report probes at three times, shifted by zero or one tick. 480 baseline runs (including repeats across phases), 5,760 intervention runs, 748,800 ticks. The guarded model does not dominate world sensitivity: interval 5 phase 0 H sensitivity is 0.003159 versus recursive 0.003185 and fixed 0.004370. At interval 20 phase 1 the recursive H sensitivity exceeds A sensitivity. These are finite synthetic probes, not autonomy or guarantees. Seeds 100–129 overlap the earlier replication; this is sensitivity analysis, not new held-out validation.

## Generalized structural lemma
For a fixed finite directed graph, an enabled vertex may toggle itself or an out-neighbor. From initial enabled set S, let D(S) be all vertices reachable from S, including S. Every reachable enabled set is a subset of D(S): induction on toggles, since D(S) is successor-closed. D(S) itself is reachable by repeatedly adding a missing successor of an enabled vertex along a path, without deleting any vertex. Exactly |D(S) minus S| additions suffice and are necessary to reach D(S). Empty S is absorbing. Full recovery is possible iff D(S) equals the vertex set. Strong connectivity suffices for recovery from every nonempty S, and is necessary for that universal property. This lemma concerns a fixed proposal graph, not policy choice, changing graph topology, authorization or real-world feasibility. Finite exhaustive checks corroborate the implementation; independent mathematical review remains pending.

## Browser verification
Chromium launch succeeded but local file navigation was blocked by the environment administrator. Browser interaction remains unverified. No external publication performed. Author/license approval and independent review remain open. A systematic comparison with external research is deferred.

No external peer review or independent replication. The English conceptual figure illustrates the target architecture; the written specification is authoritative. Org denotes organization and O denotes observation.


## Research and validation policy

The mathematical formulations and structural arguments in this research are exploratory and were developed with AI assistance. They have not undergone independent mathematical verification. Internal derivations, finite checks and software tests are preliminary evidence only, not independent validation.

Mathematical completion is not a prerequisite for practical exploration. The architecture, computational models and resulting artifacts will be connected to real-world contexts to investigate their practical relevance, limitations and emerging possibilities. Such societal engagement is a future research activity, not an achieved validation result.

Insights and unresolved discrepancies arising from these interactions will inform subsequent revisions of the architecture and mathematical formulations. Practical usefulness and empirical observations do not constitute mathematical proof or establish general mathematical validity.
