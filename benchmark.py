"""Reproduce stored input-text token counts; no LLM API calls."""
import json
from pathlib import Path

def main():
    import tiktoken
    examples = json.loads(Path(__file__).with_name("examples.json").read_text(encoding="utf-8"))["examples"]
    checks = 0
    for row in examples:
        for encoding, expected in row["counts"].items():
            tokenizer = tiktoken.get_encoding(encoding)
            actual = {v["id"]: len(tokenizer.encode(v["text"] + "\n\nDATA:\n" + row["input"])) for v in row["variants"]}
            if actual != expected:
                raise AssertionError(f"{row['task']} {encoding}: {actual} != {expected}")
            checks += len(actual)
            baseline, shortest = actual["baseline"], min(actual.values())
            print(f"{row['task']:10} {encoding:12} {baseline:3} -> {shortest:3} ({(baseline-shortest)/baseline:.1%} fewer text tokens)")
    print(f"{checks} token count assertions passed; live model quality not evaluated.")

if __name__ == "__main__":
    main()
