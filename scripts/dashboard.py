# scripts/dashboard.py
import streamlit as st
import pandas as pd
import sqlite3

# Conectar a la base
conn = sqlite3.connect("../data/movies.db")
df = pd.read_sql_query("SELECT * FROM movies", conn)

st.title("🎬 Dashboard de Películas TMDb")

# Top 10 películas por voto promedio
st.subheader("Top 10 películas por voto promedio")
top10 = df.sort_values("vote_average", ascending=False).head(10)
st.dataframe(top10[["title", "vote_average", "vote_count"]])

# Promedio de voto por año
st.subheader("Promedio de voto por año")
df['year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year
avg_by_year = df.groupby('year')['vote_average'].mean().reset_index()
st.line_chart(avg_by_year.rename(columns={"vote_average":"Promedio"}).set_index("year"))

# Película más popular
st.subheader("Película más popular")
most_popular = df.loc[df['popularity'].idxmax()]
st.write(f"{most_popular['title']} con popularidad {most_popular['popularity']}")
