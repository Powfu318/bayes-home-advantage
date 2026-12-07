# Home Advantage Without Fans: A Bayesian Analysis

## Summary

This project asks whether home advantage in European football shrank when matches were played behind closed doors during COVID ("ghost games"), and whether it returned once crowds came back. Stadiums emptied abruptly in 2020 while teams, pitches, travel and referees stayed the same, which makes this a natural experiment on how much of home advantage comes from the crowd.

The model so far is a **Poisson-Gamma conjugate model**. Pooled across the Big-5 leagues, home advantage (the ratio of home to away scoring rates) fell from **1.30 to 1.11 during ghost games**, a 95% credible drop of 0.12–0.26. It **mostly recovered (1.25)** after fans returned. The drop holds under every prior and every ghost-window definition we tried. Next is a **hierarchical Poisson model fit with MCMC** that controls for team strength.

## Team and contributions

- Roy ([@Powfu318](https://github.com/Powfu318)): data preprocessing and EDA, Poisson-Gamma baseline model, sensitivity analysis (priors and ghost-period boundary)
- Jason: hierarchical Poisson model, MCMC inference and convergence diagnostics, posterior predictive checks, prior sensitivity analysis

## Getting started

```bash
git clone https://github.com/Powfu318/bayes-home-advantage.git
cd bayes-home-advantage
pip install -r requirements.txt
python src/download_data.py
python src/prepare_data.py
jupyter nbconvert --execute --to notebook --inplace notebooks/01_eda_poisson_gamma.ipynb
jupyter nbconvert --execute --to notebook --inplace notebooks/02_sensitivity_conjugate.ipynb
```

## Data

Data files are not committed. See [data/README.md](data/README.md) for the source and how to get it.

| | |
|---|---|
| **Source** | [openfootball/football.json](https://github.com/openfootball/football.json), public |
| **Scope** | Premier League, La Liga, Bundesliga, Serie A, Ligue 1, seasons 2016-17 to 2023-24 |
| **Size** | 14,433 matches, 195 teams |

The matches are split into three periods:

| Period | Definition | Matches |
|---|---|---|
| `pre` | before the 2020 suspension | 6,861 |
| `ghost` | May/June 2020 restarts to end of 2020-21 | 2,168 |
| `post` | 2021-22 onward | 5,404 |

## Methods

### 1. Poisson-Gamma conjugate model (Week 4) — done

Home and away goals follow Poisson distributions with Gamma(2, 1) priors on their rates. Because the prior is conjugate, each period's posterior is closed-form. Home advantage is θ = λ_home / λ_away.

### 2. Sensitivity analysis for the conjugate model — done

- **Priors:** baseline Gamma(2, 1), a vague Gamma(0.001, 0.001), Gamma(1, 1), a weak Gamma(14, 10), and a skeptical Gamma(420, 300). The skeptical prior puts the same prior on home and away rates, worth 300 pseudo-matches, so it starts out assuming no home advantage.
- **Ghost-period boundary:** five definitions of the ghost window, from the 2019-20 restarts only to a strict Nov 2020–Apr 2021 window that drops months when some stadiums allowed limited crowds. Matches between windows are dropped rather than forced into a period.

### 3. Hierarchical Poisson model with MCMC (Week 6) — in progress

Based on Baio & Blangiardo (2010):

- log λ_home = μ + η_league + δ_league·ghost + γ_league·post + att_home − def_away
- log λ_away = μ + att_away − def_home
- Team attack and defense effects control for team strength.
- League home advantage η and the ghost-game shift δ are partially pooled across leagues.
- The key quantity is the posterior of the average ghost-game shift δ₀, reported with P(δ₀ < 0).
- The model is fit with NUTS in PyMC. Checks: R-hat, ESS, posterior predictive checks and prior sensitivity.

## Project structure

```
src/download_data.py                  downloads raw openfootball JSON into data/raw/
src/prepare_data.py                   builds data/matches.csv and assigns periods
notebooks/01_eda_poisson_gamma.ipynb  EDA and the conjugate model
notebooks/02_sensitivity_conjugate.ipynb  prior and ghost-window sensitivity
figures/                              saved plots
data/README.md                        data source and how to rebuild it
```

## Results

Preliminary results come from the conjugate model in [notebooks/01_eda_poisson_gamma.ipynb](notebooks/01_eda_poisson_gamma.ipynb).

| Period | θ posterior mean | 95% CI |
|---|---|---|
| pre | 1.30 | [1.26, 1.34] |
| ghost | 1.11 | [1.06, 1.17] |
| post | 1.25 | [1.21, 1.29] |

- **Ghost vs. pre:** θ_ghost − θ_pre = −0.19, 95% CI [−0.26, −0.12], P(drop) ≈ 1.
- **Post vs. pre:** −0.05, 95% CI [−0.11, 0.00]. Home advantage mostly recovered.
- **By league:** the drop was largest in Ligue 1 (−0.35) and the Premier League (−0.27) and smallest in Serie A (−0.06).

![Home advantage by league](figures/posterior_theta_by_league.png)

### Sensitivity of the conjugate results

From [notebooks/02_sensitivity_conjugate.ipynb](notebooks/02_sensitivity_conjugate.ipynb).

**Priors.** Every prior gives a drop of −0.19 with a 95% CI of about [−0.26, −0.12] and P(drop) = 1.00. The skeptical prior only lowers θ slightly in every period (pre 1.29 instead of 1.30). With thousands of matches per period, the data dominate the prior.

**Ghost window.**

| Ghost window | Ghost matches | θ_ghost − θ_pre | 95% CI | P(drop) |
|---|---|---|---|---|
| Baseline (May 2020 – Jun 2021) | 2,168 | −0.19 | [−0.26, −0.12] | 1.00 |
| Restart only (May – Aug 2020) | 358 | −0.20 | [−0.33, −0.05] | 0.995 |
| 2020-21 season only | 1,810 | −0.19 | [−0.26, −0.12] | 1.00 |
| Strict (Nov 2020 – Apr 2021) | 1,293 | −0.18 | [−0.26, −0.10] | 1.00 |
| Wide (incl. early 2021-22) | 2,489 | −0.17 | [−0.23, −0.11] | 1.00 |

- The pooled drop appears under every definition, and every 95% interval excludes zero.
- The wide window mixes in fan-attended games and gives the smallest drop, which fits the idea that crowds drive the effect.
- By league, under the strict window, Ligue 1 and the Premier League still show clear drops. The Bundesliga and La Liga intervals now include zero, because the strict window keeps only about half of their ghost matches.

![Ghost-window sensitivity](figures/sens_window_conjugate.png)

## Roadmap

- [x] Data pipeline and EDA (Roy)
- [x] Poisson-Gamma conjugate baseline (Roy)
- [x] Sensitivity analysis: priors, ghost-period boundary (Roy)
- [ ] Hierarchical Poisson model in PyMC (Jason)
- [ ] MCMC convergence diagnostics and posterior predictive checks (Jason)
- [ ] Prior sensitivity for the hierarchical model (Jason)
- [ ] Final report and presentation

## About this project

This project was made for Bayesian Machine Learning with Generative AI Applications (ADSP 32014), part of the Master of Science in Applied Data Science at the University of Chicago.

## Reference

Baio, G. & Blangiardo, M. (2010). Bayesian hierarchical model for the prediction of football results. *Journal of Applied Statistics*, 37(2), 253–264.
