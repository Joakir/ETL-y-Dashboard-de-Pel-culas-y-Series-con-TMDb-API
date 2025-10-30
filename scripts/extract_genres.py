import os, requests, json
from dotenv import load_dotenv

load_dotenv()
API = os.getenv("TMDB_API_KEY")
BASE = "https://api.themoviedb.org/3"

def get_genres():
    url = f"{BASE}/genre/movie/list"
    r = requests.get(url, params={"api_key": API, "language": "en-US"})
    r.raise_for_status()
    return r.json().get("genres", [])

genres = get_genres()

# Guardar en JSON
os.makedirs("data", exist_ok=True)
with open("data/genres.json", "w", encoding="utf-8") as f:
    json.dump(genres, f, ensure_ascii=False, indent=2)

print(f"✅ Guardados {len(genres)} géneros en data/genres.json")
  