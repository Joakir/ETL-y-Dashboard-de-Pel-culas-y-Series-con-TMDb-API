import os, requests
from dotenv import load_dotenv
load_dotenv()
key = os.getenv("TMDB_API_KEY")
r = requests.get("https://api.themoviedb.org/3/genre/movie/list",
                params={"api_key": key, "language":"en-US"})
print("Status:", r.status_code)
print("Keys:", list(r.json().keys())[:5])
