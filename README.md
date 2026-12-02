# LLM Evaluation

A small LLM evaluation harness. A case passes when the answer contains every expected keyword.

People look this up as `llm evaluation harness github` when they want source code they can run, read, and change.

## Features

- Each case has a question, an answer, and keywords.
- A pass needs every keyword.
- The report has a pass rate.
- An empty suite is rejected.

## Quick start

```bash
python llm_evaluation.py
python test_llm_evaluation.py
```

## Example

```python
from llm_evaluation import evaluate
print(evaluate([{"answer": "The refund takes five days", "keywords": ["refund", "days"]}])["pass_rate"])
```

## How it fits together

evaluate() is the table you save after you point a local model at the questions.

## Limits

You supply the model answers. The harness only scores them.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
