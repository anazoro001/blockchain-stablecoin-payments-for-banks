import requests
import json
from pathlib import Path
from decimal import Decimal
from datetime import datetime, timezone

BASE = "https://explorer.rayls.com/api/v2"

ESC = "0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2"
USDCE = "0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001"

FROM_BLOCK = 13185988

START = "2026-10-24T00:00:00"
END = "2026-12-19T00:00:00"  # Exclusive UTC boundary

DATA = Path("data")
DATA.mkdir(exist_ok=True)

session = requests.Session()

items = []
pages = []
params = {"type": "ERC-20", "token": USDCE}
seen = set()

# Retrieve all pages
while True:
    response = session.get(
        f"{BASE}/addresses/{ESC}/token-transfers",
        params=params,
        timeout=30
    )

    response.raise_for_status()
    result = response.json()

    pages.append(result)
    items.extend(result["items"])

    print(f"Page {len(pages)}: {len(result['items'])} transfers")

    cursor = result.get("next_page_params")

    if not cursor:
        break

    cursor_key = json.dumps(cursor, sort_keys=True)

    if cursor_key in seen:
        raise RuntimeError("Repeated pagination cursor")

    seen.add(cursor_key)

    params = {
        "type": "ERC-20",
        "token": USDCE,
        **cursor
    }

# Save complete explorer API responses
(DATA / "escrow_usdce_transfers_raw.json").write_text(
    json.dumps(pages, indent=2),
    encoding="utf-8"
)

incoming = []
outgoing = []
unique = set()

# Filter research period
for t in items:

    timestamp = t["timestamp"][:19]
    block = int(t["block_number"])

    if not START <= timestamp < END:
        continue

    if block < FROM_BLOCK:
        continue

    if t["token"]["address_hash"].lower() != USDCE.lower():
        continue

    if int(t["total"]["decimals"]) != 6:
        raise RuntimeError("Unexpected token decimals")

    key = (t["transaction_hash"], t["log_index"])

    if key in unique:
        continue

    unique.add(key)

    sender = t["from"]["hash"].lower()
    recipient = t["to"]["hash"].lower()

    raw = int(t["total"]["value"])

    entry = {
        "tx": t["transaction_hash"],
        "block": block,
        "block_hash": t["block_hash"],
        "log_index": t["log_index"],
        "timestamp": t["timestamp"],
        "from": sender,
        "to": recipient,
        "raw_amount": raw,
        "amount": str(Decimal(raw) / Decimal(10**6))
    }

    if sender == ESC.lower():
        outgoing.append(entry)

    if recipient == ESC.lower():
        incoming.append(entry)

incoming.sort(key=lambda t: (t["block"], t["log_index"]))
outgoing.sort(key=lambda t: (t["block"], t["log_index"]))

total_in = sum(t["raw_amount"] for t in incoming)
total_out = sum(t["raw_amount"] for t in outgoing)
net = total_in - total_out

def amount(raw):
    return str(
        (Decimal(raw) / Decimal(10**6)).quantize(
            Decimal("0.000001")
        )
    )

summary = {
    "source": BASE,
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "from_block": FROM_BLOCK,
    "start_utc": START,
    "end_utc_exclusive": END,
    "incoming_count": len(incoming),
    "outgoing_count": len(outgoing),
    "incoming_raw": total_in,
    "outgoing_raw": total_out,
    "net_raw": net,
    "incoming_usdce": amount(total_in),
    "outgoing_usdce": amount(total_out),
    "net_usdce": amount(net),
    "matches_snapshot_change": net == -1134066274
}

for filename, content in [
    ("escrow_incoming.json", incoming),
    ("escrow_outgoing.json", outgoing),
    ("escrow_flow_summary.json", summary)
]:
    (DATA / filename).write_text(
        json.dumps(content, indent=2),
        encoding="utf-8"
    )

for filename, transfers in [
    ("explorer_incoming_hashes.txt", incoming),
    ("explorer_outgoing_hashes.txt", outgoing)
]:
    (DATA / filename).write_text(
        "\n".join(dict.fromkeys(t["tx"] for t in transfers)),
        encoding="utf-8"
    )

print("\n=== EXPLORER FLOW SUMMARY ===")
print(json.dumps(summary, indent=2))