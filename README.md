<div align="center">

```
███████╗██╗  ██╗ ██████╗ ██████╗ ██╗      █████╗ ███╗   ██╗███████╗████████╗
██╔════╝╚██╗██╔╝██╔═══██╗██╔══██╗██║     ██╔══██╗████╗  ██║██╔════╝╚══██╔══╝
█████╗   ╚███╔╝ ██║   ██║██████╔╝██║     ███████║██╔██╗ ██║█████╗     ██║   
██╔══╝   ██╔██╗ ██║   ██║██╔═══╝ ██║     ██╔══██║██║╚██╗██║██╔══╝     ██║   
███████╗██╔╝ ██╗╚██████╔╝██║     ███████╗██║  ██║██║ ╚████║███████╗   ██║   
╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ╚═╝   
```

# 🪐 NASA Exoplanet Habitability Scorer

### *A SQL Data Engineering & Astrobiology Case Study*

**Ranking 6,138 real exoplanets by their potential to support life — built entirely in SQL.**

<br/>

[![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualisation-11557C?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![NASA](https://img.shields.io/badge/Data-NASA%20Exoplanet%20Archive-FC3D21?style=for-the-badge&logo=nasa&logoColor=white)](https://exoplanetarchive.ipac.caltech.edu/)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

<br/>

> *"The universe is under no obligation to make sense to you."*
> — Neil deGrasse Tyson

</div>

---

## 🌌 What Is This?

This project is a **fully functional Exoplanet Habitability Scoring Engine** — built entirely in SQL — that ingests real observational data from NASA's Planetary Systems Composite Parameters archive and ranks every known exoplanet by its potential to host life.

It's not a toy dataset. It's **6,138 confirmed exoplanets** across **4,610 host star systems**, processed through a scientifically grounded, multi-factor weighted algorithm that evaluates each planet on five independent dimensions — and assigns a score out of 100.

This project exists to prove one thing: **SQL is not just for business reporting.** It can implement real scientific algorithms, derive missing values from physics equations, and produce publication-ready analytical output — all without leaving the query editor.

---

## 🚀 Key Findings at a Glance

| Metric | Value |
|--------|-------|
| 🔭 Exoplanets Analysed | **6,138** confirmed planets |
| ⭐ Host Stars Processed | **4,610** unique star systems |
| ❌ Uninhabitable | **76.7%** (1,498 planets) |
| 🟡 Marginally Habitable | **22.0%** (429 planets) |
| 🟢 Potentially Habitable | **~1.1%** (25 planets) |
| 💚 Highly Habitable | **<0.2%** (1 planet — Kepler-1544 b, score: **88/100**) |

---

## 🏆 Top 5 Most Habitable Exoplanets

| Rank | Planet | Score | Classification |
|------|--------|-------|----------------|
| 🥇 1 | **Kepler-1544 b** | 88 / 100 | 💚 Highly Habitable |
| 🥈 2 | **LP 890-9 c** | 77 / 100 | 🟡 Potentially Habitable |
| 🥉 3 | **Kepler-1341 b** | 72 / 100 | 🟡 Potentially Habitable |
| 4 | **Kepler-1540 b** | 72 / 100 | 🟡 Potentially Habitable |
| 5 | **Kepler-22 b** | 72 / 100 | 🟡 Potentially Habitable |

---

## 🧬 The Scoring Algorithm

Each planet is evaluated on **5 independent dimensions**, for a maximum total of **100 points**:

```
┌─────────────────────┬──────────┬────────────────────────────────────────────┐
│ Dimension           │ Max Pts  │ Criteria                                   │
├─────────────────────┼──────────┼────────────────────────────────────────────┤
│ 🌍 Planet Size      │   20 pts │ 0.8–1.5 Earth radii = 20 pts (rocky,      │
│                     │          │ atmosphere-capable)                         │
├─────────────────────┼──────────┼────────────────────────────────────────────┤
│ 🌡️ Temperature      │   25 pts │ 260–320 K = 25 pts (liquid water sweet     │
│                     │          │ spot near 290 K)                            │
├─────────────────────┼──────────┼────────────────────────────────────────────┤
│ 🔄 Habitable Zone   │   25 pts │ Inside HZ = 25 pts; within 15% of edge    │
│    Orbit            │          │ = 12 pts                                    │
├─────────────────────┼──────────┼────────────────────────────────────────────┤
│ ⭐ Star Stability    │   20 pts │ G/K-type stars (4000–7000 K,              │
│                     │          │ 0.5–1.4 solar masses) = 20 pts             │
├─────────────────────┼──────────┼────────────────────────────────────────────┤
│ 📡 Distance         │   10 pts │ <20 pc = 10 pts; <100 pc = 7 pts;         │
│    from Earth       │          │ <500 pc = 4 pts (follow-up feasibility)    │
└─────────────────────┴──────────┴────────────────────────────────────────────┘
```

### Habitability Tiers

```
Score 80–100  ██████████  💚 HIGHLY HABITABLE      → Prime candidate for life
Score 60–79   ████████░░  🟡 POTENTIALLY HABITABLE  → Warrants further study
Score 40–59   ██████░░░░  🟠 MARGINALLY HABITABLE   → Significant limiting factors
Score  0–39   ████░░░░░░  🔴 UNINHABITABLE          → Fails on multiple dimensions
```

---

## 🗄️ Database Schema

The database is designed in **Third Normal Form (3NF)** — star attributes are stored once and referenced by all associated planets via foreign keys, mirroring industry-standard data warehouse patterns.

```
star_systems (4,610 rows)
├── star_id  PK
├── st_teff, st_rad, st_mass
└── st_luminosity  ← DERIVED via Stefan–Boltzmann Law: L = R² × (T/5778)⁴
        │
        │  1:many
        ▼
exoplanets (6,138 rows)
├── planet_id  PK
├── star_id    FK → star_systems
├── pl_name, pl_rade, pl_eqt, pl_orbper, sy_dist
└── pl_orbsmax  ← DERIVED via Kepler's Third Law: a = (T_yr² × M_star)^(1/3)
        │
        │  1:1
        ▼
habitable_zone (3,713 rows)              habitability_scores
├── star_id  FK → star_systems     ◄──── ├── planet_id  FK → exoplanets
├── hz_inner_au                          ├── size_score, temp_score
└── hz_outer_au                          ├── orbit_score, star_score, dist_score
                                         ├── total_score  (max 100)
                                         ├── global_rank  (RANK() window fn)
                                         └── classification_tier
```

---

## ⚙️ SQL Techniques Demonstrated

This project is designed as a **portfolio piece** showcasing advanced SQL competencies applied to a real scientific problem:

| SQL Concept | Application |
|-------------|-------------|
| **Relational Schema Design** | 4-table normalised structure with PK/FK constraints |
| **Common Table Expressions** | 4-layer CTE pipeline: HZ calc → scoring → totals → ranking |
| **CASE Expressions** | Multi-tier scoring logic across 5 dimensions per planet |
| **Multi-table JOINs** | 3-way JOIN linking exoplanets, star_systems, habitable_zone |
| **Window Functions** | `RANK() OVER()` to produce a global habitability leaderboard |
| **Aggregate Functions** | `COUNT`, `AVG`, `GROUP BY` for class distribution analysis |
| **NULL Handling** | `IS NOT NULL` filters ensuring only scoreable planets are ranked |
| **INSERT … SELECT** | Bulk population of habitable_zone from computed star data |
| **Derived Calculations** | `SQRT()`, `ROUND()`, `POWER()` for physics-based column derivation |

---

## 📊 Visualisations

Five charts were produced in Python (Matplotlib + Seaborn) directly from MySQL query output:

| # | Chart | What It Shows |
|---|-------|---------------|
| 1 | **Top 20 Most Habitable Planets** | Ranked bar chart — Kepler-1544 b leads at 88/100 |
| 2 | **Score Breakdown (Top 10)** | Stacked bars showing per-factor contribution for each planet |
| 3 | **Temperature vs. Size Scatter** | 6,000+ planets colour-coded by habitability class |
| 4 | **Habitability Class Distribution** | Pie chart — 76.7% uninhabitable, only 1 highly habitable |
| 5 | **Distance vs. Habitability Score** | Proximity to Earth plotted against total score |

---

## 📁 Project Structure

```
nasa-exoplanet-habitability/
│
├── data/
│   └── PSCompPars_*.csv          # Raw NASA Exoplanet Archive export
│
├── sql/
│   ├── 01_schema.sql             # Table definitions (3NF, PK/FK)
│   ├── 02_import.sql             # Data loading & cleaning
│   ├── 03_derived_columns.sql    # Stefan–Boltzmann & Kepler derivations
│   ├── 04_habitable_zone.sql     # HZ boundary computation
│   ├── 05_scoring_engine.sql     # 5-factor CTE scoring pipeline
│   └── 06_analysis_queries.sql   # Distribution stats & leaderboard
│
├── python/
│   ├── connect.py                # MySQL → pandas connector
│   ├── graph1_top20.py           # Top 20 bar chart
│   ├── graph2_breakdown.py       # Score breakdown stacked bar
│   ├── graph3_scatter.py         # Temperature vs size scatter
│   ├── graph4_pie.py             # Habitability distribution pie
│   └── graph5_distance.py        # Distance vs score scatter
│
├── outputs/
│   ├── graph1_top20.png
│   ├── graph2_breakdown.png
│   ├── graph3_scatter.png
│   ├── graph4_pie.png
│   └── graph5_distance.png
│
├── NASA_Exoplanet_Case_Study.pdf # Full written case study
└── README.md
```

---

## 🛠️ Setup & Usage

### Prerequisites

```bash
# Required
MySQL 8.0+
Python 3.10+

# Python dependencies
pip install pandas matplotlib seaborn mysql-connector-python
```

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/nasa-exoplanet-habitability.git
cd nasa-exoplanet-habitability
```

### 2. Download the NASA Dataset

Go to [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) → Planetary Systems Composite Parameters (PSCompPars) → Download as CSV → place in `/data/`

### 3. Set Up the Database

```bash
mysql -u root -p < sql/01_schema.sql
mysql -u root -p < sql/02_import.sql
mysql -u root -p < sql/03_derived_columns.sql
mysql -u root -p < sql/04_habitable_zone.sql
mysql -u root -p < sql/05_scoring_engine.sql
```

### 4. Run the Scoring Engine

```sql
-- Run inside MySQL to populate the leaderboard
SOURCE sql/05_scoring_engine.sql;

-- Preview top results
SELECT planet_name, total_score, global_rank, classification_tier
FROM habitability_scores
ORDER BY global_rank
LIMIT 20;
```

### 5. Generate Charts

```bash
python python/graph1_top20.py
python python/graph2_breakdown.py
python python/graph3_scatter.py
python python/graph4_pie.py
python python/graph5_distance.py
```

---

## 📐 Physics Behind the Derivations

Two critical values were mathematically derived in SQL when missing from the NASA dataset:

**Stellar Luminosity** (Stefan–Boltzmann Law):
```
L = R² × (T_eff / 5778)⁴
```
Where `R` = stellar radius in solar radii, `T_eff` = effective surface temperature in Kelvin, and `5778` is the Sun's effective temperature.

**Orbital Semi-Major Axis** (Kepler's Third Law):
```
a = (T_yr² × M_star)^(1/3)
```
Where `T_yr` = orbital period converted to years, `M_star` = stellar mass in solar masses, and `a` is the result in AU.

---

## 🔭 Data Source

All data sourced from the **NASA Exoplanet Archive** — specifically the *Planetary Systems Composite Parameters (PSCompPars)* table.

- 🌐 [exoplanetarchive.ipac.caltech.edu](https://exoplanetarchive.ipac.caltech.edu/)
- Updated regularly as new exoplanets are confirmed by Kepler, TESS, and JWST missions
- Freely available for research and educational use

---

## 🔮 Future Extensions

- [ ] Incorporate JWST atmospheric composition data as a 6th scoring dimension
- [ ] Add a geological activity score based on stellar age proxies
- [ ] Build a web dashboard interface over the MySQL backend (Flask/Streamlit)
- [ ] Extend to include binary star system habitability modelling
- [ ] Connect to live NASA API for real-time leaderboard updates

---

## 👤 Author

**Indraneel Bose**
*SQL Developer | Data Engineering Portfolio Project*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourprofile)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)

---

## 📄 License

This project is licensed under the MIT License. The underlying NASA dataset is publicly available and free to use for educational and research purposes.

---

<div align="center">

*Built with SQL, curiosity, and a deep respect for the 6,138 worlds we've found so far.*

**⭐ If you found this interesting, please star the repository!**

</div>
