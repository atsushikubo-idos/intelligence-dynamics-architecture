# Historical study index
Version numbers refer to IDOS-RS unless a separate RTE version is named. H and A denote computational participants with distinct roles. No study used human subjects. Pass the numeric suffix to reproduce_history.py, e.g. 92 for v0.92. All paths in this table are relative to history/. The runner includes the main simulation files; it compares the outputs listed in verification/history.txt.

| Version | Working file | Question and control |
|---|---|---|
| v092 | shared_contact.py | Rebuild a contact-dependent mapping. Matched adaptive control and failure-triggered rescanning are alternatives. process_demo.py is an auxiliary two-process example. |
| v093 | joint_contact.py | After a partner change, extend the waveform comparison set or retain the original two candidates. Audit actions in governance.py. |
| v094 | relative_reach.py | Can two local adjustments open a guide? Freeze each participant in turn. |
| v095 | composed_motion.py | Reuse target-blind motion sequences after target disclosure. Reverse order and single-side ablations. |
| v096 | resonant_contact.py | Let support and probe positions affect available waveforms. Compare with replay and fixed contact policies. |
| v097 | loop.py, refit.py | Intervene on the direction of feedback in an alternating contact sequence. Include zero coupling. |
| v098 | study.py | Use joint quality to update local weights. Test reversal, permutation and signal loss. |
| v099 | recursive.py | Compare changing and fixed tail weights and switching penalties. The main result is results099.json. |
| v100 | branches.py | Fork a common prefix under different permitted updates and scoring priorities. |
| v101 | review.py | Add a held-out screening step before adopting a candidate. Record holds separately. |
| v102 | transfer.py | Compare handovers after similar observed performance but different allocations of correction effort. |
| v103 | timing.py | Test event alignment versus shifted markers when predicting post-handover failure. |
| v104 | discovery.py | Check individual candidates and transfer to the receiver. Revert after a sign reversal. |
| v105 | discovery.py | Search delayed products, intervene on candidates and evaluate downstream transfer. |
| v106 | feedback.py | Monitor how advice changes apparent evidence. Compare biased and isolated readings. |
| v107 | audit.py, experiment.py | Replay the RTE v1.29 installation schedule and alter probing. Include a capped, matched-count comparator. |
| v108 | study.py | Distinguish two-trace comparisons from a one-trace falsification rule. input.json is v107/runs.json. |
| v109 | discovery.py, transfer.py | Separate cue validity and receiver fit. Compare refit, reversion and candidate checks. |
| v110 | study.py, verify.py | Two-change balance pilot with scripted gain schedule. Pilot and exploration scripts are development variants. |

v092–v096 use unittest discovery and compare.py. In other directories the runner executes the specific entries in its plan. The release excludes redundant outputs of copied helper scripts. Generated journal IDs may differ, so demonstration traces with “trace” in their filenames are not included in byte comparison. Local copies preserve version-specific imports. Never merge modules merely because their names coincide.

The expanded work continues IDOS-RS v0.91. That frozen package and the full RRE, RTE and CDP repositories are not part of this archive. v1.11 was the experiment development step archived in v1.12, retained as experiments/. The v1.13 additions are the expanded report, guide, decision-log implementation, history runner and audit materials.
