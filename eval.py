"""Scores MeetMind's extraction on labelled transcripts. Usage: python eval.py"""
import json, time
from pathlib import Path


def score(expected, optional, found):
    """Return (matched, extra, field_hits) for one transcript."""
    left = list(found)
    matched, hits = 0, {"owner": 0, "deadline": 0, "status": 0}
    for want in expected:
        item = next((i for i in left if want["keyword"] in i["task"].lower()), None)
        if item is None:
            continue
        left.remove(item)
        matched += 1
        hits["owner"] += item["owner"].lower() == want["owner"].lower()
        hits["deadline"] += any(d.lower() in item["deadline"].lower() for d in want["deadline"])
        hits["status"] += item["status"] == want["status"]
    extra = [i for i in left if not any(k in i["task"].lower() for k in optional)]
    return matched, len(extra), hits


def main():
    import main as meetmind  # your pipeline
    cases = json.loads(Path("eval_cases.json").read_text(encoding="utf-8"))
    total = matched = extra = 0
    hits = {"owner": 0, "deadline": 0, "status": 0}
    for case in cases:
        transcript = [{"id": n, "start": 0, "end": 0, "text": t} for n, t in enumerate(case["lines"], 1)]
        found = meetmind.extract(transcript)["action_items"]
        m, e, h = score(case["tasks"], case.get("optional", []), found)
        total += len(case["tasks"])
        matched += m
        extra += e
        for key in hits:
            hits[key] += h[key]
        ok = m == len(case["tasks"]) and e == 0 and all(v == m for v in h.values())
        print(f"{'PASS' if ok else 'FAIL'}  {case['name']}")
        if not ok:
            print(json.dumps(found, indent=2))
        time.sleep(5)  # stay within free-tier rate limits

    print(f"\nTranscripts: {len(cases)}   Expected tasks: {total}")
    print(f"Precision: {matched / max(matched + extra, 1):.0%}")
    print(f"Recall:    {matched / max(total, 1):.0%}")
    for key, value in hits.items():
        print(f"{key.title()} accuracy (on matched tasks): {value / max(matched, 1):.0%}")


if __name__ == "__main__":
    main()
