import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import mysql.connector


conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='********', 
    database='nasa_exoplanets'
)

query = """
WITH habitable_zone_calc AS (
    SELECT star_id, hz_inner_au, hz_outer_au
    FROM habitable_zone
),
planet_scores AS (
    SELECT
        e.pl_name,
        e.pl_rade,
        e.pl_eqt,
        s.sy_dist,
        CASE WHEN e.pl_rade BETWEEN 0.8 AND 1.5 THEN 20
             WHEN e.pl_rade BETWEEN 1.5 AND 2.0 THEN 14
             WHEN e.pl_rade BETWEEN 0.5 AND 0.8 THEN 10
             WHEN e.pl_rade BETWEEN 2.0 AND 3.0 THEN 5
             ELSE 0 END AS size_score,
        CASE WHEN e.pl_eqt BETWEEN 260 AND 320 THEN 25
             WHEN e.pl_eqt BETWEEN 230 AND 260 THEN 18
             WHEN e.pl_eqt BETWEEN 320 AND 370 THEN 15
             WHEN e.pl_eqt BETWEEN 200 AND 230 THEN 8
             WHEN e.pl_eqt BETWEEN 370 AND 420 THEN 5
             ELSE 0 END AS temperature_score,
        CASE WHEN e.pl_orbsmax BETWEEN h.hz_inner_au
                               AND h.hz_outer_au THEN 25
             WHEN e.pl_orbsmax BETWEEN (h.hz_inner_au * 0.85)
                               AND (h.hz_outer_au * 1.15) THEN 12
             ELSE 0 END AS orbit_score,
        CASE WHEN s.st_teff BETWEEN 4000 AND 7000
              AND s.st_mass BETWEEN 0.5  AND 1.4 THEN 20
             WHEN s.st_teff BETWEEN 3000 AND 4000 THEN 12
             WHEN s.st_teff BETWEEN 7000 AND 10000 THEN 5
             ELSE 0 END AS star_score,
        CASE WHEN s.sy_dist < 20  THEN 10
             WHEN s.sy_dist < 100 THEN 7
             WHEN s.sy_dist < 500 THEN 4
             WHEN s.sy_dist < 1000 THEN 2
             ELSE 0 END AS distance_score
    FROM exoplanets e
    JOIN star_systems s        ON e.star_id = s.star_id
    JOIN habitable_zone_calc h ON e.star_id = h.star_id
    WHERE e.pl_rade    IS NOT NULL
      AND e.pl_eqt     IS NOT NULL
      AND e.pl_orbsmax IS NOT NULL
)
SELECT *,
    (size_score + temperature_score + orbit_score
     + star_score + distance_score) AS total_score,
    CASE
        WHEN (size_score + temperature_score + orbit_score
              + star_score + distance_score) >= 80 THEN 'HIGHLY HABITABLE'
        WHEN (size_score + temperature_score + orbit_score
              + star_score + distance_score) >= 60 THEN 'POTENTIALLY HABITABLE'
        WHEN (size_score + temperature_score + orbit_score
              + star_score + distance_score) >= 40 THEN 'MARGINALLY HABITABLE'
        ELSE 'UNINHABITABLE'
    END AS habitability_class
FROM planet_scores
ORDER BY total_score DESC
"""

df = pd.read_sql(query, conn)
conn.close()
print(f"✅ Data loaded: {len(df)} planets")

# ──> Color map for habitability classes
color_map = {
    'HIGHLY HABITABLE':      '#2ecc71',
    'POTENTIALLY HABITABLE': '#f1c40f',
    'MARGINALLY HABITABLE':  '#e67e22',
    'UNINHABITABLE':         '#e74c3c'
}
df['color'] = df['habitability_class'].map(color_map)
plt.rcParams['figure.facecolor'] = '#0d1117'
plt.rcParams['axes.facecolor']   = '#161b22'
plt.rcParams['text.color']       = 'white'
plt.rcParams['axes.labelcolor']  = 'white'
plt.rcParams['xtick.color']      = 'white'
plt.rcParams['ytick.color']      = 'white'

#GRAPH 1 — Top 20 Planets Horizontal Bar Chart

top20 = df.nlargest(20, 'total_score')

fig, ax = plt.subplots(figsize=(13, 8))
fig.patch.set_facecolor('#0d1117')

bars = ax.barh(
    top20['pl_name'],
    top20['total_score'],
    color=top20['color'],
    edgecolor='white',
    linewidth=0.4,
    height=0.7
)

for bar, score in zip(bars, top20['total_score']):
    ax.text(bar.get_width() - 3, bar.get_y() + bar.get_height()/2,
            f'{score}', va='center', ha='right',
            color='black', fontweight='bold', fontsize=9)

ax.axvline(x=80, color='#2ecc71', linestyle='--',
           alpha=0.7, linewidth=1.5, label='Highly Habitable (80+)')
ax.axvline(x=60, color='#f1c40f', linestyle='--',
           alpha=0.7, linewidth=1.5, label='Potentially Habitable (60+)')

ax.set_xlabel('Habitability Score (out of 100)', fontsize=12, color='white')
ax.set_title('🛸 Top 20 Most Habitable Exoplanets\nNASA Exoplanet Archive Analysis',
             fontsize=15, fontweight='bold', color='white', pad=15)
ax.set_xlim(0, 105)
ax.invert_yaxis()
ax.legend(facecolor='#161b22', labelcolor='white', fontsize=9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#30363d')
ax.spines['bottom'].set_color('#30363d')

plt.tight_layout()
plt.savefig('graph1_top20.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Graph 1 saved!")

#GRAPH 2 — Score Breakdown Stacked Bar (Top 10)
top10 = df.nlargest(10, 'total_score')
score_cols   = ['size_score', 'temperature_score',
                'orbit_score', 'star_score', 'distance_score']
score_colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
score_labels = ['Size', 'Temperature', 'Orbit', 'Star Stability', 'Distance']

fig, ax = plt.subplots(figsize=(14, 7))
fig.patch.set_facecolor('#0d1117')

bottom = [0] * len(top10)
for col, color, label in zip(score_cols, score_colors, score_labels):
    values = top10[col].values
    bars = ax.bar(top10['pl_name'], values, bottom=bottom,
                  color=color, label=label, edgecolor='#0d1117', linewidth=0.5)
    for bar, val, bot in zip(bars, values, bottom):
        if val > 0:
            ax.text(bar.get_x() + bar.get_width()/2,
                    bot + val/2, str(int(val)),
                    ha='center', va='center',
                    color='white', fontsize=8, fontweight='bold')
    bottom = [b + v for b, v in zip(bottom, values)]

ax.set_title('📊 Score Breakdown — Top 10 Habitable Planets\n(Each color = one scoring factor)',
             fontsize=14, fontweight='bold', color='white', pad=15)
ax.set_ylabel('Score', fontsize=11, color='white')
ax.set_xlabel('Planet Name', fontsize=11, color='white')
plt.xticks(rotation=30, ha='right', fontsize=9)
ax.legend(loc='upper right', facecolor='#161b22',
          labelcolor='white', fontsize=9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#30363d')
ax.spines['bottom'].set_color('#30363d')

plt.tight_layout()
plt.savefig('graph2_breakdown.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Graph 2 saved!")

#GRAPH 3 — Temperature vs Planet Size Scatter Plot

plot_df = df[df['pl_eqt'].notna() & df['pl_rade'].notna()]
plot_df = plot_df[plot_df['pl_eqt'] < 1500]
plot_df = plot_df[plot_df['pl_rade'] < 6]

fig, ax = plt.subplots(figsize=(13, 8))
fig.patch.set_facecolor('#0d1117')

for cls in ['UNINHABITABLE', 'MARGINALLY HABITABLE',
            'POTENTIALLY HABITABLE', 'HIGHLY HABITABLE']:
    grp = plot_df[plot_df['habitability_class'] == cls]
    size = 15 if cls == 'UNINHABITABLE' else 35
    ax.scatter(grp['pl_eqt'], grp['pl_rade'],
               c=color_map[cls], label=cls,
               alpha=0.6, s=size, edgecolors='none')
ax.axvspan(260, 370, alpha=0.08, color='#2ecc71', label='Ideal Temperature Range')
ax.axhspan(0.8, 1.5, alpha=0.08, color='#3498db', label='Earth-like Size Range')

top5 = df.nlargest(5, 'total_score')
for _, planet in top5.iterrows():
    if pd.notna(planet['pl_eqt']) and pd.notna(planet['pl_rade']):
        ax.annotate(planet['pl_name'],
                    xy=(planet['pl_eqt'], planet['pl_rade']),
                    xytext=(10, 5), textcoords='offset points',
                    color='white', fontsize=7,
                    arrowprops=dict(arrowstyle='->', color='white', lw=0.8))

ax.set_xlabel('Equilibrium Temperature (Kelvin)', fontsize=12, color='white')
ax.set_ylabel('Planet Radius (Earth Radii)',       fontsize=12, color='white')
ax.set_title('🌡️ Temperature vs Size of 6,000+ Exoplanets\n(colored by habitability class)',
             fontsize=14, fontweight='bold', color='white', pad=15)
ax.legend(facecolor='#161b22', labelcolor='white', fontsize=9,
          loc='upper right')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#30363d')
ax.spines['bottom'].set_color('#30363d')

plt.tight_layout()
plt.savefig('graph3_scatter.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Graph 3 saved!")

#GRAPH 4 — Habitability Class Pie Chart
class_counts = df['habitability_class'].value_counts()

fig, ax = plt.subplots(figsize=(11, 9))
fig.patch.set_facecolor('#0d1117')

wedges, texts, autotexts = ax.pie(
    class_counts,
    labels=None,                     
    colors=[color_map[c] for c in class_counts.index],
    autopct='%1.1f%%',
    startangle=140,
    pctdistance=0.75,                 
    wedgeprops=dict(edgecolor='#0d1117', linewidth=2),
)

for at in autotexts:
    at.set_color('white')
    at.set_fontweight('bold')
    at.set_fontsize(12)

legend_labels = [
    f"{cls}  ({count:,} planets)"
    for cls, count in zip(class_counts.index, class_counts.values)
]
ax.legend(
    wedges,
    legend_labels,
    loc='lower center',
    bbox_to_anchor=(0.5, -0.12),
    ncol=2,
    fontsize=11,
    facecolor='#1c2128',
    labelcolor='white',
    edgecolor='#30363d',
    framealpha=0.9
)

ax.set_title('🌍 Distribution of All Exoplanets\nby Habitability Class',
             fontsize=15, fontweight='bold', color='white', pad=20)

plt.tight_layout()
plt.savefig('graph4_pie.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Graph 4 saved!")

#GRAPH 5 — Distance from Earth vs Habitability Score

dist_df = df[df['sy_dist'].notna() & (df['sy_dist'] < 2000)]

fig, ax = plt.subplots(figsize=(13, 7))
fig.patch.set_facecolor('#0d1117')

scatter = ax.scatter(
    dist_df['sy_dist'],
    dist_df['total_score'],
    c=dist_df['total_score'],
    cmap='RdYlGn',
    alpha=0.5,
    s=15,
    edgecolors='none'
)

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Habitability Score', color='white')
cbar.ax.yaxis.set_tick_params(color='white')
plt.setp(cbar.ax.yaxis.get_ticklabels(), color='white')

ax.axhline(y=80, color='#2ecc71', linestyle='--',
           alpha=0.7, linewidth=1.5, label='Highly Habitable threshold')
ax.axhline(y=60, color='#f1c40f', linestyle='--',
           alpha=0.7, linewidth=1.5, label='Potentially Habitable threshold')

ax.set_xlabel('Distance from Earth (parsecs)', fontsize=12, color='white')
ax.set_ylabel('Habitability Score',             fontsize=12, color='white')
ax.set_title('📡 Distance from Earth vs Habitability Score\n(closer + higher score = better candidate)',
             fontsize=14, fontweight='bold', color='white', pad=15)
ax.legend(facecolor='#161b22', labelcolor='white', fontsize=9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#30363d')
ax.spines['bottom'].set_color('#30363d')

plt.tight_layout()
plt.savefig('graph5_distance.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Graph 5 saved!")

print("\n🎉 All 5 graphs created and saved to your folder!")