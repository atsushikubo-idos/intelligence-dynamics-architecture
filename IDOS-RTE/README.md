# IDOS — Relational Trajectory Enactment (RTE)

*Toward a Dynamic Common Ground for Heterogeneous Intelligences*

**Second-Phase Research Release | 8 December 2026**

Can heterogeneous intelligences engage with a changing world without requiring a common conceptual ontology? Can relational trajectory enactment itself become a dynamic common protocol, through which connection capabilities are formed and revised?

This research snapshot extends [the first-phase release (v0.25)](https://zenodo.org/records/24714020). It presents an architectural hypothesis, a bounded implementation direction and 21 exploratory computational experiments. It is AI-assisted, not peer reviewed, and does not establish general interoperability or ASI coexistence.

## Start here
- [Research overview](RESEARCH_OVERVIEW.md)
- [Conceptual foundations](CONCEPTUAL_FOUNDATIONS.md)
- [Architecture](ARCHITECTURE.md)
- [Continuity with the first phase](CONTINUITY_WITH_V025.md)
- [Experimental report](EXPERIMENTAL_REPORT.md)
- [Evidence audit](RELEASE_REVIEW.md)
- [Future directions](FUTURE_DIRECTIONS.md)

## Reproduction
Python 3, standard library only. From this folder run `python experiments/idos_rte_v129/experiment.py`. For all 21 entry points, see [reproducibility.json](reproducibility.json). Scripts regenerate their own results.json. The v1.19 base.py is a helper, not a separate experiment. Its standalone output is base_results.json. All 21 entry points reproduced the archived JSON byte-for-byte in the preparation environment.

Internal experiment identifiers are retained for traceability, not used as the public release name. Author metadata and applicable license require owner confirmation before publication. No external upload is implied by this package.
