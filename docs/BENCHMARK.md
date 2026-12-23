# Measurement and verification

## Synthetic examples

The recorded counts are from the original ZTSpec v0.1 frozen fixtures, using both o200k_base and cl100k_base. Each variant is counted as its exact instruction followed by two newlines, the literal string DATA:, a newline and an identical synthetic task input.

The included benchmark.py reproduces the reference values with Python tiktoken 0.12.0. The public demo shows these stored values; it does not tokenize arbitrary input.

## Regression record

On 23 December 2026, the private existing prototype was retested using Node 24.24.0 and its existing language test suite. Result: **10 passed, 0 failed**. The checks covered three task-contract round trips, each task's tokenizer counts, multilingual independent references, rejection of unsupported or altered instructions, format validation and reviewed adapter behavior. These are functional checks, not live AI quality evaluations. The public repository does not contain the private test harness or core implementation.

## Limitation

No LLM generation was performed for these three recorded comparisons. Count reductions are not guaranteed to preserve output accuracy. No live monetary savings, performance superiority or novelty are asserted. API framing, output/reasoning tokens, cache, retries, infrastructure and evaluation costs are excluded.

## Next evaluation

Freeze a representative test dataset before testing. Record baseline and candidate quality with blind rubric-based evaluation, response schema validity, actual provider usage, latency and unit costs. Calculate total cost per correct completion; reject candidates that materially damage correctness or safety. Report results including failures and confidence intervals.
