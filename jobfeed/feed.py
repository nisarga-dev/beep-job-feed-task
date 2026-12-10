"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "gurgaon": "Gurugram",
    "gurugram": "Gurugram",
    "delhi": "New Delhi",
    "new delhi": "New Delhi",
    "navi mumbai": "Mumbai",
    "mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    if not city:
        return ""
    cleaned = " ".join(str(city).strip().split())
    lowered = cleaned.lower()
    if lowered in CITY_ALIASES:
        return CITY_ALIASES[lowered]
    return cleaned.title()


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if experience is None:
        return None
    e = str(experience).lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        key = (
            " ".join(str(j.get("company", "")).strip().lower().split()),
            " ".join(str(j.get("title", "")).strip().lower().split()),
            normalize_city(j.get("city", "")).lower(),
        )
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j.get("city", "")))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter and deduplicate jobs, returning results sorted newest first."""
    items = dedupe(jobs)
    target_city = normalize_city(city).lower() if city else None
    target_role = str(role_contains).strip().lower() if role_contains else None

    results = []
    for j in items:
        if fresher_only and not is_fresher(j):
            continue
        norm_city = normalize_city(j.get("city", ""))
        if target_city and norm_city.lower() != target_city:
            continue
        title = str(j.get("title", ""))
        if target_role and target_role not in title.lower():
            continue
        row = dict(j)
        row["city"] = norm_city
        results.append(row)

    results.sort(key=lambda item: str(item.get("posted_on", "")), reverse=True)
    return results
