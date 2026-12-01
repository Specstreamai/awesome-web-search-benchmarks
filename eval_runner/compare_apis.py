#!/usr/bin/env python3
"""Compare web search APIs side by side on your own queries, with your own keys.

Providers: SpecStream, Exa, Tavily, Brave Search, Google Custom Search.
A provider whose key is not set in the environment is skipped.

    export SPECSTREAM_API_KEY=...
    python compare_apis.py --queries queries.example.jsonl --out results.json

Standard library only. Python 3.9+.
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

TIMEOUT = 30
USER_AGENT = "compare-apis/1.0"


def _call(url: str, headers: dict, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json", **headers}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _hit(title, url, snippet) -> dict:
    return {"title": title or "", "url": url or "", "snippet": snippet or ""}


def specstream(q: str, n: int) -> list[dict]:
    qs = urllib.parse.urlencode({"q": q, "num": n, "speed": "fast"})
    reply = _call(
        "https://api.specstream.ai/v1/web-search?" + qs,
        {"Authorization": "Bearer " + os.environ["SPECSTREAM_API_KEY"]},
    )
    return [_hit(s.get("title"), s.get("url"), s.get("snippet")) for s in reply["data"].get("sources", [])]


def exa(q: str, n: int) -> list[dict]:
    reply = _call(
        "https://api.exa.ai/search",
        {"x-api-key": os.environ["EXA_API_KEY"]},
        # contents.text asks Exa for page text, so the hit check sees more than titles
        {"query": q, "numResults": n, "contents": {"text": {"maxCharacters": 500}}},
    )
    return [_hit(r.get("title"), r.get("url"), r.get("text") or r.get("summary")) for r in reply.get("results", [])]


def tavily(q: str, n: int) -> list[dict]:
    reply = _call(
        "https://api.tavily.com/search",
        {"Authorization": "Bearer " + os.environ["TAVILY_API_KEY"]},
        {"query": q, "max_results": n},
    )
    return [_hit(r.get("title"), r.get("url"), r.get("content")) for r in reply.get("results", [])]


def brave(q: str, n: int) -> list[dict]:
    qs = urllib.parse.urlencode({"q": q, "count": n})
    reply = _call(
        "https://api.search.brave.com/res/v1/web/search?" + qs,
        {"X-Subscription-Token": os.environ["BRAVE_API_KEY"]},
    )
    results = reply.get("web", {}).get("results", [])
    return [_hit(r.get("title"), r.get("url"), r.get("description")) for r in results]


def google_cse(q: str, n: int) -> list[dict]:
    qs = urllib.parse.urlencode(
        {"key": os.environ["GOOGLE_API_KEY"], "cx": os.environ["GOOGLE_CSE_ID"], "q": q, "num": min(n, 10)}
    )
    reply = _call("https://www.googleapis.com/customsearch/v1?" + qs, {})
    return [_hit(r.get("title"), r.get("link"), r.get("snippet")) for r in reply.get("items", [])]


# name -> (function, environment variables it needs, list price in USD per 1,000 searches)
PROVIDERS = {
    "specstream": (specstream, ["SPECSTREAM_API_KEY"], 1.00),
    "exa": (exa, ["EXA_API_KEY"], 7.00),
    "tavily": (tavily, ["TAVILY_API_KEY"], 8.00),
    "brave": (brave, ["BRAVE_API_KEY"], 5.00),
    "google_cse": (google_cse, ["GOOGLE_API_KEY", "GOOGLE_CSE_ID"], 5.00),
}


def _host_path(url: str) -> str:
    p = urllib.parse.urlsplit(url)
    host = p.netloc.lower()
    host = host[4:] if host.startswith("www.") else host
    return host + p.path.rstrip("/")


def load_queries(path: str) -> list[dict]:
    queries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            queries.append(json.loads(line) if line.startswith("{") else {"q": line})
    return queries


def run(queries: list[dict], names: list[str], n: int) -> dict:
    out = {name: [] for name in names}
    for item in queries:
        q, expect = item["q"], (item.get("expect") or "").lower()
        for name in names:
            fn = PROVIDERS[name][0]
            started = time.perf_counter()
            try:
                hits, error = fn(q, n), None
            except urllib.error.HTTPError as e:
                hits, error = [], "HTTP %s" % e.code
            except Exception as e:  # network errors, timeouts, bad JSON
                hits, error = [], type(e).__name__
            seconds = time.perf_counter() - started
            found = None
            if expect:
                found = any(expect in (h["title"] + " " + h["snippet"] + " " + h["url"]).lower() for h in hits)
            out[name].append(
                {"q": q, "seconds": round(seconds, 3), "results": len(hits), "hit": found, "error": error,
                 "urls": [h["url"] for h in hits]}
            )
            print("  %-11s %6.2fs  %2d results  %s  %s" % (
                name, seconds, len(hits), {True: "hit", False: "miss", None: "-"}[found], error or ""), file=sys.stderr)
    return out


def summarize(out: dict, names: list[str]) -> list[dict]:
    rows = []
    ours = out.get("specstream")
    for name in names:
        calls = out[name]
        ok = [c for c in calls if not c["error"]]
        judged = [c for c in ok if c["hit"] is not None]
        secs = sorted(c["seconds"] for c in ok)
        overlap = None
        if ours and name != "specstream":
            shares = []
            for mine, theirs in zip(ours, calls):
                a = {_host_path(u) for u in mine["urls"]}
                b = {_host_path(u) for u in theirs["urls"]}
                if a and b:
                    shares.append(len(a & b) / len(b))
            overlap = round(100 * statistics.mean(shares), 1) if shares else None
        rows.append({
            "provider": name,
            "calls": len(calls),
            "errors": len(calls) - len(ok),
            "p50_s": round(statistics.median(secs), 2) if secs else None,
            "p95_s": round(secs[max(0, int(round(0.95 * len(secs))) - 1)], 2) if secs else None,
            "avg_results": round(statistics.mean(c["results"] for c in ok), 1) if ok else None,
            "hit_rate_pct": round(100 * sum(c["hit"] for c in judged) / len(judged), 1) if judged else None,
            "overlap_with_specstream_pct": overlap,
            "list_usd_per_1k": PROVIDERS[name][2],
        })
    return rows


def print_table(rows: list[dict]) -> None:
    cols = ["provider", "calls", "errors", "p50_s", "p95_s", "avg_results", "hit_rate_pct",
            "overlap_with_specstream_pct", "list_usd_per_1k"]
    print("| " + " | ".join(cols) + " |")
    print("|" + "---|" * len(cols))
    for r in rows:
        print("| " + " | ".join("-" if r[c] is None else str(r[c]) for c in cols) + " |")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--queries", required=True, help="JSONL file, one {\"q\": ..., \"expect\": ...} per line, or plain text lines")
    ap.add_argument("--providers", default=",".join(PROVIDERS), help="comma-separated subset of: " + ", ".join(PROVIDERS))
    ap.add_argument("--num", type=int, default=10, help="results per query (default 10)")
    ap.add_argument("--out", help="write every call and the summary to this JSON file")
    args = ap.parse_args()

    names = []
    for name in [p.strip() for p in args.providers.split(",") if p.strip()]:
        if name not in PROVIDERS:
            ap.error("unknown provider: " + name)
        missing = [v for v in PROVIDERS[name][1] if not os.environ.get(v)]
        if missing:
            print("skipping %s: set %s" % (name, ", ".join(missing)), file=sys.stderr)
        else:
            names.append(name)
    if not names:
        print("no provider has its key set", file=sys.stderr)
        return 2

    queries = load_queries(args.queries)
    print("%d queries x %d providers" % (len(queries), len(names)), file=sys.stderr)
    out = run(queries, names, args.num)
    rows = summarize(out, names)
    print_table(rows)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump({"summary": rows, "calls": out}, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
