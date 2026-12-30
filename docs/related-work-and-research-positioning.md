# Related Work and Research Positioning

**Status:** Preliminary literature scan, 30 December 2026. This is a working research note, not a claim of exhaustive coverage or established novelty.

## 1. Why this review is necessary

DataFlowBench originally described itself broadly as a benchmark for end-to-end data-analysis agents. That broad framing is not novel by itself. Several recent projects already evaluate multi-step or end-to-end data analysis and data-science agents. The project must therefore make a narrower, evidence-backed contribution.

## 2. Closely related work

| Work | Main scope | Evaluation emphasis | Implication for DataFlowBench |
|---|---|---|---|
| DataBench (2024) | Question answering over 65 real-world tabular datasets | 1,300 human-written questions and answers | Tabular QA is already benchmarked at scale; do not claim to introduce tabular data evaluation. |
| InsightBench (2025) | Business analytics and multi-step insight generation across 100 datasets | Curated insights, summaries and actionable recommendations; LLM-based evaluation | End-to-end business analytics and reporting are already studied. |
| DABstep (2025) | 450+ realistic, multi-step data-agent tasks using structured and unstructured sources | Automatic factoid correctness checks and agent baselines | Multi-step reasoning, code-based analysis and objective answer checking are established directions. |
| DSAEval (2026) | 641 real-world data-science problems across 285 datasets and multiple domains | Multi-query interaction and multidimensional assessment of reasoning, code and results | Broad data-science workflow coverage is already being pursued. |
| DataClaw (2026) | Exploratory analysis on noisy real-world records across domains | Intermediate milestones for process-level evaluation | Process and partial-progress evaluation are not new in themselves. |
| DSAgentBench (2026) | 275 end-to-end data-science tasks in real computer environments | Deterministic checks of analytical correctness, visual outputs and model performance | Real-computer interaction and end-to-end evaluation are already covered by recent work. |

## 3. What we must not claim

DataFlowBench must not claim to be:
- the first benchmark for data-analysis agents;
- the first end-to-end data-analysis or data-science benchmark;
- the first benchmark with automatic or deterministic scoring;
- the first benchmark to inspect intermediate progress or artifacts.

These claims are contradicted by the related work listed above.

## 4. A narrower, testable direction

A candidate contribution is a **transparent, artifact-oriented evaluation protocol for structured business-analytics workflows**.

The focus would be on making each stage auditable through explicit, machine-checkable artifacts and constraints, rather than relying only on a final answer or an opaque holistic score. Candidate artifacts include:
- profiling summaries and schema/missingness checks;
- cleaned tables plus row-level transformation accounting;
- analysis outputs with explicit filters and aggregation definitions;
- chart specifications with data and encoding checks;
- reports whose numerical claims link to computed evidence and whose limitations are checked.

This is a research direction, not yet a demonstrated novelty claim. Existing benchmarks may overlap with parts of it. A deeper paper review and direct comparison of evaluator designs are required before asserting a gap.

## 5. Revised research question (working version)

**How can a transparent, artifact-based evaluation protocol measure correctness, data integrity, and evidence traceability across structured business-analytics workflows, and what failures are missed when evaluation considers only final answers?**

## 6. Work required to substantiate the contribution

1. Review the full papers and released evaluation code for the related benchmarks, not just abstracts.
2. Build a feature-by-feature comparison using verified paper details.
3. Define the artifacts required at each DataFlowBench task stage.
4. Add adversarial and edge-case variants (for example, misleading status values, duplicate records, missing categories, and conflicting totals).
5. Validate reference answers independently and test the evaluators against intentionally faulty submissions.
6. Measure inter-rater agreement for any human-judged reporting criteria; keep subjective judgments separate from deterministic checks.
7. Run controlled, repeated agent experiments only after the task suite and evaluators are stable.

## 7. Preliminary references

- DataBench: https://lrec.elra.info/lrec2024-main-1179
- InsightBench: https://arxiv.org/abs/2407.06423
- DABstep: https://arxiv.org/abs/2506.23719
- DSAEval: https://arxiv.org/abs/2601.13591
- DataClaw: https://arxiv.org/abs/2605.02503
- DSAgentBench: https://aclanthology.org/2026.emnlp-main.107/

## 8. Research integrity note

This repository is an early prototype with small illustrative synthetic datasets. The proposed positioning above is provisional. No novelty, benchmark validity, evaluator reliability, or comparative agent performance has yet been established. Any final fellowship proposal must describe completed work separately from planned work.
