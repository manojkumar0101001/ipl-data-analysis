
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')


sns.set_theme(style="darkgrid")
plt.rcParams['figure.dpi'] = 100

# Store all figures to show at the end
figures = []


# STEP 1 — LOAD DATA

print("=" * 60)
print("STEP 1: LOADING DATA")
print("=" * 60)

matches = pd.read_csv('matches.csv')
deliveries = pd.read_csv('deliveries.csv')

print(f"Matches dataset   : {matches.shape[0]} rows, {matches.shape[1]} columns")
print(f"Deliveries dataset: {deliveries.shape[0]} rows, {deliveries.shape[1]} columns")



print("\n" + "=" * 60)
print("STEP 2: BASIC EXPLORATION")
print("=" * 60)

print("\n--- Matches - First 5 rows ---")
print(matches.head())
print("\n--- Matches - Missing Values ---")
print(matches.isnull().sum())
print("\n--- Deliveries - First 5 rows ---")
print(deliveries.head())
print("\n--- Deliveries - Missing Values ---")
print(deliveries.isnull().sum())


# STEP 3 — DATA CLEANING

print("\n" + "=" * 60)
print("STEP 3: DATA CLEANING")
print("=" * 60)

matches['winner'].fillna('No Result', inplace=True)
matches['player_of_match'].fillna('N/A', inplace=True)
matches['city'].fillna('Unknown', inplace=True)
deliveries.replace('NA', np.nan, inplace=True)

print("Cleaning done!")


# STEP 4 — EDA: MATCHES ANALYSIS

print("\n" + "=" * 60)
print("STEP 4: GENERATING ALL CHARTS...")
print("=" * 60)

# --- Chart 1: Matches per season ---
matches_per_season = matches.groupby('season').size().reset_index(name='total_matches')
fig1, ax = plt.subplots(figsize=(12, 5))
sns.barplot(data=matches_per_season, x='season', y='total_matches', palette='viridis', ax=ax)
ax.set_title('Total Matches Per Season', fontsize=15, fontweight='bold')
ax.set_xlabel('Season')
ax.set_ylabel('Number of Matches')
plt.xticks(rotation=45)
plt.tight_layout()
fig1.savefig('01_matches_per_season.png')
figures.append(('Chart 1: Matches Per Season', fig1))
print("✓ Chart 1 done")

# --- Chart 2: Top 10 teams by wins ---
top_winners = matches[matches['winner'] != 'No Result']['winner'].value_counts().head(10).reset_index()
top_winners.columns = ['team', 'wins']
fig2, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=top_winners, x='wins', y='team', palette='magma', ax=ax)
ax.set_title('Top 10 Teams by Wins (All Seasons)', fontsize=15, fontweight='bold')
ax.set_xlabel('Number of Wins')
ax.set_ylabel('Team')
plt.tight_layout()
fig2.savefig('02_top_teams_wins.png')
figures.append(('Chart 2: Top Teams by Wins', fig2))
print("✓ Chart 2 done")

# --- Chart 3: Toss decision pie ---
toss_decision = matches['toss_decision'].value_counts().reset_index()
toss_decision.columns = ['decision', 'count']
fig3, ax = plt.subplots(figsize=(7, 7))
ax.pie(toss_decision['count'], labels=toss_decision['decision'],
       autopct='%1.1f%%', startangle=90,
       colors=['#4CAF50', '#2196F3'], textprops={'fontsize': 13})
ax.set_title('Toss Decision: Bat vs Field', fontsize=15, fontweight='bold')
plt.tight_layout()
fig3.savefig('03_toss_decision.png')
figures.append(('Chart 3: Toss Decision', fig3))
print("✓ Chart 3 done")

# --- Chart 4: Toss win effect pie ---
matches['toss_match_win'] = matches['toss_winner'] == matches['winner']
toss_win_effect = matches['toss_match_win'].value_counts().reset_index()
toss_win_effect.columns = ['won_after_toss', 'count']
toss_win_effect['won_after_toss'] = toss_win_effect['won_after_toss'].map({True: 'Yes', False: 'No'})
fig4, ax = plt.subplots(figsize=(7, 7))
ax.pie(toss_win_effect['count'], labels=toss_win_effect['won_after_toss'],
       autopct='%1.1f%%', startangle=90,
       colors=['#FF9800', '#9C27B0'], textprops={'fontsize': 13})
ax.set_title('Does Winning Toss Help Win the Match?', fontsize=15, fontweight='bold')
plt.tight_layout()
fig4.savefig('04_toss_win_effect.png')
figures.append(('Chart 4: Toss Win Effect', fig4))
print("✓ Chart 4 done")

# --- Chart 5: Top venues ---
top_venues = matches['venue'].value_counts().head(10).reset_index()
top_venues.columns = ['venue', 'matches']
fig5, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=top_venues, x='matches', y='venue', palette='coolwarm', ax=ax)
ax.set_title('Top 10 Venues by Number of Matches', fontsize=15, fontweight='bold')
ax.set_xlabel('Number of Matches')
ax.set_ylabel('Venue')
plt.tight_layout()
fig5.savefig('05_top_venues.png')
figures.append(('Chart 5: Top Venues', fig5))
print("✓ Chart 5 done")

# --- Chart 6: Win margin distribution ---
runs_wins   = matches[matches['result'] == 'runs']['result_margin'].dropna()
wicket_wins = matches[matches['result'] == 'wickets']['result_margin'].dropna()
fig6, axes = plt.subplots(1, 2, figsize=(14, 6))
axes[0].hist(runs_wins, bins=20, color='#E91E63', edgecolor='white')
axes[0].set_title('Distribution of Win by Runs', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Runs')
axes[0].set_ylabel('Frequency')
axes[1].hist(wicket_wins, bins=10, color='#00BCD4', edgecolor='white')
axes[1].set_title('Distribution of Win by Wickets', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Wickets')
axes[1].set_ylabel('Frequency')
plt.tight_layout()
fig6.savefig('06_win_margin_distribution.png')
figures.append(('Chart 6: Win Margin Distribution', fig6))
print("✓ Chart 6 done")

# --- Chart 7: Top run scorers ---
top_batsmen = deliveries.groupby('batter')['batsman_runs'].sum().sort_values(ascending=False).head(10).reset_index()
top_batsmen.columns = ['batter', 'total_runs']
fig7, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=top_batsmen, x='total_runs', y='batter', palette='YlOrRd_r', ax=ax)
ax.set_title('Top 10 Run Scorers in IPL History', fontsize=15, fontweight='bold')
ax.set_xlabel('Total Runs')
ax.set_ylabel('Batsman')
plt.tight_layout()
fig7.savefig('07_top_run_scorers.png')
figures.append(('Chart 7: Top Run Scorers', fig7))
print("✓ Chart 7 done")

# --- Chart 8: Most 4s and 6s ---
fours = deliveries[deliveries['batsman_runs'] == 4].groupby('batter').size().sort_values(ascending=False).head(10)
sixes = deliveries[deliveries['batsman_runs'] == 6].groupby('batter').size().sort_values(ascending=False).head(10)
fig8, axes = plt.subplots(1, 2, figsize=(16, 6))
fours.plot(kind='barh', ax=axes[0], color='#4CAF50')
axes[0].set_title('Top 10 Players - Most Fours', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Number of Fours')
axes[0].invert_yaxis()
sixes.plot(kind='barh', ax=axes[1], color='#FF5722')
axes[1].set_title('Top 10 Players - Most Sixes', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Number of Sixes')
axes[1].invert_yaxis()
plt.tight_layout()
fig8.savefig('08_boundaries_4s_6s.png')
figures.append(('Chart 8: Boundaries 4s and 6s', fig8))
print("✓ Chart 8 done")

# --- Chart 9: Average runs per over ---
runs_per_over = deliveries.groupby('over')['total_runs'].mean().reset_index()
runs_per_over.columns = ['over', 'avg_runs']
fig9, ax = plt.subplots(figsize=(12, 5))
sns.lineplot(data=runs_per_over, x='over', y='avg_runs', marker='o', color='#9C27B0', linewidth=2.5, ax=ax)
ax.set_title('Average Runs Scored Per Over', fontsize=15, fontweight='bold')
ax.set_xlabel('Over Number')
ax.set_ylabel('Average Runs')
plt.xticks(range(0, 20))
plt.tight_layout()
fig9.savefig('09_avg_runs_per_over.png')
figures.append(('Chart 9: Avg Runs Per Over', fig9))
print("✓ Chart 9 done")

# --- Chart 10: Top wicket takers ---
dismissals = deliveries[
    (deliveries['is_wicket'] == 1) &
    (deliveries['dismissal_kind'].notna()) &
    (deliveries['dismissal_kind'] != 'run out')
]
top_bowlers = dismissals.groupby('bowler').size().sort_values(ascending=False).head(10).reset_index()
top_bowlers.columns = ['bowler', 'wickets']
fig10, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=top_bowlers, x='wickets', y='bowler', palette='Blues_r', ax=ax)
ax.set_title('Top 10 Wicket Takers in IPL History', fontsize=15, fontweight='bold')
ax.set_xlabel('Total Wickets')
ax.set_ylabel('Bowler')
plt.tight_layout()
fig10.savefig('10_top_wicket_takers.png')
figures.append(('Chart 10: Top Wicket Takers', fig10))
print("✓ Chart 10 done")

# --- Chart 11: Dismissal types ---
dismissal_types = deliveries[deliveries['is_wicket'] == 1]['dismissal_kind'].value_counts().dropna().reset_index()
dismissal_types.columns = ['dismissal_kind', 'count']
fig11, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=dismissal_types, x='count', y='dismissal_kind', palette='Set2', ax=ax)
ax.set_title('Types of Dismissals in IPL', fontsize=15, fontweight='bold')
ax.set_xlabel('Count')
ax.set_ylabel('Dismissal Type')
plt.tight_layout()
fig11.savefig('11_dismissal_types.png')
figures.append(('Chart 11: Dismissal Types', fig11))
print("✓ Chart 11 done")

# --- Chart 12: Player of the match ---
top_pom = matches[matches['player_of_match'] != 'N/A']['player_of_match'].value_counts().head(10).reset_index()
top_pom.columns = ['player', 'awards']
fig12, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=top_pom, x='awards', y='player', palette='rocket', ax=ax)
ax.set_title('Top 10 Player of the Match Winners', fontsize=15, fontweight='bold')
ax.set_xlabel('Number of Awards')
ax.set_ylabel('Player')
plt.tight_layout()
fig12.savefig('12_player_of_match.png')
figures.append(('Chart 12: Player of the Match', fig12))
print("✓ Chart 12 done")

# --- Chart 13: Correlation heatmap ---
numeric_cols = matches.select_dtypes(include=np.number)
fig13, ax = plt.subplots(figsize=(10, 7))
sns.heatmap(numeric_cols.corr(), annot=True, fmt='.2f', cmap='coolwarm',
            linewidths=0.5, square=True, ax=ax)
ax.set_title('Correlation Heatmap - Matches Dataset', fontsize=15, fontweight='bold')
plt.tight_layout()
fig13.savefig('13_correlation_heatmap.png')
figures.append(('Chart 13: Correlation Heatmap', fig13))
print("✓ Chart 13 done")


# ============================================================
# STEP 9 — FINAL SUMMARY
# ============================================================
print("\n" + "=" * 60)
print("STEP 9: KEY INSIGHTS SUMMARY")
print("=" * 60)
print(f"\n  Total matches analysed     : {len(matches)}")
print(f"  Total seasons              : {matches['season'].nunique()}")
print(f"  Total teams                : {matches['team1'].nunique()}")
print(f"  Most successful team       : {matches[matches['winner'] != 'No Result']['winner'].value_counts().idxmax()}")
print(f"  Top run scorer             : {top_batsmen.iloc[0]['batter']} ({int(top_batsmen.iloc[0]['total_runs'])} runs)")
print(f"  Top wicket taker           : {top_bowlers.iloc[0]['bowler']} ({int(top_bowlers.iloc[0]['wickets'])} wickets)")
print(f"  Most POM awards            : {top_pom.iloc[0]['player']} ({int(top_pom.iloc[0]['awards'])} awards)")
print(f"  Teams that field after toss: {(matches['toss_decision'] == 'field').sum()} times")
print(f"  Teams that bat after toss  : {(matches['toss_decision'] == 'bat').sum()} times")
print("\n  All 13 charts saved as PNG files in your project folder!")

# ============================================================
# SHOW ALL CHARTS TOGETHER AT THE END
# ============================================================
print("\n  Opening all 13 charts now... close each window to see the next one.")
plt.show()
