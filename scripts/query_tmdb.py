import sqlite3
import pandas as pd

# Conectar a la base
conn = sqlite3.connect("../data/movies.db")
cur = conn.cursor()

# Ver cuántas películas hay
cur.execute("SELECT COUNT(*) FROM movies")
count = cur.fetchone()[0]
print(f"🎬 Hay {count} películas cargadas en la base.\n")

# Ver las primeras 5
cur.execute("SELECT id, title, release_date, vote_average FROM movies LIMIT 5")
rows = cur.fetchall()
for row in rows:
    print(row)
print("\n")

# Usar pandas para análisis más avanzados
print("🔍 Consultas SQL + pandas\n")

# 1️⃣ Top 10 películas con mayor puntaje promedio
q1 = """
SELECT title, vote_average, vote_count
FROM movies
ORDER BY vote_average DESC
LIMIT 10
"""
top_movies = pd.read_sql_query(q1, conn)
print("🎬 Top 10 películas con mejor puntaje promedio:")
print(top_movies, "\n")

# 2️⃣ Promedio de puntaje por año
q2 = """
SELECT 
    SUBSTR(release_date, 1, 4) AS year,
    AVG(vote_average) AS avg_rating,
    COUNT(*) AS total_movies
FROM movies
WHERE release_date IS NOT NULL AND release_date != ''
GROUP BY year
ORDER BY year
"""
avg_by_year = pd.read_sql_query(q2, conn)
print("📆 Promedio de puntaje por año:")
print(avg_by_year.head(10), "\n")

# 3️⃣ Película más popular
q3 = """
SELECT title, popularity, vote_average
FROM movies
ORDER BY popularity DESC
LIMIT 1
"""
most_popular = pd.read_sql_query(q3, conn)
print("🔥 Película más popular:")
print(most_popular)

conn.close()
