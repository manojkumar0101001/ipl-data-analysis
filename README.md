# ipl-data-analysis
IPL Cricket Data Analysis using Python | Pandas, Matplotlib, Seaborn | 13 Charts


🏏 IPL Cricket Data Analysis

An end-to-end Exploratory Data Analysis (EDA) of Indian Premier League (IPL) data using Python.
This project analyses match results, player performance, and batting/bowling trends across all IPL seasons.


📌 Project Overview

| Detail | Info |
|---|---|
| **Dataset** | IPL Matches & Ball-by-Ball Deliveries |
| **Rows Analysed** | 950+ matches, 180,000+ deliveries |
| **Charts Generated** | 13 visualisations |
| **Tools Used** | Python, Pandas, NumPy, Matplotlib, Seaborn |



 📊 Key Insights

- 🏆 **Most Successful Team** — Mumbai Indians lead in total wins across all seasons
- 🏏 **Top Run Scorer** — Virat Kohli holds the record for most IPL runs
- 🎯 **Top Wicket Taker** — Malinga leads with the most wickets (excl. run outs)
- 🪙 **Toss Impact** — ~51% of toss winners go on to win the match
- 🌟 **Most Player of the Match** — AB de Villiers dominates the award count
- 📈 **Run Rate** — Scoring peaks in the Powerplay (overs 1–6) and death overs (16–20)

---

 📁 Project Structure
```
ipl-data-analysis/
│
├── ipl_analysis.py              # Main analysis script
├── matches.csv                  # Match-level dataset
├── deliveries.csv               # Ball-by-ball dataset
│
├── 01_matches_per_season.png
├── 02_top_teams_wins.png
├── 03_toss_decision.png
├── 04_toss_win_effect.png
├── 05_top_venues.png
├── 06_win_margin_distribution.png
├── 07_top_run_scorers.png
├── 08_boundaries_4s_6s.png
├── 09_avg_runs_per_over.png
├── 10_top_wicket_takers.png
├── 11_dismissal_types.png
├── 12_player_of_match.png
└── 13_correlation_heatmap.png
```

---

🔍 Analysis Breakdown
 🏟️ Match Analysis
- Total matches played per season
- Top 10 teams by all-time wins
- Toss decision preferences (Bat vs Field)
- Effect of winning the toss on match result
- Top 10 venues by matches hosted
- Win margin distribution (by runs and by wickets)
 🏏 Batting Analysis
- Top 10 all-time run scorers
- Most fours and sixes hit by a player
- Average runs scored per over (run-rate curve)

🎯 Bowling Analysis
- Top 10 wicket takers (excluding run outs)
- Breakdown of all dismissal types

 🌟 Awards
- Top 10 Player of the Match award winners



 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3** | Core language |
| **Pandas** | Data loading, cleaning, GroupBy analysis |
| **NumPy** | Numerical operations |
| **Matplotlib** | Chart rendering |
| **Seaborn** | Statistical visualisations |
