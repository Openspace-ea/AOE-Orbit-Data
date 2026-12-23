#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch the AOE orbital-data window sample from SpaceMapper and write data/latest.json.

Uses only the Python standard library. The API token must be provided via the
SPACEMAPPER_TOKEN environment variable and must never be committed.
"""

import argparse
import json
import math
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

API_URL = "https://spacemapper.cn/cgi/orbital/aoe/list"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(REPO_ROOT, "data", "latest.json")

# SpaceMapper JSON field -> repository snapshot field
FIELD_MAP = {
    "OBJECT_NAME": "name",
    "OBJECT_ID": "objectId",
    "EPOCH": "epoch",
    "NORAD_CAT_ID": "noradId",
    "PERIOD": "period",
    "INCLINATION": "inclination",
    "PERIGEE": "perigee",
    "APOGEE": "apogee",
    "ECCENTRICITY": "eccentricity",
    "RA_OF_ASC": "raan",
}

NUMERIC_FIELDS = ("period", "inclination", "perigee", "apogee", "eccentricity", "raan")

LINKS = {
    "catalog": (
        "https://spacemapper.cn/zh-cn/satellite/orbital/search"
        "?lastUpdate=7&pageIndex=1&pageSize=20&channel=KY"
    ),
    "token_docs": "https://spacemapper.cn/help/helpinfo/603/",
    "aoe_api_docs": "https://spacemapper.cn/help/helpinfo/1613/",
}


def iso8601_z(now):
    """Return a UTC timestamp formatted as YYYY-MM-DDTHH:MM:SSZ."""
    return now.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_epoch(epoch):
    """Format the source EPOCH string as YYYY-MM-DD HH:MM:SS (no TZ conversion)."""
    if not epoch:
        return ""
    text = str(epoch).strip()
    return text[:19].replace("T", " ").strip()


def fetch_items(token, channel, last_update, timeout):
    url = "%s?channel=%s&lastUpdate=%s&format=json" % (API_URL, channel, last_update)
    req = urllib.request.Request(url)
    req.add_header("Authorization", "Bearer %s" % token)
    req.add_header("User-Agent", "OSEA-AOE-Orbit-Data/1.0")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    raw = payload
    if isinstance(raw, dict):
        for key in ("data", "items", "result", "list"):
            if isinstance(raw.get(key), list):
                raw = raw[key]
                break
    return raw if isinstance(raw, list) else []


def build_item(source, old_by_norad):
    item = {}
    for sm_field, our_field in FIELD_MAP.items():
        value = source.get(sm_field)
        if our_field == "epoch":
            item["updated"] = parse_epoch(value)
        elif value is not None:
            item[our_field] = value

    item["aoeId"] = str(source.get("NORAD_CAT_ID", item.get("noradId", "")))
    item["noradId"] = str(item.get("noradId", ""))
    item["objectId"] = str(item.get("objectId", ""))
    item["name"] = str(item.get("name", "")).strip()

    norad = item["noradId"]
    old = old_by_norad.get(norad, {}) if old_by_norad else {}
    item["launchDate"] = str(item.get("launchDate", "") or old.get("launchDate", ""))

    for field in NUMERIC_FIELDS:
        try:
            number = float(item[field])
        except (TypeError, ValueError, KeyError):
            item.pop(field, None)
            continue
        if math.isfinite(number):
            item[field] = number
        else:
            item.pop(field, None)

    if not item["name"]:
        return None
    return item


def main():
    parser = argparse.ArgumentParser(
        description="Fetch the SpaceMapper AOE window sample and write a snapshot JSON.",
    )
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output JSON path (default: data/latest.json)")
    parser.add_argument("--channel", default="KY", help="AOE channel (default: KY)")
    parser.add_argument("--last-update", default="7", help="lastUpdate window in days (default: 7)")
    parser.add_argument("--max", type=int, default=20, help="Maximum rows to keep (default: 20)")
    parser.add_argument("--timeout", type=int, default=60, help="HTTP timeout in seconds (default: 60)")
    args = parser.parse_args()

    token = os.environ.get("SPACEMAPPER_TOKEN", "").strip()
    if not token:
        print("FATAL: SPACEMAPPER_TOKEN is not set", file=sys.stderr)
        sys.exit(2)

    out_path = os.path.abspath(args.out)
    old_by_norad = {}
    if os.path.exists(out_path):
        try:
            with open(out_path, "r", encoding="utf-8") as handle:
                old = json.load(handle)
            old_by_norad = {
                str(row.get("noradId")): row
                for row in old.get("items", [])
                if row.get("noradId")
            }
        except (OSError, ValueError):
            old_by_norad = {}

    try:
        raw = fetch_items(token, args.channel, args.last_update, args.timeout)
    except urllib.error.HTTPError as exc:
        print("FATAL: SpaceMapper API returned HTTP %s" % exc.code, file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as exc:
        print("FATAL: failed to reach SpaceMapper API: %s" % exc.reason, file=sys.stderr)
        sys.exit(1)
    except ValueError as exc:
        print("FATAL: invalid JSON from SpaceMapper API: %s" % exc, file=sys.stderr)
        sys.exit(1)

    items = []
    for row in raw[: args.max]:
        if not isinstance(row, dict):
            continue
        item = build_item(row, old_by_norad)
        if item:
            items.append(item)

    if not items:
        print("FATAL: no usable items returned from SpaceMapper", file=sys.stderr)
        sys.exit(1)

    doc = {
        "source_name": "太空地图 SpaceMapper",
        "source_product": "AOE 轨道库",
        "channel": args.channel,
        "snapshot_utc": iso8601_z(datetime.now(timezone.utc)),
        "note_zh": "窗口样例，非完整库。完整检索、Token 与 API 请回太空地图。",
        "note_en": "Window sample only. Full catalog, tokens and API remain on SpaceMapper.",
        "links": LINKS,
        "items": items,
    }

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(doc, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    print(
        "OK: wrote %d items to %s (snapshot_utc=%s)"
        % (len(items), out_path, doc["snapshot_utc"])
    )


if __name__ == "__main__":
    main()
