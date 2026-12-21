"""Editable Minato Harbor settings."""
import json
import os
from pathlib import Path
from zoneinfo import ZoneInfo

USERNAME = os.getenv("HUD_USERNAME", "MikeYC-Wang")
PROJECT = "Minato Harbor"
TITLE = "港町建設記録"
SUBTITLE = "MY CODING HARBOR"
LOCATION = "KEELUNG, TAIWAN"
LANDMARK = "KEELUNG"
SEAL = "Mike"
AUTHOR = "Mike Wang"
ZONE = ZoneInfo("Asia/Taipei")
THEMES = {key: json.loads(Path(__file__).with_name(key + ".json").read_text("utf8"))
          for key in ("light", "dark")}

ANIMATED = True
MOTION = {"waves", "ships", "lighthouse", "windows", "smoke", "seagulls",
          "crane", "shiba", "chartEntrance"}
FEATURES = {"mountains", "landmark", "lighthouse", "harborCrane", "shiba",
            "radarChart", "languageChart", "streakStats", "totalStars",
            "repositories", "lastUpdated", "paperTexture", "wavePattern"}
TOP_LANGUAGES = 5
EXCLUDE_FORKS = True
EXCLUDE_ARCHIVED = True
EXCLUDE_REPOSITORIES = set()
AXES = {
    "COMMITS": ("totalCommitContributions", 3000),
    "PULL REQUESTS": ("totalPullRequestContributions", 100),
    "ISSUES": ("totalIssueContributions", 100),
    "REVIEWS": ("totalPullRequestReviewContributions", 100),
    "REPOSITORIES": ("totalRepositoriesWithContributedCommits", 50),
}
# Minimum count, wall height, available designs.
BUILDINGS = [
    (0, 0, ("StonePlatform",)),
    (1, 6, ("WoodenPier", "WoodenHouse")),
    (4, 12, ("WoodenHouse",)),
    (8, 19, ("HarborShop", "FishingMarket", "BrickWarehouse")),
    (13, 27, ("TraditionalMachiya",)),
    (21, 39, ("BrickWarehouse", "HarborOffice")),
    (31, 51, ("IndustrialWarehouse",)),
    (51, 65, ("LandmarkBuilding",)),
]
