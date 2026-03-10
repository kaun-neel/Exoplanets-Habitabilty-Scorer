import pandas as pd
import mysql.connector
import math

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='*******', 
    database='nasa_exoplanets'
)
cursor = conn.cursor()
print("✅ Connected to MySQL!")

def clean(val):
    if val is None:
        return None
    try:
        if math.isnan(float(val)):
            return None
    except:
        pass
    return val

stars_df = pd.read_csv('stars_clean.csv')

stars_imported = 0
for _, row in stars_df.iterrows():
    cursor.execute("""
        INSERT INTO star_systems 
        (star_name, st_teff, st_rad, st_mass, st_luminosity, sy_dist)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        clean(row['star_name']),
        clean(row['st_teff']),
        clean(row['st_rad']),
        clean(row['st_mass']),
        clean(row['st_luminosity']),
        clean(row['sy_dist'])
    ))
    stars_imported += 1

conn.commit()
print(f"✅ Stars imported: {stars_imported} rows")

planets_df = pd.read_csv('planets_clean.csv')

planets_imported = 0
planets_skipped  = 0

for _, row in planets_df.iterrows():
    cursor.execute(
        "SELECT star_id FROM star_systems WHERE star_name = %s",
        (clean(row['hostname']),)
    )
    result = cursor.fetchone()

    if result:
        star_id = result[0]
        cursor.execute("""
            INSERT INTO exoplanets
            (star_id, pl_name, pl_rade, pl_masse, pl_orbper, pl_eqt, pl_orbsmax)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            star_id,
            clean(row['pl_name']),
            clean(row['pl_rade']),
            clean(row['pl_masse']),
            clean(row['pl_orbper']),
            clean(row['pl_eqt']),
            clean(row['pl_orbsmax'])
        ))
        planets_imported += 1
    else:
        planets_skipped += 1

conn.commit()
print(f"✅ Planets imported: {planets_imported} rows")
print(f"⚠️  Planets skipped (no matching star): {planets_skipped} rows")

cursor.execute("""
    INSERT INTO habitable_zone (star_id, hz_inner_au, hz_outer_au)
    SELECT
        star_id,
        ROUND(SQRT(st_luminosity / 1.1), 4) AS hz_inner_au,
        ROUND(SQRT(st_luminosity / 0.53), 4) AS hz_outer_au
    FROM star_systems
    WHERE st_luminosity IS NOT NULL
""")
conn.commit()
print("✅ Habitable zones calculated!")

#── Final counts
cursor.execute("SELECT COUNT(*) FROM star_systems")
print(f"\n📊 star_systems table:   {cursor.fetchone()[0]} rows")

cursor.execute("SELECT COUNT(*) FROM exoplanets")
print(f"📊 exoplanets table:     {cursor.fetchone()[0]} rows")

cursor.execute("SELECT COUNT(*) FROM habitable_zone")
print(f"📊 habitable_zone table: {cursor.fetchone()[0]} rows")

cursor.close()
conn.close()
print("\n🚀 All data imported! Ready for Phase 4.")
