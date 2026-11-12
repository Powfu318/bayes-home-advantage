# Data

Data files are not committed. Recreate them with:

```bash
python src/download_data.py   # 40 JSON files -> data/raw/
python src/prepare_data.py    # -> data/matches.csv
```

**Source:** [openfootball/football.json](https://github.com/openfootball/football.json), public-domain match results.

**Scope:** Premier League, La Liga, Bundesliga, Serie A and Ligue 1, seasons 2016-17 to 2023-24 (14,433 matches).

**`matches.csv` columns:**

| column | description |
|---|---|
| `season`, `league`, `date` | match identifiers |
| `home`, `away` | team names |
| `home_goals`, `away_goals` | full-time score |
| `period` | `pre` (before 2020-05-16), `ghost` (2020-05-16 to 2021-06-30), `post` (after) |
