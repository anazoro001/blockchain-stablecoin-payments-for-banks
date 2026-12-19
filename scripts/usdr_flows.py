#!/usr/bin/env python3
"""Usage:
  python usdr_flows.py logs <FROM_BLOCK> [TO_BLOCK|latest]
  python usdr_flows.py receipts hashes.txt"""
import sys, requests
RPC   = "https://mainnet-rpc.rayls.com"
ESC   = "0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2"
USDCE = "0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001"
USDR  = "0x0000000000000000000000000000000000000400"
TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
DEC = {USDCE.lower(): 6, USDR.lower(): 18}

def rpc(m, p):
    j = requests.post(RPC, json={"jsonrpc":"2.0","id":1,"method":m,"params":p},
                      timeout=60).json()
    if "error" in j: raise RuntimeError(j["error"])
    return j["result"]

pad = lambda a: "0x" + a[2:].lower().rjust(64, "0")

def logs(topics, a, b):
    try:
        return rpc("eth_getLogs", [{"address": USDCE, "topics": topics,
                   "fromBlock": hex(a), "toBlock": hex(b)}])
    except Exception:
        if b <= a: raise
        m = (a + b) // 2
        return logs(topics, a, m) + logs(topics, m + 1, b)

def flows(frm, to):
    for label, topics in (("IN ", [TRANSFER, None, pad(ESC)]),
                          ("OUT", [TRANSFER, pad(ESC)])):
        got, start = [], frm
        while start <= to:
            end = min(start + 50000, to)
            got += logs(topics, start, end); start = end + 1
        tot = sum(int(l["data"], 16) for l in got)
        print(f"{label}: {len(got)} transfers, total {tot/1e6:,.6f} USDC.e")
        open(f"usdce_{label.strip().lower()}_hashes.txt", "w").write(
            "\n".join(sorted({l['transactionHash'] for l in got})))

def receipts(path):
    for h in [x.strip() for x in open(path) if x.strip()]:
        r = rpc("eth_getTransactionReceipt", [h])

        if r is None:
            print(f"{h}: receipt unavailable")
            continue

        print(f"\n{h}  block {int(r['blockNumber'], 16)}  status {r['status']}")

        for l in r["logs"]:
            t = l["topics"]

            if len(t) == 3 and t[0] == TRANSFER:
                tok = l["address"].lower()
                d = DEC.get(tok)
                amt = int(l["data"], 16)

                if d is not None:
                    print(
                        f"  {tok[:10]}...  "
                        f"from 0x{t[1][-40:]}  "
                        f"to 0x{t[2][-40:]}  "
                        f"{amt / 10**d:,.6f}"
                    )
                else:
                    print(f"  {tok}  raw {amt}")

if sys.argv[1] == "logs":
    to = int(rpc("eth_blockNumber", []), 16) if len(sys.argv) < 4 or sys.argv[3] == "latest" else int(sys.argv[3])
    flows(int(sys.argv[2]), to)
else:
    receipts(sys.argv[2])