import pandas as pd
import numpy as np

df = pd.read_csv('exoplanets_raw.csv', comment='#')
cols_needed = [
    'pl_name', 'pl_rade', 'pl_masse', 'pl_orbper',
    'pl_eqt', 'st_teff', 'st_rad', 'st_mass', 'sy_dist'
]
df = df[cols_needed].drop_duplicates(subset='pl_name')

df['hostname'] = df['pl_name'].str.strip().str.rsplit(' ', n=1).str[0]

# ──> Calculate stellar luminosity from physics
#Formula: L = R² × (T / 5778)⁴
#Where R = star radius (solar), T = star temperature (Kelvin)
#5778K is our Sun's temperature
df['st_luminosity'] = (
    df['st_rad'] ** 2 * (df['st_teff'] / 5778) ** 4
)

# ──> Calculate orbital distance using Kepler's 3rd Law
#Formula: a = (T_years² × M_star) ^ (1/3)
#Where T = orbital period in years, M = star mass in solar masses
df['pl_orbper_years'] = df['pl_orbper'] / 365.25
df['pl_orbsmax'] = (
    (df['pl_orbper_years'] ** 2) * df['st_mass']
) ** (1/3)

df.drop(columns=['pl_orbper_years'], inplace=True)

print("✅ Derived columns created successfully!")
print(f"   Sample st_luminosity: {df['st_luminosity'].dropna().iloc[0]:.4f} (Sun = 1.0)")
print(f"   Sample pl_orbsmax:    {df['pl_orbsmax'].dropna().iloc[0]:.4f} AU")

stars_df = df[[
    'hostname', 'st_teff', 'st_rad',
    'st_mass', 'st_luminosity', 'sy_dist'
]].drop_duplicates(subset='hostname').copy()

stars_df.columns = [
    'star_name', 'st_teff', 'st_rad',
    'st_mass', 'st_luminosity', 'sy_dist'
]

planets_df = df[[
    'pl_name', 'hostname', 'pl_rade',
    'pl_masse', 'pl_orbper', 'pl_eqt', 'pl_orbsmax'
]].copy()

stars_df.to_csv('stars_clean.csv', index=False)
planets_df.to_csv('planets_clean.csv', index=False)

print(f"\n✅ Stars saved:   {len(stars_df)} stars  → stars_clean.csv")
print(f"✅ Planets saved: {len(planets_df)} planets → planets_clean.csv")
print("\n--- Sample Stars ---")
print(stars_df.head(3).to_string())
print("\n--- Sample Planets ---")
print(planets_df.head(3).to_string())