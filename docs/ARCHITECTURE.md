# Architecture and development roadmap

## Design intent

ZeTaTok targets integration with existing AI applications through an optional review-controlled adapter, rather than requiring migration to a new model provider. The structured task contract defines task type, source, output format and constraints. The prototype supports classification, extraction and summarization only.

| Layer | Role |
|---|---|
| Application | Supplies the original request and task data |
| Contract parser | Validates recognized task fields, rejects ambiguous or unsupported inputs |
| Candidate generation | Compares alternative task representations |
| Token measurement | Uses the exact intended tokenizer, not character length |
| Review gate | Requires quality validation and explicit approval before replacement |
| Provider | Continues receiving requests through the existing client |
| Evaluation | Compares quality, latency, usage and total cost |

A canonical task contract is not necessarily the shortest provider instruction. The language is a representation for analysis and compilation. Existing prompts must pass through unchanged if unsupported, edited, unreviewed or not demonstrably shorter. No production deployment is asserted.

## Roadmap

1. Expand controlled task vocabulary and publish a stable grammar after IP review.
2. Create independent held-out datasets covering normal, ambiguous, multilingual and adversarial tasks.
3. Test instruction preservation, schema validity, factual accuracy and human-reviewed quality against original prompts and strong existing baselines.
4. Measure net monetary savings per correct completed task, accounting for outputs, retries, cache, evaluation and compute.
5. Add version-pinned provider integrations, tenant isolation, audit logs and rollback. Conduct a security/privacy review.
6. Run opt-in customer pilots before making commercial claims.

## Scope of this repository

Public demonstration and methodology, not the private compiler, commercial engine, API gateway, credentials or customer data. No claims of patentability or commercial readiness.
