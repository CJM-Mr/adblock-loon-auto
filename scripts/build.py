#!/usr/bin/env python3
"""Fetch the upstream Loon Lite adblock list and emit an inline module.

Upstream: https://github.com/217heidai/adblockfilters (dist branch, every 8h)
Output:   adblock-loon-lite.module, ready to paste into an app's module URL field.
"""

import pathlib
import sys
import time
import urllib.request

UPSTREAM = "https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockloonlite.list"
OUTPUT = pathlib.Path(__file__).resolve().parent.parent / "adblock-loon-lite.module"
MIN_RULES = 4000


def fetch(url: str) -> str:
    last_err = None
    for attempt in range(1, 4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "adblock-loon-auto/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8")
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            print(f"fetch attempt {attempt} failed: {exc}", file=sys.stderr)
            if attempt < 3:
                time.sleep(5 * attempt)
    raise SystemExit(f"failed to fetch upstream: {last_err}")


def parse(text: str) -> list[str]:
    rules = []
    seen = set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(",")]
        if parts[0] != "DOMAIN-SUFFIX" or len(parts) < 2 or not parts[1]:
            continue
        domain = parts[1].lower()
        if domain in seen:
            continue
        seen.add(domain)
        rules.append(domain)
    return rules


def main() -> None:
    rules = parse(fetch(UPSTREAM))
    if len(rules) < MIN_RULES:
        raise SystemExit(f"refusing to write: only {len(rules)} rules parsed (min {MIN_RULES})")

    lines = [
        "#!name=广告拦截（精简）",
        f"#!desc=由 217heidai/adblockfilters 的 Loon 精简规则自动内联生成，共 {len(rules)} 条域名，每 8 小时更新。",
        "#!author=217heidai",
        "#!homepage=https://github.com/217heidai/adblockfilters",
        "#!tag=去广告",
        "",
        "[Rule]",
    ]
    lines.extend(f"DOMAIN-SUFFIX,{d},REJECT" for d in rules)
    content = "\n".join(lines) + "\n"

    old = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else None
    if old == content:
        print(f"no changes ({len(rules)} rules)")
        return
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"wrote {OUTPUT.name}: {len(rules)} rules")


if __name__ == "__main__":
    main()
