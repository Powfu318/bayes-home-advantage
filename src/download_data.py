"""Download Big-5 league match results from openfootball into data/raw/.

Usage: python src/download_data.py
"""
import os, urllib.request

BASE = "https://raw.githubusercontent.com/openfootball/football.json/master"
SEASONS = ["2016-17", "2017-18", "2018-19", "2019-20", "2020-21", "2021-22", "2022-23", "2023-24"]
LEAGUES = ["en.1", "es.1", "de.1", "it.1", "fr.1"]

os.makedirs("data/raw", exist_ok=True)
for s in SEASONS:
    for lg in LEAGUES:
        out = f"data/raw/{s}_{lg}.json"
        if not os.path.exists(out):
            urllib.request.urlretrieve(f"{BASE}/{s}/{lg}.json", out)
        print("ok", out)
