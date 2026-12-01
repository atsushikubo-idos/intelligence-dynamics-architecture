# Recursive Relational Enactment: A Computational Architecture for Future Updateability among Heterogeneous Intelligences

IDOS-RRSI v0.24 | Exploratory research report | 2026-12-01

## Abstract

We propose Recursive Relational Enactment as an IDOS research architecture for heterogeneous intelligences whose interaction can change the conditions of subsequent interaction. The central question is whether each intelligence can continue to participate in and influence future enactment. A bounded two-agent pilot illustrates endogenous loss of update permissions and distinguishes structural reachability from effective access. Elementary graph results characterize recovery under explicit assumptions. Synthetic experiments illustrate counterexamples rather than establish general superiority or real-world validity.

## 1. Research question

The primary objective is relational recursive updateability, not individual capability maximization or governance alone. Identity and boundaries are conceptual outcomes as well as conditions of interaction. Symbolic description and non-symbolic action are parallel channels. The observer is within the proposed dynamics. The six IDOS principles are dynamic common protocol, connection without erasing difference, mutable frames and rules, residual retention, future updateability, and Reality contact.

## 2. Architecture


X (individual states), I (identity), B (boundary), G (relations), F (frames), U (update rules), P (protocol), R (residuals), J (evaluation), M (meta-rules), Omega (possibilities), E (world), T (time), L (lineage), Q (governance), O (observation), D (description). Non-symbolic action K and exogenous input e are distinct inputs. The conceptual transition A maps these to a new state; M proposes changes to A. Governance authorization is distinct from proposal generation.

Implemented subset:
Two persistent scalar agents, collective memory with hysteretic activation, endogenous observer selection, sign decoding, asynchronous observation, bounded gain/authority/threshold, paired history, cyclic generator mask and scalar world. The interpreter, scoring function, agent identities and external environment remain fixed. Authority is a proxy, not institutional governance. No independent non-symbolic channel, formal CFV/MU or full 12CDP.

Design principles:
Dynamic common protocol; connect without erasing differences; mutable frames and rules; preserve unresolved residuals; future updateability; reality contact. These are design commitments, not all implemented properties.


## 3. Research scope

This exploratory release documents the proposed IDOS architecture and bounded computational experiments. It does not establish priority, novelty relative to existing research, or empirical superiority. A systematic comparison with external research is deferred until the relevant sources have been reviewed by the author. The graph lemma is elementary reachability, not a claim of new graph theory.

## 4. Computational method

Two persistent scalar agents interact with a scalar world over 120 ticks. The external target changes from 0.25 to 0.75 at tick 60 in the shift condition; the encoding sign also reverses. Four policies compare fixed, adaptive, recursive permission pruning and guarded pruning. Shared contact intervals are 1, 5 and 20. A four-bit mask permits updates to frame, gain, authority and threshold. The fixed interpreter scores mask candidates by (0.08 - mismatch) times their cardinality. The guard removes the zero candidate. The fixed baseline disables multiple mechanisms, so comparisons are not isolated causal ablations.

## 5. Structural results

# Mathematical specification
The integrated state includes H,A, collective memory C, world X, frame sign f, gain g, authority w, threshold theta, paired observation history, and a four-bit generator mask m. At shared contacts the enabled operations update f,g,w,theta respectively. See source for exact bounded update rules. The state dynamics use p=gw, q=g(1-w), H'=(.75-p)H+pA+.25 human, A'=(.75-q)A+qH+.25 decoded. Collective activation uses hysteresis; observer selection uses distance to prior world. World is a convex mixture of prior world and either collective/observer or mean agent state.
Generator candidates are m itself and masks obtained by toggling bit i or (i+1) mod 4 for each enabled i. Minimize (.08-mismatch)*popcount(candidate), with ties preferring current mask, then smaller integer. Guarded excludes zero. This is a fixed interpreter and heuristic, not unrestricted self-modification.
## Exact structural propositions
If m=0, no enabled bit exists, so the candidate set is {0}. By induction zero is absorbing regardless of future observations. This proves closure of the generator, not of all world dynamics. If m!=0, repeated admissible toggles of the next bit can enable all four bits, so the full mask is reachable in the unconstrained proposal graph (at most three additions). This does not guarantee the scoring policy selects those additions. The guard preserves nonzero masks by induction but does not guarantee useful adaptation, causal influence or participation. These results generalize to a directed cycle of n bits with the same operations. No simulation enumeration is required. Independent mathematical review pending.

## Effective versus structural reachability
Let C(m) be the proposal set and pi the selection policy. For n cyclic bits, every nonzero mask reaches the full mask by exactly n-popcount(m) additions, which is minimal since one operation adds at most one bit. However if pi always selects m, realized reachability is the singleton {m}, even when C(m) contains alternatives. Thus nonzero mask is insufficient for effective updateability. In the actual fixed policy the mask is 15 but operations are disabled. A guard on zero is not a guarantee of useful adaptation or participation.


For a fixed finite directed graph, an enabled vertex may toggle itself or an out-neighbor. From initial enabled set S, let D(S) be all vertices reachable from S, including S. Every reachable enabled set is a subset of D(S): induction on toggles, since D(S) is successor-closed. D(S) itself is reachable by repeatedly adding a missing successor of an enabled vertex along a path, without deleting any vertex. Exactly |D(S) minus S| additions suffice and are necessary to reach D(S). Empty S is absorbing. Full recovery is possible iff D(S) equals the vertex set. Strong connectivity suffices for recovery from every nonempty S, and is necessary for that universal property. This lemma concerns a fixed proposal graph, not policy choice, changing graph topology, authorization or real-world feasibility. Finite exhaustive checks corroborate the implementation; independent mathematical review remains pending.



## 6. Computational evidence

The original batch uses 2,400 baselines and 14,400 positive report probes. New seeds 100–199 repeat interval 5 shift conditions (400 baselines and 2,400 probes). Alignment is 1 minus mean absolute error, not classification accuracy. Closure is final zero mask, not social closure. Influence measures are minimum across three probe times of mean absolute world response over ten ticks.

| Policy | Late alignment (1-MAE) | Final zero mask | Mean enabled paths | H world | A world |
|---|---:|---:|---:|---:|---:|
| fixed | 72.98% | 0% | 4.00 | 0.004370 | 0.004370 |
| adaptive | 92.36% | 0% | 4.00 | 0.002380 | 0.003257 |
| recursive | 72.53% | 100% | 0.00 | 0.002751 | 0.003572 |
| guarded | 92.43% | 0% | 1.17 | 0.002596 | 0.003202 |

The guard excludes zero by design. The recursive policy does not outperform the adaptive policy. The internal audit uses overlapping seeds and positive/negative probes with phase variation; the guarded policy does not dominate world influence. No statistical inference or generalization beyond the model is claimed.

## 7. Social interpretation and future work

A society can remain effective while losing routes for revising its institutions. A formal route does not ensure actors can access it, and access does not guarantee influence. These are hypotheses for social research, not findings about people or ASI. Future work should vary graph topology, equalize proposal budgets, measure actor-specific authorization and time-respecting access, implement independent direct actions, dynamic identity and observer roles, and test outside synthetic environments.

## 8. Limitations and release status


The v0.20 numerical model is unchanged. The concept diagram is included as an illustrative target architecture, not an implementation diagram. Description and direct action are parallel conceptual channels, not a required sequential pipeline. Only two persistent scalar agents are implemented. Collective memory is not an independent organization. Authority is not institutional governance. The observer is a fixed selection heuristic. Generator permission changes are not unrestricted self-modification; the interpreter and score remain fixed. The guard guarantees only nonzero mask, not participation or adaptation. The fixed model's mask is not usable. The report perturbations bypass access constraints and can enter the history only at shared contacts; phase matters. No claim of independent review or novelty is made.

Additional audit:
`python src/audit.py` checks 4,164 directed graph/initial-mask pairs for n=1..3 and runs paired positive and negative report probes at three times, shifted by zero or one tick. 480 baseline runs (including repeats across phases), 5,760 intervention runs, 748,800 ticks. The guarded model does not dominate world sensitivity: interval 5 phase 0 H sensitivity is 0.003159 versus recursive 0.003185 and fixed 0.004370. At interval 20 phase 1 the recursive H sensitivity exceeds A sensitivity. These are finite synthetic probes, not autonomy or guarantees. Seeds 100–129 overlap the earlier replication; this is sensitivity analysis, not new held-out validation.

Structural lemma:
For a fixed finite directed graph, an enabled vertex may toggle itself or an out-neighbor. From initial enabled set S, let D(S) be all vertices reachable from S, including S. Every reachable enabled set is a subset of D(S): induction on toggles, since D(S) is successor-closed. D(S) itself is reachable by repeatedly adding a missing successor of an enabled vertex along a path, without deleting any vertex. Exactly |D(S) minus S| additions suffice and are necessary to reach D(S). Empty S is absorbing. Full recovery is possible iff D(S) equals the vertex set. Strong connectivity suffices for recovery from every nonempty S, and is necessary for that universal property. This lemma concerns a fixed proposal graph, not policy choice, changing graph topology, authorization or real-world feasibility. Finite exhaustive checks corroborate the implementation; independent mathematical review remains pending.

Browser verification:
Chromium launch succeeded but local file navigation was blocked by the environment administrator. Browser interaction remains unverified. No external publication performed. Author/license approval and independent review remain open. A systematic comparison with external research is deferred.

No external peer review or independent replication. The English conceptual figure illustrates the target architecture; the written specification is authoritative. Org denotes organization and O denotes observation.


## Potential societal applications and future directions

These are research hypotheses, not demonstrated applications, deployment recommendations, or forecasts. The primary objective remains recursive relational enactment: heterogeneous intelligences can participate in and influence the generation and revision of the conditions of their interaction.

## Near-term exploration

- Human–AI collaboration: retain distinct perspectives and unresolved disagreements while revising shared protocols. Test whether both parties can change the protocol, not merely contribute under fixed rules.
- Management and organizational change: explore changing roles, boundaries and decision procedures in succession, restructuring and cross-functional coordination. Evaluate stakeholder access, reversibility and real-world outcomes.
- Scientific research: investigate collaborative revision of questions, observation methods and evaluation criteria. Preserve prior criteria and independent validation to avoid circular evaluation.

## Intermediate research directions

- Multi-agent AI: test dynamic protocols across agents with different objectives, representations and clocks. Compare against fixed and adaptive baselines under matched resources.
- Innovation: investigate generation of new search spaces and their rules rather than optimization within a fixed space. Measure useful discoveries and counterexamples, not merely the number of reachable states.
- Healthcare and education: explore whether patients, learners, professionals and AI can retain distinct perspectives and influence shared processes. Require consent, privacy, safety, domain expertise and independent outcome evaluation before any deployment.

## Longer-horizon questions

- Human–AGI/ASI coexistence: investigate whether severe capability and temporal asymmetries can coexist with meaningful, sustained human participation and causal influence. Protection alone does not establish influence; influence alone does not establish legitimacy or autonomy.
- AI governance and social institutions: investigate how governance and institutional revision procedures can themselves change while preserving accountable authorization, contestability and recovery routes. Functional integration does not transfer legal authority or responsibility.

## Evaluation and safeguards

Distinguish structural reachability, effective access, actor-specific causal influence, and the ability to regenerate update conditions. Use independent reality contact, matched-budget comparisons, time-sensitive intervention tests, residual retention and longitudinal evaluation. Preserve safety constraints and authorized review procedures; do not equate unrestricted self-modification with desirable updateability. The current synthetic pilot does not establish feasibility in any of these domains. Progress requires domain-specific models, stakeholder review, empirical evidence and independent validation.

## IDOS research baseline

This module extends the existing Intelligence Dynamics Architecture (IDOS) research. Parent research record: https://doi.org/10.5281/zenodo.23311009. External literature comparison is reserved for future author-reviewed work.


## Research and validation policy

The mathematical formulations and structural arguments in this research are exploratory and were developed with AI assistance. They have not undergone independent mathematical verification. Internal derivations, finite checks and software tests are preliminary evidence only, not independent validation.

Mathematical completion is not a prerequisite for practical exploration. The architecture, computational models and resulting artifacts will be connected to real-world contexts to investigate their practical relevance, limitations and emerging possibilities. Such societal engagement is a future research activity, not an achieved validation result.

Insights and unresolved discrepancies arising from these interactions will inform subsequent revisions of the architecture and mathematical formulations. Practical usefulness and empirical observations do not constitute mathematical proof or establish general mathematical validity.
