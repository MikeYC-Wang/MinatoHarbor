import sys
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import activity
import config
import generate_hud
import github_client


def calendar(counts):
    weeks = []
    for i, count in enumerate(counts):
        d = date(2023, 12, 30) + timedelta(days=i)
        if not i or d.weekday() == 6:
            weeks.append({"contributionDays": []})
        weeks[-1]["contributionDays"].append({
            "date": str(d), "contributionCount": count,
            "contributionLevel": "FIRST_QUARTILE" if count else "NONE",
        })
    cc = {field: 0 for field, _ in config.AXES.values()}
    cc["contributionCalendar"] = {"weeks": weeks, "totalContributions": sum(counts)}
    return cc


def connection(**fields):
    cursor = fields.pop("cursor", None)
    return dict(pageInfo={"endCursor": cursor, "hasNextPage": bool(cursor)}, **fields)


def language(name, size):
    return {"node": {"name": name}, "size": size}


def repository(name, stars, **options):
    return {"name": name, "isArchived": False, "isFork": False, "stargazerCount": stars,
            "languages": connection(edges=[language("Vue", 1000)]), **options}


def sample(counts):
    return {"contributionsCollection": calendar(counts), "repositories": connection(nodes=[], totalCount=0)}


class HarborTests(unittest.TestCase):
    def test_streak_today_yesterday_and_gap(self):
        for counts, expected in [([1, 2, 0, 3, 0], (1, 2)), ([1, 2, 0, 0, 0], (0, 2)),
                                 ([0]*5, (0, 0)), ([1]*5, (5, 5))]:
            stats = activity.report(sample(counts), date(2024, 1, 3))
            self.assertEqual((stats.current, stats.longest), expected)

    @patch.object(config, "EXCLUDE_REPOSITORIES", {"skip"})
    @patch.object(github_client, "query")
    def test_independent_cursors_exclusions_and_language_denominator(self, query):
        languages = connection(edges=[language("Vue", 30)], cursor="next-language")
        page1 = connection(totalCount=4, nodes=[repository("one", 4, languages=languages)], cursor="next-repo")
        page2 = connection(totalCount=4, nodes=[repository("fork", 3, isFork=True),
                                                repository("old", 2, isArchived=True),
                                                repository("skip", 1)])
        extra = connection(edges=[language(name, 14) for name in ("Python", "Java", "SQL", "C#", "C")])
        query.side_effect = [{"user": {"contributionsCollection": calendar([1]), "repositories": page1}},
                             {"repository": {"languages": extra}}, {"user": {"repositories": page2}}]
        stats = activity.report(github_client.fetch_github_data("example", "test"), date(2023, 12, 30))
        self.assertEqual([call.kwargs["cursor"] for call in query.call_args_list],
                         [None, "next-language", "next-repo"])
        self.assertEqual((stats.stars, stats.repos), (10, 4))
        self.assertEqual(stats.languages[0], ("Vue", 30))
        self.assertEqual(sum(pct for _, pct in stats.languages), 86)

    def test_missing_date_rejected(self):
        user = sample([1, 0, 1])
        user["contributionsCollection"]["contributionCalendar"]["weeks"][1]["contributionDays"].pop(0)
        with self.assertRaisesRegex(ValueError, "missing"):
            activity.report(user, date(2024, 1, 1))

    @patch.object(config, "ANIMATED", True)
    def test_leap_year_partial_weeks_and_stable_coordinates(self):
        counts = [0, 1, 4, 8, 13, 21, 31, 10000]*45 + [1]*6
        stats = activity.report(sample(counts), date(2024, 12, 29))
        self.assertEqual(stats.days[-1].week, 53)
        with TemporaryDirectory() as temp:
            folder = Path(temp)
            generate_hud.generate(stats, datetime(2024, 12, 29, tzinfo=config.ZONE), folder)
            variants = list(folder.glob("*.svg"))
            self.assertEqual(len(variants), 10)
            self.assertEqual((folder/"profile-hud.svg").read_bytes(), (folder/"profile-hud-dark.svg").read_bytes())
            baseline = None
            for path in variants:
                self.assertEqual(b"@keyframes" in path.read_bytes(), path.stem.endswith("-animated"))
                root = ElementTree.parse(path).getroot()
                self.assertEqual(root.find(".//*[@id='play']") is not None, not path.stem.endswith("-animated"))
                if path.name == "profile-hud-auto-animated.svg":
                    scenes = root.findall(".//{*}svg")
                    self.assertEqual(len(scenes), 4)
                    for scene in scenes:
                        self.assertEqual(len(scene.findall(".//*[@data-date]")), len(counts))
                    continue
                cells = root.findall(".//*[@data-date]")
                positions = {c.attrib["data-date"]: (c.attrib["transform"], c[1].attrib["href"]) for c in cells}
                self.assertEqual(len(cells), len(counts))
                self.assertEqual({c.attrib["data-date"]: int(c.attrib["data-count"]) for c in cells},
                                 {day.date: day.count for day in stats.days})
                self.assertEqual(len({v[0] for v in positions.values()}), len(counts))
                if baseline is not None:
                    self.assertEqual(baseline, positions)
                baseline = positions

    @patch.object(config, "ANIMATED", False)
    def test_static_and_invalid_output_preserves_previous(self):
        stats = activity.report(sample([0]), date(2023, 12, 30))
        svg = generate_hud.render(stats, "stamp", "light", False, animated=True)
        self.assertNotIn("@keyframes", svg)
        with TemporaryDirectory() as temp:
            path = Path(temp)/"profile-hud-light.svg"
            path.write_bytes(b"previous")
            with patch.object(generate_hud, "render", side_effect=[svg, '<svg><use href="#missing"/></svg>']):
                with self.assertRaisesRegex(ValueError, "unresolved"):
                    generate_hud.generate(stats, datetime.now(config.ZONE), Path(temp))
            self.assertEqual(path.read_bytes(), b"previous")
