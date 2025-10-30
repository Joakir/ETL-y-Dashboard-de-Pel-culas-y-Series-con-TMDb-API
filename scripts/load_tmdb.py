import sqlite3
import json
import os

# 1. Conectar a la base (se crea si no existe)
conn = sqlite3.connect("data/movies.db")
cur = conn.cursor()

# 2. Crear tabla (DROP para regenerar limpio cada vez)
cur.execute("DROP TABLE IF EXISTS movies")
cur.execute("""
CREATE TABLE movies (
    id INTEGER PRIMARY KEY,
    title TEXT,
    release_date TEXT,
    vote_average REAL,
    vote_count INTEGER,
    popularity REAL
)
""")

# 3. Leer el JSON limpio
with open("data/movies_clean.json", "r", encoding="utf-8") as f:
    movies = json.load(f)

# 4. Insertar datos
for m in movies:
    cur.execute("""
        INSERT INTO movies (id, title, release_date, vote_average, vote_count, popularity)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        m.get("id"),
        m.get("title"),
        m.get("release_date"),
        m.get("vote_average"),
        m.get("vote_count"),
        m.get("popularity")
    ))

conn.commit()
conn.close()

print(f"✅ Cargadas {len(movies)} películas en movies.db")