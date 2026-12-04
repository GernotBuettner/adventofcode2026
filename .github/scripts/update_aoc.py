
import json
import os
import urllib.request
from datetime import datetime, timezone

YEAR = 2026

session = os.environ["AOC_SESSION"]
leaderboard_id = os.environ["AOC_LEADERBOARD_ID"]
member_id = str(os.environ["AOC_MEMBER_ID"])

url = (
    f"https://adventofcode.com/{YEAR}/leaderboard/private/"
    f"view/{leaderboard_id}.json"
)

request = urllib.request.Request(
    url,
    headers={
        "Cookie": f"session={session}",
        "User-Agent": "GitHub-AoC-Progress-Tracker (personal project)",
    },
)

with urllib.request.urlopen(request, timeout=30) as response:
    leaderboard = json.load(response)

members = leaderboard.get("members", {})
member = members.get(member_id)

if member is None:
    raise RuntimeError(
        f"Member {member_id} not found in leaderboard."
    )

completed = member.get("completion_day_level", {})

stars = 0
solved_days = 0
rows = []

for day in range(1, 26):
    parts = completed.get(str(day), {})
    part1 = "1" in parts
    part2 = "2" in parts

    day_stars = int(part1) + int(part2)
    stars += day_stars

    if day_stars:
        solved_days += 1

    if day_stars == 2:
        status = "⭐ ⭐"
    elif day_stars == 1:
        status = "⭐ ☆"
    else:
        status = "⬜ ⬜"

    rows.append(f"| Day {day:02d} | {status} | {day_stars}/2 |")

percentage = round(stars / 50 * 100)
now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

progress = f"""
## 🎄 Advent of Code {YEAR} 🎄

**{stars}/50 stars** · **{solved_days}/25 days** · **{percentage}% complete**

| Puzzle | Progress | Stars |
|:---|:---:|:---:|
{chr(10).join(rows)}

<sub>Last updated: {now}</sub>

[Visit Advent of Code {YEAR}](https://adventofcode.com/{YEAR})
"""

readme_path = "README.md"

with open(readme_path, "r", encoding="utf-8") as file:
    readme = file.read()

start = "<!-- AOC-START -->"
end = "<!-- AOC-END -->"

if start not in readme or end not in readme:
    raise RuntimeError(
        "README.md is missing AOC-START and AOC-END markers."
    )

before, remainder = readme.split(start, 1)
_, after = remainder.split(end, 1)

updated = before + start + "\n" + progress + "\n" + end + after

with open(readme_path, "w", encoding="utf-8") as file:
    file.write(updated)

print(f"Updated AoC {YEAR}: {stars}/50 stars")
