# ZeTaTok

**Token-efficient AI prompting — research and development project**

ZeTaTok (Zero + Takai + Token, a coined English–Japanese name) explores a compact, structured prompting language and a model-aware compilation approach to reducing unnecessary input tokens. The intended outcome is lower AI usage cost while preserving task requirements and minimizing integration changes.

**Project owner:** Aslesha M  
**Stage:** Research prototype, December 2026  
**Public repository:** College and portfolio showcase; not a production release.

## Problem

Enterprise applications often send repetitive, verbose natural-language instructions to AI APIs. Shortening those instructions safely is difficult: fewer characters do not always mean fewer tokens, and an omitted instruction can degrade output quality or security.

## Proposed solution

ZeTaTok represents supported tasks as explicit contracts, compares candidate prompt encodings using model-compatible token counts, and proposes a reviewed replacement only when it is smaller. Existing applications can retain their provider, model, API client and request settings. Unsupported or unapproved requests should remain unchanged.

## Try the demonstration

1. Download the repository using **Code → Download ZIP**, then extract it.
2. Open `index.html` in a modern browser. Select a synthetic classification, extraction, or summarization example.
3. Compare the original instruction, structured contract, proposed compact instruction and recorded tokenizer results. No API key, account, installation or paid service is needed.

The showcase contains a fixed-sample demonstration, not the unrestricted language converter or production compiler. Its token measurements are drawn from the previously implemented ZTSpec v0.1 research prototype, retested on 23 December 2026. See [benchmark methodology](docs/BENCHMARK.md).

## Illustrative contract

```text
zt 1
task summarize
source meeting
bullets 3
include decisions,action_items
output bullets
facts given
```

The contract is an intermediate representation, not a promise that arbitrary language models inherently understand a new syntax. The compiler can render different candidate natural-language or structured instructions for evaluation.

## Recorded input-token comparison

Synthetic samples using the o200k_base encoding, including identical task data and delimiters:

| Task | Original | Shortest candidate | Input text reduction |
|---|---:|---:|---:|
| Classification | 55 | 38 | 30.9% |
| Information extraction | 70 | 54 | 22.9% |
| Meeting summarization | 37 | 36 | 2.7% |

These are three predetermined examples, not an average enterprise saving. The counts exclude API message framing, output tokens, reasoning, caching, retries, evaluation and infrastructure costs. **Live model quality and net monetary savings have not yet been established.** The shortest candidate is not necessarily safe to deploy.

## Architecture

```mermaid
flowchart LR
    A[Existing application] --> B[Optional review layer]
    B --> C[Supported task contract]
    C --> D[Candidate token comparison]
    D --> E{Quality approval?}
    E -->|Yes| F[Existing AI provider]
    E -->|No or unsupported| G[Original request]
    G --> F
    F --> H[Usage and quality measurement]
```

## Development status

- Implemented in the private research prototype: controlled English conversion, parsing, syntax validation, candidate rendering, tokenizer counting and exact-match request adapter.
- Retested: ten language-specific automated checks passed, including multilingual tokenizer fixtures and fail-closed behavior.
- Public showcase: three fixed examples, browser demo, recorded counts, reproducibility script and development documentation.
- Pending: held-out quality evaluation across providers, production integration, verified live cost savings, privacy/security review and commercialization.

See [architecture and roadmap](docs/ARCHITECTURE.md).

## Reproduce the token counts

```bash
python -m pip install tiktoken==0.12.0
python benchmark.py
```

The pinned package may download tokenizer vocabulary on first use. It performs token counting locally; no model generation or paid API call is made. The browser demonstration uses frozen measurements.

## Related work

This project builds on a research area that already includes prompt compression and language-model programming: [LLMLingua](https://github.com/microsoft/LLMLingua), [LMQL](https://github.com/eth-sri/lmql) and [tiktoken](https://github.com/openai/tiktoken). Scientific novelty, patentability and commercial superiority are not claimed. The private engine and unrelated product modules are intentionally not included in this public showcase.

## Repository files

- `index.html` — offline example viewer
- `examples.json` — synthetic examples and frozen measurements
- `benchmark.py` — independent tokenizer count reproduction
- `docs/ARCHITECTURE.md` — system design and research roadmap
- `docs/BENCHMARK.md` — methodology, limitations and test record

No open-source licensing grant is made by this showcase; third-party projects retain their own licenses.
