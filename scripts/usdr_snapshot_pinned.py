import requests
import json
from pathlib import Path
from decimal import Decimal, getcontext
from datetime import datetime, timezone

getcontext().prec = 60

RPC = "https://mainnet-rpc.rayls.com"

ESC = "0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2"
USDCE = "0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001"
USDR = "0x0000000000000000000000000000000000000400"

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
    result = response.json()

    if "error" in result:
        raise RuntimeError(result["error"])

    return result["result"]


# Verify network
chain_id = int(rpc("eth_chainId", []), 16)

assert chain_id == 72957, "Wrong chain ID"

# Pin all reads to one block
block = rpc("eth_getBlockByNumber", ["latest", False])

BLOCK = block["number"]
BLOCK_NUMBER = int(BLOCK, 16)

timestamp = datetime.fromtimestamp(
    int(block["timestamp"], 16),
    timezone.utc
)


def read(address, selector):
    return int(
        rpc(
            "eth_call",
            [{"to": address, "data": selector}, BLOCK]
        ),
        16
    )


# Verify decimals
usdce_decimals = read(USDCE, "0x313ce567")
usdr_decimals = read(USDR, "0x313ce567")

assert usdce_decimals == 6
assert usdr_decimals == 18

# Contract reads
balance = read(
    USDCE,
    "0x70a08231" + ESC[2:].lower().rjust(64, "0")
)

supply = read(USDR, "0x18160ddd")

circulating = read(ESC, "0x2f4f83af")

required = read(ESC, "0x6d0dc771")

surplus = read(ESC, "0xb6739070")

# Exact calculations
balance_value = Decimal(balance) / Decimal(10**6)
supply_value = Decimal(supply) / Decimal(10**18)

ratio = (
    balance_value / supply_value * 100
    if supply else None
)

# Confirm sampled block has not changed
block_check = rpc("eth_getBlockByNumber", [BLOCK, False])

assert block_check["hash"] == block["hash"], "Block hash changed"

summary = {
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "chain_id": chain_id,
    "block_number": BLOCK_NUMBER,
    "block_hash": block["hash"],
    "block_timestamp_utc": timestamp.isoformat(),

    "usdce_decimals": usdce_decimals,
    "usdr_decimals": usdr_decimals,

    "usdce_balance_raw": str(balance),
    "usdr_supply_raw": str(supply),
    "circulating_usdr_raw": str(circulating),
    "required_usdce_backing_raw": str(required),
    "withdrawable_surplus_raw": str(surplus),

    "usdce_balance": str(balance_value),
    "usdr_total_supply": str(supply_value),
    "circulating_usdr": str(
        Decimal(circulating) / Decimal(10**18)
    ),
    "required_usdce_backing": str(
        Decimal(required) / Decimal(10**6)
    ),
    "withdrawable_surplus": str(
        Decimal(surplus) / Decimal(10**6)
    ),

    "escrow_to_supply_ratio_percent": str(ratio),

    "circulating_matches_supply": circulating == supply,

    "required_matches_supply_truncated":
        required == supply // 10**12,

    "surplus_matches_balance_minus_required":
        surplus == balance - required
}

filename = DATA / f"usdr_snapshot_block_{BLOCK_NUMBER}.json"

filename.write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print(json.dumps(summary, indent=2))
print(f"\nSaved: {filename}")