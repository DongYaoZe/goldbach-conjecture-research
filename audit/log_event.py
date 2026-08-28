from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(description="Append one auditable event to ACTIVITY.jsonl")
    p.add_argument("kind")
    p.add_argument("detail")
    p.add_argument("--actor", default="parent")
    p.add_argument("--data", default=None, help="optional JSON object")
    args = p.parse_args()

    root = Path(__file__).resolve().parents[1]
    payload = {
        "ts": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "actor": args.actor,
        "kind": args.kind,
        "detail": args.detail,
    }
    if args.data:
        payload["data"] = json.loads(args.data)
    with (root / "audit" / "ACTIVITY.jsonl").open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
