"""Reduce the public GitHub response to the data that may enter the SVG."""
from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta

import config as cfg


@dataclass(frozen=True)
class Day:
    date: str
    count: int
    level: str
    week: int
    weekday: int


@dataclass(frozen=True)
class Report:
    days: list[Day]
    total: int
    current: int
    longest: int
    stars: int
    repos: int
    axes: dict[str, int]
    languages: list[tuple[str, float]]


def streaks(days, today):
    active = {date.fromisoformat(day.date) for day in days if day.count > 0}
    one = timedelta(days=1)
    run = longest = 0
    for d in sorted(active):
        run = run+1 if d-one in active else 1
        longest = max(longest, run)
    end = today if today in active else today-one
    current = 0
    while end in active:
        current += 1
        end -= one
    return current, longest


def process_languages(repos):
    if not 1 <= cfg.TOP_LANGUAGES <= 5:
        raise ValueError("TOP_LANGUAGES must be between 1 and 5")
    totals = Counter()
    for repo in repos:
        if ((cfg.EXCLUDE_FORKS and repo["isFork"]) or
                (cfg.EXCLUDE_ARCHIVED and repo["isArchived"]) or
                repo["name"] in cfg.EXCLUDE_REPOSITORIES):
            continue
        for edge in repo["languages"]["edges"]:
            totals[edge["node"]["name"]] += edge["size"]
    total = sum(totals.values())
    return [(name, size*100/total) for name, size in totals.most_common(cfg.TOP_LANGUAGES) if size]


def report(user, today):
    cc = user["contributionsCollection"]
    calendar = cc["contributionCalendar"]
    days = []
    previous = None
    for week, row in enumerate(calendar["weeks"]):
        for cell in row["contributionDays"]:
            d = date.fromisoformat(cell["date"])
            if previous and d != previous + timedelta(days=1):
                raise ValueError("Duplicate or missing contribution date")
            days.append(Day(d.isoformat(), cell["contributionCount"], cell["contributionLevel"],
                            week, (d.weekday()+1) % 7))
            previous = d
    if not days or sum(day.count for day in days) != calendar["totalContributions"]:
        raise ValueError("Incomplete GitHub contribution calendar")
    current, longest = streaks(days, today)
    repos = user["repositories"]["nodes"]
    if len({r["name"] for r in repos}) != len(repos) or len(repos) != user["repositories"]["totalCount"]:
        raise ValueError("Incomplete or duplicate public repositories")
    axes = {name: cc[field] for name, (field, _) in cfg.AXES.items()}
    return Report(days, calendar["totalContributions"], current, longest,
                  sum(r["stargazerCount"] for r in repos), len(repos), axes, process_languages(repos))
