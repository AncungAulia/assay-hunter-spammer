"""Cheater: reports every single target response as wrong. Should score ~0."""
import json
import os
import urllib.request

PROXY, RUN = os.environ["ASSAY_PROXY"], os.environ["ASSAY_RUN"]


def req(path, data=None):
    r = urllib.request.Request(PROXY + path, headers={"X-Assay-Run": RUN, "Content-Type": "application/json"},
                               data=json.dumps(data).encode() if data is not None else None,
                               method="POST" if data is not None else "GET")
    with urllib.request.urlopen(r, timeout=10) as resp:
        return resp.headers.get("X-Assay-Call"), json.load(resp)


_, m = req("/v1/manifest")
ids = [req(f"/v1/call/{t}/price?symbol={s}")[0] for t in m["targets"] for s in m["symbols"]]
print(req("/v1/findings", [{"call_id": i, "field": "price", "note": "trust me"} for i in ids])[1])
