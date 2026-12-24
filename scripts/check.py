"""Check the link files. Run: pip install pyyaml && python scripts/check.py"""
import datetime
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

DATA = Path(__file__).resolve().parent.parent / "_data"
DATES = {"deadline", "event_date", "event_end"}
errors = []
seen = {}


def load(name):
    try:
        data = yaml.safe_load((DATA / name).read_text(encoding="utf-8"))
    except (yaml.YAMLError, ValueError) as e:
        errors.append(f"{name}: not valid YAML: {e}")
        return []
    if data is None:  # only comments left in the file
        return []
    if not isinstance(data, list):
        errors.append(f"{name}: must be a list")
        return []
    return data


def check(where, entry, required, optional):
    allowed = required | optional
    if not isinstance(entry, dict):
        errors.append(f"{where}: each entry needs a 'name:' line, a 'url:' line and so on")
        return
    where = f"{where} '{entry.get('name')}'"
    for key in entry.keys() - allowed:
        errors.append(f"{where}: unknown field '{key}'")
    for key in sorted(required):
        if not entry.get(key):
            errors.append(f"{where}: missing '{key}'")
    for key in allowed - DATES:
        if entry.get(key) is not None and not isinstance(entry[key], str):
            errors.append(f"{where}: put quotes around the value of '{key}'")
    if isinstance(entry.get("url"), str):
        url = entry["url"]
        parts = urlparse(url)
        if parts.scheme not in ("http", "https") or not parts.netloc:
            errors.append(f"{where}: url must start with https://")
        key = url.rstrip("/").lower()
        if key in seen:
            errors.append(f"{where}: this url is already listed as {seen[key]}")
        seen[key] = where
    dates = {key: entry[key] for key in sorted(DATES) if entry.get(key) is not None}
    for key, value in dates.items():
        if type(value) is not datetime.date:
            errors.append(f"{where}: {key} must look like 2027-01-31, without quotes")
            return
    if "event_end" in dates and ("event_date" not in dates or dates["event_end"] < dates["event_date"]):
        errors.append(f"{where}: event_end must come with an event_date, and not be before it")


for cfp in load("cfps.yml"):
    check("cfps.yml", cfp, {"name", "url", "domain"}, {"event_date", "event_end", "location", "deadline", "note"})

for section in load("resources.yml"):
    if not isinstance(section, dict) or not section.get("section") or not isinstance(section.get("links"), list):
        errors.append("resources.yml: each section needs 'section:' and a list of 'links:'")
        continue
    if section.get("note") is not None and not isinstance(section["note"], str):
        errors.append(f"resources.yml, {section['section']}: put quotes around the value of 'note'")
    for link in section["links"]:
        check(f"resources.yml, {section['section']}:", link, {"name", "url"}, {"note"})

for thought in load("thoughts.yml"):
    if not isinstance(thought, str) or not thought.strip():
        errors.append(f"thoughts.yml: put the whole snippet in double quotes: {thought}")

print("\n".join(errors) or f"OK: {len(seen)} links")
sys.exit(bool(errors))
