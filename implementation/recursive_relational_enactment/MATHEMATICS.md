# Mathematical specification
The integrated state includes H,A, collective memory C, world X, frame sign f, gain g, authority w, threshold theta, paired observation history, and a four-bit generator mask m. At shared contacts the enabled operations update f,g,w,theta respectively. See source for exact bounded update rules. The state dynamics use p=gw, q=g(1-w), H'=(.75-p)H+pA+.25 human, A'=(.75-q)A+qH+.25 decoded. Collective activation uses hysteresis; observer selection uses distance to prior world. World is a convex mixture of prior world and either collective/observer or mean agent state.
Generator candidates are m itself and masks obtained by toggling bit i or (i+1) mod 4 for each enabled i. Minimize (.08-mismatch)*popcount(candidate), with ties preferring current mask, then smaller integer. Guarded excludes zero. This is a fixed interpreter and heuristic, not unrestricted self-modification.
## Exact structural propositions
If m=0, no enabled bit exists, so the candidate set is {0}. By induction zero is absorbing regardless of future observations. This proves closure of the generator, not of all world dynamics. If m!=0, repeated admissible toggles of the next bit can enable all four bits, so the full mask is reachable in the unconstrained proposal graph (at most three additions). This does not guarantee the scoring policy selects those additions. The guard preserves nonzero masks by induction but does not guarantee useful adaptation, causal influence or participation. These results generalize to a directed cycle of n bits with the same operations. No simulation enumeration is required. Independent mathematical review pending.

## Effective versus structural reachability
Let C(m) be the proposal set and pi the selection policy. For n cyclic bits, every nonzero mask reaches the full mask by exactly n-popcount(m) additions, which is minimal since one operation adds at most one bit. However if pi always selects m, realized reachability is the singleton {m}, even when C(m) contains alternatives. Thus nonzero mask is insufficient for effective updateability. In the actual fixed policy the mask is 15 but operations are disabled. A guard on zero is not a guarantee of useful adaptation or participation.


## Research and validation policy

The mathematical formulations and structural arguments in this research are exploratory and were developed with AI assistance. They have not undergone independent mathematical verification. Internal derivations, finite checks and software tests are preliminary evidence only, not independent validation.

Mathematical completion is not a prerequisite for practical exploration. The architecture, computational models and resulting artifacts will be connected to real-world contexts to investigate their practical relevance, limitations and emerging possibilities. Such societal engagement is a future research activity, not an achieved validation result.

Insights and unresolved discrepancies arising from these interactions will inform subsequent revisions of the architecture and mathematical formulations. Practical usefulness and empirical observations do not constitute mathematical proof or establish general mathematical validity.
