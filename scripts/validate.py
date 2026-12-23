#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate an AOE snapshot JSON against the repository data contract.

Zero third-party dependencies; mirrors schema/aoe-snapshot.schema.json.
Usage: python scripts/validate.py [path ...]   (default: data/latest.json)
"""

import json
import math
import os
import re
import sys
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PATH = os.path.join(REPO_ROOT, "data", "latest.json")

REQUIRED_TOP = ("source_name", "source_product", "channel", "snapshot_utc", "items")
REQUIRED_LINKS = ("catalog", "token_docs", "aoe_api_docs")
REQUIRED_ITEM = ("aoeId", "noradId", "objectId", "name", "updated")
NUMERIC_FIELDS = ("period", "inclination", "perigee", "apogee", "eccentricity", "raan")

SNAPSHOT_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
UPDATED_RE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")
LAUNCH_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})?$")
DIGITS_RE = re.compile(r"^\d+$")


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_doc(doc):
    errors = []

    if not isinstance(doc, dict):
        return ["root: must be a JSON object"]

    for key in REQUIRED_TOP:
        if key not in doc:
            errors.append("root: missing required field '%s'" % key)

    for key in ("source_name", "source_product"):
        if key in doc and (not isinstance(doc[key], str) or not doc[key].strip()):
            errors.append("root.%s: expected non-empty string" % key)

    if "channel" in doc and doc["channel"] != "KY":
        errors.append("root.channel: expected 'KY', got %r" % (doc["channel"],))

    snapshot_utc = doc.get("snapshot_utc")
    if "snapshot_utc" in doc:
        if not isinstance(snapshot_utc, str) or not SNAPSHOT_RE.match(snapshot_utc):
            errors.append("root.snapshot_utc: expected YYYY-MM-DDTHH:MM:SSZ")
        else:
            try:
                datetime.strptime(snapshot_utc, "%Y-%m-%dT%H:%M:%SZ")
            except ValueError:
                errors.append("root.snapshot_utc: invalid UTC timestamp %r" % snapshot_utc)

    if "note_zh" in doc and not isinstance(doc["note_zh"], str):
        errors.append("root.note_zh: expected string")
    if "note_en" in doc and not isinstance(doc["note_en"], str):
        errors.append("root.note_en: expected string")

    links = doc.get("links")
    if links is not None:
        if not isinstance(links, dict):
            errors.append("root.links: expected object")
        else:
            for key in REQUIRED_LINKS:
                if key not in links:
                    errors.append("root.links: missing required field '%s'" % key)
                elif not isinstance(links[key], str) or not links[key].startswith(("http://", "https://")):
                    errors.append("root.links.%s: expected http(s) URL string" % key)

    items = doc.get("items")
    if not isinstance(items, list) or not items:
        errors.append("root.items: expected non-empty array")
        return errors

    for index, item in enumerate(items):
        prefix = "items[%d]" % index
        if not isinstance(item, dict):
            errors.append("%s: expected object" % prefix)
            continue

        for key in REQUIRED_ITEM:
            if key not in item:
                errors.append("%s: missing required field '%s'" % (prefix, key))

        for key in ("aoeId", "noradId"):
            if key in item and (not isinstance(item[key], str) or not DIGITS_RE.match(item[key])):
                errors.append("%s.%s: expected numeric string" % (prefix, key))

        if "name" in item and (not isinstance(item["name"], str) or not item["name"].strip()):
            errors.append("%s.name: expected non-empty string" % prefix)

        if "objectId" in item and not isinstance(item["objectId"], str):
            errors.append("%s.objectId: expected string" % prefix)

        if "launchDate" in item:
            launch = item["launchDate"]
            if not isinstance(launch, str) or not LAUNCH_RE.match(launch):
                errors.append("%s.launchDate: expected YYYY-MM-DD or empty string" % prefix)

        if "updated" in item:
            updated = item["updated"]
            if not isinstance(updated, str) or not UPDATED_RE.match(updated):
                errors.append("%s.updated: expected YYYY-MM-DD HH:MM:SS" % prefix)

        for key in NUMERIC_FIELDS:
            if key not in item:
                continue
            value = item[key]
            if not is_number(value):
                errors.append("%s.%s: expected finite number" % (prefix, key))
                continue
            if key == "period" and value <= 0:
                errors.append("%s.period: must be > 0" % prefix)
            elif key == "inclination" and not (0 <= value <= 180):
                errors.append("%s.inclination: must be between 0 and 180" % prefix)
            elif key == "eccentricity" and not (0 <= value <= 1):
                errors.append("%s.eccentricity: must be between 0 and 1" % prefix)
            elif key == "raan" and not (0 <= value <= 360):
                errors.append("%s.raan: must be between 0 and 360" % prefix)

    return errors


def main():
    paths = sys.argv[1:] or [DEFAULT_PATH]
    failed = False

    for path in paths:
        abs_path = os.path.abspath(path)
        try:
            with open(abs_path, "r", encoding="utf-8") as handle:
                doc = json.load(handle)
        except OSError as exc:
            print("ERROR: %s: cannot read file: %s" % (path, exc), file=sys.stderr)
            failed = True
            continue
        except ValueError as exc:
            print("ERROR: %s: invalid JSON: %s" % (path, exc), file=sys.stderr)
            failed = True
            continue

        errors = validate_doc(doc)
        if errors:
            failed = True
            print("INVALID: %s (%d error(s))" % (path, len(errors)), file=sys.stderr)
            for message in errors:
                print("  - %s" % message, file=sys.stderr)
        else:
            print(
                "OK: %s (%d item(s), snapshot_utc=%s)"
                % (path, len(doc["items"]), doc.get("snapshot_utc"))
            )

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
