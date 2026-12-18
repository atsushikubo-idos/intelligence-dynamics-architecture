# Provenance and limitations
Atsushi Kubo, IDOS-RS v1.14, 18 December 2026. This is a research release candidate.

The work continues [IDOS-RTE](https://zenodo.org/records/24969996) and [the earlier IDOS release](https://zenodo.org/records/24714020). The conceptual architecture in pages 2–5 builds on IDOS-RS v0.91. This archive focuses on the Phase II investigations and does not contain the full IDOS tree.

Upstream project: https://github.com/atsushikubo-idos/intelligence-dynamics-architecture
Source revision supplied to the study: d08d1c8602a47a16b17e277f8eeb5c3af7f835ca.

| Upstream source | Location in archive |
|---|---|
| implementation/discovery_architecture/discovery_architecture.py | history/v092 through v096 |
| src/idos_reference_v1_2.py and implementation/cdp_v2/cdp2.py | upstream folders in v092 through v096 |
| IDOS-RTE/experiments/idos_rte_v129/experiment.py | history/v107 and v108 |
| implementation/discovery_architecture/reference_transition.py | history/v110 and experiments/ |

The earlier snapshots include the license notices distributed with those files. These notices refer to upstream material. No new grant for the entire expanded release is implied by the upstream notices. See the record and any author-provided license for the terms of new material.

The 24 original v1.12 experiment files are under experiments/ with their original contents. Their version labels refer to the benchmark. Earlier code and synthetic outputs are included selectively, with separate histories wherever import names overlap. No raw data from participants, robot logs or credentials are required. The report does not establish clinical, industrial or other safety performance.

Verification was performed in the preparation environment. Scripts include executable local code. Inspect it before running. Numerical reproducibility does not ensure scientific validity. OpenAI ChatGPT assisted the author in software development, document preparation and analysis.

The equations are exploratory, AI-assisted formulations intended to make the concepts concrete and computationally inspectable. They have not been independently reviewed by mathematicians and are not presented as established mathematical theory. Implementation checks and numerical reproducibility do not establish mathematical validity or prove the general IDOS architecture.
