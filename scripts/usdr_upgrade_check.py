import requests
import json
from pathlib import Path
from datetime import datetime, timezone

RPC = "https://mainnet-rpc.rayls.com"
BASE = "https://explorer.rayls.com/api/v2"

ESC = "0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2"

SLOT = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"

UPGRADED = "0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b"

DATA = Path("data")
DATA.mkdir(exist_ok=True)

session = requests.Session()


def rpc(method, params):
    response = session.post(
        RPC,
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()


# Check implementation storage
current = rpc(
    "eth_getStorageAt",
    [ESC, SLOT, "latest"]
)

historical = rpc(
    "eth_getStorageAt",
    [ESC, SLOT, hex(13185987)]
)

print("Current implementation storage:")
print(json.dumps(current, indent=2))

print("\nHistorical implementation storage:")
print(json.dumps(historical, indent=2))


# Retrieve all escrow contract logs
pages = []
logs = []
params = {}
seen = set()

while True:
    response = session.get(
        f"{BASE}/addresses/{ESC}/logs",
        params=params,
        timeout=30
    )

    response.raise_for_status()
    result = response.json()

    pages.append(result)
    logs.extend(result["items"])

    print(
        f"Page {len(pages)}: "
        f"{len(result['items'])} logs"
    )

    cursor = result.get("next_page_params")

    if not cursor:
        break

    key = json.dumps(cursor, sort_keys=True)

    if key in seen:
        raise RuntimeError("Repeated pagination cursor")

    seen.add(key)
    params = cursor


# Find upgrade events
upgrades = []

for log in logs:
    topics = log.get("topics") or []

    if len(topics) < 2:
        continue

    if str(topics[0]).lower() != UPGRADED:
        continue

    upgrades.append({
        "block": log.get("block_number"),
        "timestamp": log.get("timestamp"),
        "tx": log.get("transaction_hash"),
        "implementation": "0x" + topics[1][-40:],
        "raw_log": log
    })


summary = {
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "escrow": ESC,
    "current_implementation_read": current,
    "historical_implementation_read": historical,
    "historical_block": 13185987,
    "explorer_logs_scanned": len(logs),
    "upgrade_events_found": len(upgrades),
    "upgrade_events": upgrades
}

(DATA / "escrow_contract_logs_raw.json").write_text(
    json.dumps(pages, indent=2),
    encoding="utf-8"
)

(DATA / "escrow_upgrade_summary.json").write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print("\n=== UPGRADE CHECK SUMMARY ===")
print(json.dumps(summary, indent=2))