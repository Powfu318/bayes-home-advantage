"""Build a tidy match table from openfootball JSON files.

Usage: python src/prepare_data.py   (reads data/raw/*.json, writes data/matches.csv)
"""
import glob, json, os
import pandas as pd

LEAGUES = {"en.1": "Premier League", "es.1": "La Liga", "de.1": "Bundesliga",
           "it.1": "Serie A", "fr.1": "Ligue 1"}

# Approximate "ghost game" window: matches played without (or with heavily
# restricted) crowds, from each league's COVID restart to the end of 2020-21.
GHOST_START = pd.Timestamp("2020-05-16")
GHOST_END = pd.Timestamp("2021-06-30")

rows = []
for path in sorted(glob.glob("data/raw/*.json")):
    season, league = os.path.basename(path)[:-5].split("_")
    for m in json.load(open(path))["matches"]:
        ft = (m.get("score") or {}).get("ft")
        if not ft:
            continue  # unplayed / abandoned
        rows.append(dict(season=season, league=LEAGUES[league], date=m["date"],
                         home=m["team1"], away=m["team2"],
                         home_goals=ft[0], away_goals=ft[1]))

df = pd.DataFrame(rows)
df["date"] = pd.to_datetime(df["date"])
df["period"] = "pre"
df.loc[df.date >= GHOST_START, "period"] = "ghost"
df.loc[df.date > GHOST_END, "period"] = "post"
df.to_csv("data/matches.csv", index=False)
print(df.groupby(["league", "period"]).size().unstack())
print(len(df), "matches,", pd.concat([df.home, df.away]).nunique(), "teams")
