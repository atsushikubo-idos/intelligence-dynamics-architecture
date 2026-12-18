# IDOS-RS · Physical AI and Relational Trajectory Enactment

**Embodied Cues and Future Updateability**  
Atsushi Kubo · Independent Researcher · Phase II · v1.14

[Read the 24-page report](v1.14/IDOS_RS_Physical_AI_v114_EN.pdf) · [Inspect a decision](v1.14/walkthrough/policy.py) · [View the results](v1.14/experiments/scores.csv) · [Explore 19 earlier studies](v1.14/HISTORY.md)

When two participants carry a load together, one may quietly compensate for a change in the other's grip. The load can stay level while the effort required to keep it level changes. Which observation should prompt the machine to check its interpretation, especially if it has only two opportunities to do so?

## The architectural question

IDOS asks whether the unfolding trajectory of an interaction can itself serve as a dynamic common protocol for participants with different bodies and representations. Its second question concerns what happens after an update. **Can the participants still change again?** The broader aim is to help societies retain that capacity as AI capabilities evolve.

Dynamic embodied sensitivity is a hypothesis about how bodily engagement may reveal differences that current descriptions miss. Joint activity may also shape which differences become perceptible. The simulated signals give us a way to study decisions about recontact. They cannot establish that a machine has embodied sensitivity or subjective experience.

| IDOS layer | What the study makes observable | Where to look |
|---|---|---|
| Dynamics | A scripted partner and a controller affect the same simulated bar. | [Shared dynamics](v1.14/experiments/v110.py) |
| Observability | The system records angle and effort. Recent correlations determine which signal triggers a reference check. | [Sequential policy](v1.14/walkthrough/policy.py) |
| Second-order updateability | The system revisits its choice of signal and can accept or reject a new mapping. The study tracks opportunities left for later checks. | [Decision log](v1.14/walkthrough/example.json) · [Frozen continuation](v1.14/experiments/recovery.py) |

The wider architecture allows the evaluation criteria and rules for changing those criteria to evolve. Earlier studies examine parts of this question separately. The shared-bar experiment fixes the outer rules and thresholds.

## What changed in the simulation?

When partner support weakened as torque measurements became noisier, each policy faced 1,536 simulated trajectories. Lower mean tilt indicates a steadier bar. The last column counts cases where later updates helped relative to keeping that policy's own pre-change mapping fixed.

| Policy | Mean tilt over the task | Trajectories helped after the second change |
|---|---:|---:|
| Choose the signal once | 2.075° | 117 |
| Revisit the signal using recent history | 1.821° | 670 |
| Check at preset intervals | 2.335° | 801 |

Periodic checks helped more trajectories against their own frozen continuations, yet left the bar less steady overall. The two measures answer different questions. When the timing of the changes was independent, a simple geometric combination of the signals achieved lower tilt than the history rule. See [stress tests](v1.14/experiments/stress.csv) and [recovery comparisons](v1.14/experiments/recovery.csv).

## Run the main study

From the repository root, use a fresh Python environment with assertions enabled. The recorded environment used Python 3.12.16 and NumPy 2.3.5. No hardware, external datasets or API keys are needed.

```sh
cd IDOS-RS/v1.14
python -m pip install -r requirements.txt
python -B walkthrough/check.py
python -B experiments/reproduce.py
```

The first check compares eight fields across 3,456 blocks. The second rebuilds four tables with 955 rows in total and checks nine sample archives. The rows include summaries and contrasts. The [experiment guide](v1.14/experiments/README.md) explains the measures.

## Restore and verify the full research package

The GitHub edition bundles earlier studies in [history.zip](v1.14/history.zip). From the same `IDOS-RS/v1.14` folder, extract it once before running the original integrity check or historical runner. The ZIP already contains the `history/` directory.

```sh
python -m zipfile -e history.zip .
python verify_files.py
python reproduce_history.py 105 109
```

To run all 19 historical studies, use `python reproduce_history.py --jobs 2`. The original [manifest](v1.14/SHA256SUMS.txt) covers 156 research files. The manifest itself, the ZIP wrapper and this GitHub introduction are outside its scope. The [original release guide](v1.14/README.md) assumes the historical files have been extracted.

## Scope, attribution and reuse

The [equations](v1.14/EQUATIONS.md) make the concepts concrete for computational study. They were developed with AI assistance and have not been independently reviewed by mathematicians. Numerical reproduction does not establish mathematical validity. These exploratory simulations have had no independent replication, human trials or hardware tests. The code provides no robot safety or deployment guarantees.

Please cite **Kubo, Atsushi (2026). IDOS — Physical AI and Relational Trajectory Enactment: Embodied Cues and Future Updateability. IDOS-RS v1.14.** Include the repository URL and the commit used for your analysis.

See [provenance and limitations](v1.14/PROVENANCE.md) and the license notices distributed with the source files. This GitHub edition adds no new license terms.

[IDOS-RTE on Zenodo](https://zenodo.org/records/24969996) · [Earlier IDOS research](https://zenodo.org/records/24714020) · [Repository home](../README.md)
