"""Score answers against required keywords."""
from __future__ import annotations

def evaluate(cases: list[dict]) -> dict:
    if not cases:
        raise ValueError("cases required")
    passed = 0
    misses = []
    for index, case in enumerate(cases):
        answer = str(case.get("answer", "")).lower()
        keywords = [str(word).lower() for word in case.get("keywords") or []]
        if not answer.strip() or not keywords:
            raise ValueError("answer and keywords required")
        if all(word in answer for word in keywords):
            passed += 1
        else:
            misses.append(index)
    return {"pass_rate": passed / len(cases), "misses": misses}

def main() -> None:
    print(evaluate([{"answer": "The refund takes five days", "keywords": ["refund", "days"]}]))

if __name__ == "__main__":
    main()
