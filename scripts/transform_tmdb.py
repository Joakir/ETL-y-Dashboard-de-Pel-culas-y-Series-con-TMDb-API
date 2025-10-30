import pandas as pd
import json

# 1. Abrir el archivo descargado (raw)
with open("data/popular_movies.json", "r", encoding="utf-8") as f:
    movies = json.load(f)

df = pd.DataFrame(movies)

# 2. Selección de columnas relevantes
df = df[["id", "title", "release_date", "vote_average", "vote_count", "popularity", "genre_ids"]]

# 3. Manejo de fechas
df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
df = df.dropna(subset=["release_date"])

# 4. Manejo de fechas
df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
df = df.dropna(subset=["release_date"])  # eliminamos pelis sin fecha

# 🔹 Convertir Timestamp a string
df["release_date"] = df["release_date"].dt.strftime("%Y-%m-%d")

# 5. Guardar transformado en JSON
clean_movies = df.to_dict(orient="records")

with open("data/movies_clean.json", "w", encoding="utf-8") as f:
    json.dump(clean_movies, f, ensure_ascii=False, indent=2)

print(f"✅ Transformación lista, guardado en data/movies_clean.json con {len(clean_movies)} películas.")

# --- NORMALIZACIÓN ---

# A) Guardar películas SIN la lista de géneros
movies_clean = df.drop(columns=["genre_ids"]).to_dict(orient="records")

with open("data/movies_clean.json", "w", encoding="utf-8") as f:
    json.dump(movies_clean, f, ensure_ascii=False, indent=2)

# B) Crear tabla relacional movie-genre
movie_genres = []
for _, row in df.iterrows():
    for g in row["genre_ids"]:
        movie_genres.append({"movie_id": row["id"], "genre_id": g})

with open("data/movie_genres.json", "w", encoding="utf-8") as f:
    json.dump(movie_genres, f, ensure_ascii=False, indent=2)

print(f"✅ Normalización lista:")
print(f"- {len(movies_clean)} películas en data/movies_clean.json")
print(f"- {len(movie_genres)} relaciones movie-genre en data/movie_genres.json")

