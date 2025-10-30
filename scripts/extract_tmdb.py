import os, time, json, requests
from dotenv import load_dotenv
load_dotenv()
API = os.getenv("TMDB_API_KEY")
BASE = "https://api.themoviedb.org/3"

def get_popular(page):
    return requests.get(f"{BASE}/movie/popular",
        params={"api_key": API, "language":"en-US", "page":page}).json()

all_movies = []
for p in range(1, 3):
    data = get_popular(p)
    all_movies += data.get("results", [])
    time.sleep(0.25)

os.makedirs("data", exist_ok=True)
with open("data/popular_movies.json","w",encoding="utf-8") as f:
    json.dump(all_movies, f, ensure_ascii=False, indent=2)
print(f"Guardadas {len(all_movies)} películas.")