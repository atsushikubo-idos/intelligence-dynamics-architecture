# Experimental report

## Held-out seed replication
The unchanged v0.19 model was run on seeds 100–199, contact interval 5, shift environment. This is a new seed replication, not an independent model or preregistered experiment. Four policies, 400 baselines and 2,400 single positive report interventions, 336,000 ticks.

| Policy | Late alignment | Final closure | Enabled paths | H world sensitivity | A world sensitivity |
|---|---:|---:|---:|---:|---:|
| fixed | 72.98% | 0% | 4.00 | 0.004370 | 0.004370 |
| adaptive | 92.36% | 0% | 4.00 | 0.002380 | 0.003257 |
| recursive | 72.53% | 100% | 0.00 | 0.002751 | 0.003572 |
| guarded | 92.43% | 0% | 1.17 | 0.002596 | 0.003202 |

Alignment is one minus mean absolute error, not accuracy. Sensitivity is the minimum across three intervention times of mean absolute world difference over ten ticks. These are finite probes, not guarantees of future influence. The fixed policy retains mask 15 but cannot use its operations: mask count alone is not effective updateability. The guard prevents zero by construction. Both agents have simplified scalar states and unequal observation access. No inference about real ASI follows.

## Structural checks
All 2,036 nonzero masks for cycle sizes 1–10 were checked using constructive recovery. This verifies the implementation of the proof, not its general validity independently.
