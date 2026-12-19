import requests
import json
from pathlib import Path
from decimal import Decimal, getcontext
from datetime import datetime, timezone

getcontext().prec = 90

RPC = "https://ethereum-rpc.publicnode.com"

TOKEN = "0x19623909EaC8E64eeB147283Ced945EB23B15C36"

SLOT = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"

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


# Verify Ethereum mainnet
chain_id = int(rpc("eth_chainId", []), 16)

assert chain_id == 1, "Wrong network"

block = rpc("eth_getBlockByNumber", ["latest", False])

BLOCK = block["number"]
BLOCK_NUMBER = int(BLOCK, 16)


def call(selector):
    return rpc(
        "eth_call",
        [{"to": TOKEN, "data": selector}, BLOCK]
    )


def decode_string(value):
    raw = bytes.fromhex(value[2:])

    if len(raw) == 32:
        return raw.rstrip(b"\x00").decode("utf-8")

    offset = int.from_bytes(raw[:32], "big")
    length = int.from_bytes(
        raw[offset:offset + 32], "big"
    )

    return raw[
        offset + 32:offset + 32 + length
    ].decode("utf-8")


# ERC-20 reads
name = decode_string(call("0x06fdde03"))
symbol = decode_string(call("0x95d89b41"))
decimals = int(call("0x313ce567"), 16)
supply = int(call("0x18160ddd"), 16)

# Contract bytecode
code = rpc("eth_getCode", [TOKEN, BLOCK])

# EIP-1967 implementation slot
implementation = rpc(
    "eth_getStorageAt",
    [TOKEN, SLOT, BLOCK]
)

# Optional pause-state read
try:
    paused_raw = int(call("0x5c975abb"), 16)
    paused = bool(paused_raw) if paused_raw in (0, 1) else None
    paused_error = None

except Exception as error:
    paused = None
    paused_error = str(error)


# Recheck block hash
block_check = rpc(
    "eth_getBlockByNumber",
    [BLOCK, False]
)

assert block_check["hash"] == block["hash"]


summary = {
    "retrieved_at_utc":
        datetime.now(timezone.utc).isoformat(),

    "rpc": RPC,
    "chain_id": chain_id,
    "block_number": BLOCK_NUMBER,
    "block_hash": block["hash"],

    "block_timestamp_utc":
        datetime.fromtimestamp(
            int(block["timestamp"], 16),
            timezone.utc
        ).isoformat(),

    "official_contract": TOKEN,

    "official_source":
        "https://qivalis.eu/trust-center/smart-contract-list",

    "name": name,
    "symbol": symbol,
    "decimals": decimals,

    "total_supply_raw": str(supply),

    "total_supply": str(
        Decimal(supply) / Decimal(10**decimals)
    ),

    "contract_code_bytes": len(bytes.fromhex(code[2:])),

    "eip1967_implementation_slot": implementation,

    "implementation_address":
        "0x" + implementation[-40:]
        if int(implementation, 16) != 0
        else None,

    "paused": paused,
    "paused_read_error": paused_error
}

filename = DATA / f"eurqi_snapshot_block_{BLOCK_NUMBER}.json"

filename.write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print(json.dumps(summary, indent=2))
print(f"\nSaved: {filename}")