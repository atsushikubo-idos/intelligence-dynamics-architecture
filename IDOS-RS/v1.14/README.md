# IDOS — Physical AI and Relational Trajectory Enactment
## Embodied Cues and Future Updateability
Atsushi Kubo · Independent Researcher · IDOS-RS v1.14 · 18 December 2026

When a load tilts, whose interpretation needs to change? The release connects an architectural question about heterogeneous participants to a narrow synthetic task. Read IDOS_RS_Physical_AI_v114_EN.pdf first. The expanded report is in English. Its main experiment is the unchanged v1.12 benchmark.

## Choose a path
- Architecture and scope: pages 2–5. The map on page 5 identifies historical and current implementations.
- Prior findings: pages 6–12 and HISTORY.md. Each historical folder is independent. Do not concatenate the results as if they came from a common population.
- Study: pages 13–20. The diagram is on page 14. See EQUATIONS.md for a plain-text specification, including control conditions.
- Example: page 21 and walkthrough/example.json. Start with blocks 20, 36, 37 and 38.
- Interpretation and sources: pages 22–24, PROVENANCE.md and verification/.

## Quick start
Extract all files before running. Use Python 3.12.16 with assertions enabled and a new virtual environment. Run from the archive root. NumPy 2.3.5 is the only external dependency.

    python -m pip install -r requirements.txt
    python verify_files.py
    python walkthrough/check.py
    python experiments/reproduce.py

The first check reads SHA256SUMS.txt. The second compares a streaming implementation with 72 sample trajectories, 48 blocks each. The third runs the primary experiments in a temporary directory and checks the four CSV tables plus nine sample archives. Read experiments/README.md for metric definitions. The original pilot in experiments/v110.py is imported for shared functions. Running it directly will generate different pilot outputs.

## Historical studies
To rerun v1.05 and v1.09 only, or to check all 19 versions:

    python reproduce_history.py 105 109
    python reproduce_history.py --jobs 2

The second command can take several minutes. Reduce --jobs to 1 on memory-limited systems. Each study runs in its own temporary directory. The history check compares selected stored outputs byte for byte. Regenerated floats can differ across systems. Read HISTORY.md before interpreting a mismatch. Use the root commands to avoid overwriting archived results. All simulations are offline. The code does not require API credentials, human records or a robot.

## Reading the code
- experiments/run.py and stress.py evaluate the primary and additional conditions.
- experiments/recovery.py replays each policy with the pre-change mapping held fixed. inspect and exec instrument a trusted local function for this audit. The older v107/v108 studies also instrument fixed local code. Review source files before executing them.
- walkthrough/policy.py exposes one block at a time. Its callable reference is accessed only after the policy requests it. It supplies no actuator output. walkthrough/check.py reconstructs the synthetic inputs and compares eight fields per block with the primary results. The separate IDOS metadata readiness assertion remains in the batch engine.
- verification/ records the author's environment checks. They do not establish external validity or independent replication.

This archive is an AI-assisted research artifact. It contains no deployment approval, tested human safety thresholds or evidence of subjective experience. See PROVENANCE.md for upstream notices and scope.

The equations are exploratory, AI-assisted formulations intended to make the concepts concrete and computationally inspectable. They have not been independently reviewed by mathematicians and are not presented as established mathematical theory. Implementation checks and numerical reproducibility do not establish mathematical validity or prove the general IDOS architecture.
