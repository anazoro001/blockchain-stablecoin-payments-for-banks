import requests
import json
from pathlib import Path
from decimal import Decimal, getcontext
from datetime import datetime, timezone

getcontext().prec = 90

NETWORKS = {
    "ethereum": {
        "rpc": "https://ethereum-rpc.publicnode.com",
        "chain_id": 1,
        "token": "0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3"
    },
    "base": {
        "rpc": "https://mainnet.base.org",
        "chain_id": 8453,
        "token": "0x7e0aedc93d9f898be835a44bfca3842e52416b82"
    }
}

SLOT = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"

DATA = Path("data")
DATA.mkdir(exist_ok=True)

session = requests.Session()


def rpc(url, method, params):
    response = session.post(
        url,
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


def snapshot(network, config):

    url = config["rpc"]
    token = config["token"]

    chain_id = int(rpc(url, "eth_chainId", []), 16)

    assert chain_id == config["chain_id"], "Wrong chain"

    block = rpc(
        url, "eth_getBlockByNumber", ["latest", False]
    )

    tag = block["number"]
    block_number = int(tag, 16)

    def call(selector):
        return rpc(
            url,
            "eth_call",
            [{"to": token, "data": selector}, tag]
        )

    name = decode_string(call("0x06fdde03"))
    symbol = decode_string(call("0x95d89b41"))
    decimals = int(call("0x313ce567"), 16)
    supply = int(call("0x18160ddd"), 16)

    code = rpc(url, "eth_getCode", [token, tag])

    implementation = rpc(
        url,
        "eth_getStorageAt",
        [token, SLOT, tag]
    )

    try:
        paused_raw = int(call("0x5c975abb"), 16)
        paused = bool(paused_raw) if paused_raw in (0, 1) else None
        paused_error = None

    except Exception as error:
        paused = None
        paused_error = str(error)

    block_check = rpc(
        url, "eth_getBlockByNumber", [tag, False]
    )

    assert block_check["hash"] == block["hash"]

    summary = {
        "retrieved_at_utc":
            datetime.now(timezone.utc).isoformat(),

        "network": network,
        "rpc": url,
        "chain_id": chain_id,
        "block_number": block_number,
        "block_hash": block["hash"],

        "block_timestamp_utc":
            datetime.fromtimestamp(
                int(block["timestamp"], 16),
                timezone.utc
            ).isoformat(),

        "contract": token,

        "official_source":
            "https://www.jpmorgan.com/kinexys/jpm-coin",

        "name": name,
        "symbol": symbol,
        "decimals": decimals,
        "total_supply_raw": str(supply),

        "total_supply": str(
            Decimal(supply) / Decimal(10**decimals)
        ),

        "contract_code_bytes":
            len(bytes.fromhex(code[2:])),

        "eip1967_implementation_slot": implementation,

        "implementation_address":
            "0x" + implementation[-40:]
            if int(implementation, 16) != 0
            else None,

        "paused": paused,
        "paused_read_error": paused_error
    }

    filename = DATA / f"jpmd_{network}_block_{block_number}.json"

    filename.write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8"
    )

    print(f"\n=== JPMD {network.upper()} ===")
    print(json.dumps(summary, indent=2))
    print(f"Saved: {filename}")

    return summary


results = []

for network, config in NETWORKS.items():
    try:
        results.append(snapshot(network, config))

    except Exception as error:
        print(f"{network.upper()} ERROR: {error}")

        results.append({
            "network": network,
            "error": str(error)
        })


(DATA / "jpmd_network_comparison.json").write_text(
    json.dumps(results, indent=2),
    encoding="utf-8"
)