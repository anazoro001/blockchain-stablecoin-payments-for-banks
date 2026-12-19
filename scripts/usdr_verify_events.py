import requests
import json
import time
from pathlib import Path
from decimal import Decimal
from datetime import datetime, timezone

BASE = "https://explorer.rayls.com/api/v2"

ESC = "0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2".lower()
USDCE = "0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001".lower()
USDR = "0x0000000000000000000000000000000000000400".lower()

ZERO = "0x" + "0" * 40

TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"

DATA = Path("data")
LOGS = DATA / "explorer_transaction_logs"
LOGS.mkdir(parents=True, exist_ok=True)

session = requests.Session()

incoming = json.loads(
    (DATA / "escrow_incoming.json").read_text(encoding="utf-8")
)

outgoing = json.loads(
    (DATA / "escrow_outgoing.json").read_text(encoding="utf-8")
)

def get_logs(tx):
    items = []
    pages = []
    params = {}
    seen = set()

    while True:
        response = session.get(
            f"{BASE}/transactions/{tx}/logs",
            params=params,
            timeout=30
        )

        response.raise_for_status()
        result = response.json()

        pages.append(result)
        items.extend(result["items"])

        cursor = result.get("next_page_params")

        if not cursor:
            break

        key = json.dumps(cursor, sort_keys=True)

        if key in seen:
            raise RuntimeError("Repeated pagination cursor")

        seen.add(key)
        params = cursor

    (LOGS / f"{tx}.json").write_text(
        json.dumps(pages, indent=2),
        encoding="utf-8"
    )

    return items


def decode_transfers(logs):
    transfers = []

    for log in logs:
        topics = log.get("topics") or []

        if len(topics) < 3:
            continue

        if str(topics[0]).lower() != TRANSFER:
            continue

        token = log["address"]["hash"].lower()

        if token not in (USDCE, USDR):
            continue

        transfers.append({
            "token": token,
            "from": "0x" + topics[1][-40:].lower(),
            "to": "0x" + topics[2][-40:].lower(),
            "raw_amount": int(log["data"], 16)
        })

    return transfers


# Group escrow flows by transaction hash
expected = {}

for direction, entries in [
    ("incoming", incoming),
    ("outgoing", outgoing)
]:
    for item in entries:
        tx = item["tx"]

        entry = expected.setdefault(tx, {
            "incoming": 0,
            "outgoing": 0,
            "block": item["block"]
        })

        entry[direction] += int(item["raw_amount"])


results = []

for i, (tx, expected_flow) in enumerate(expected.items(), 1):

    try:
        logs = get_logs(tx)
        transfers = decode_transfers(logs)

        usdce_in = sum(
            t["raw_amount"] for t in transfers
            if t["token"] == USDCE and t["to"] == ESC
        )

        usdce_out = sum(
            t["raw_amount"] for t in transfers
            if t["token"] == USDCE and t["from"] == ESC
        )

        usdr_minted = sum(
            t["raw_amount"] for t in transfers
            if t["token"] == USDR and t["from"] == ZERO
        )

        usdr_burned = sum(
            t["raw_amount"] for t in transfers
            if t["token"] == USDR
            and t["from"] == ESC
            and t["to"] == ZERO
        )

        flow_match = (
            usdce_in == expected_flow["incoming"]
            and usdce_out == expected_flow["outgoing"]
        )

        mint_match = (
            usdr_minted == expected_flow["incoming"] * 10**12
            if expected_flow["incoming"] > 0
            else None
        )

        burn_match = (
            usdr_burned == expected_flow["outgoing"] * 10**12
            if expected_flow["outgoing"] > 0
            else None
        )

        row = {
            "tx": tx,
            "block": expected_flow["block"],
            "usdce_in_raw": usdce_in,
            "usdce_out_raw": usdce_out,
            "usdr_minted_raw": usdr_minted,
            "usdr_burned_raw": usdr_burned,
            "flow_match": flow_match,
            "mint_match": mint_match,
            "burn_match": burn_match
        }

        results.append(row)

        print(
            f"[{i}/{len(expected)}] {tx[:12]}... "
            f"Flow={flow_match} "
            f"Mint={mint_match} "
            f"Burn={burn_match}"
        )

    except Exception as error:
        results.append({
            "tx": tx,
            "error": str(error)
        })

        print(f"[{i}] ERROR: {tx} | {error}")

    time.sleep(0.3)


summary = {
    "source": BASE,
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "unique_transactions": len(expected),
    "flow_matches": sum(
        r.get("flow_match") is True for r in results
    ),
    "mint_matches": sum(
        r.get("mint_match") is True for r in results
    ),
    "burn_matches": sum(
        r.get("burn_match") is True for r in results
    ),
    "mint_mismatches": sum(
        r.get("mint_match") is False for r in results
    ),
    "burn_mismatches": sum(
        r.get("burn_match") is False for r in results
    ),
    "errors": sum("error" in r for r in results)
}

(DATA / "usdr_event_matches.json").write_text(
    json.dumps(results, indent=2),
    encoding="utf-8"
)

(DATA / "usdr_event_summary.json").write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print("\n=== EVENT VERIFICATION SUMMARY ===")
print(json.dumps(summary, indent=2))