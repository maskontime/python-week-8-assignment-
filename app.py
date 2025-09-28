# app.py
"""
Interactive Streamlit App for CORD-19 Metadata
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import matplotlib

# -----------------------------
# Load and clean data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample2.csv")

    df_clean = df.drop(columns=["mag_id", "who_covidence_id", "arxiv_id", "s2_id"], errors="ignore")
    df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")
    df_clean["year"] = df_clean["publish_time"].dt.year
    df_clean["abstract_word_count"] = df_clean["abstract"].fillna("").apply(lambda x: len(str(x).split()))

    return df_clean

df_clean = load_data()

# -----------------------------
# Streamlit App Layout
# -----------------------------
st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the metadata dataset.")

# Data Preview
st.subheader("🔍 Data Sample")
st.dataframe(df_clean.head(20))

# Year filter
year_min, year_max = int(df_clean["year"].min()), int(df_clean["year"].max())
year_range = st.slider("Select year range", year_min, year_max, (year_min, year_max))
filtered = df_clean[(df_clean["year"] >= year_range[0]) & (df_clean["year"] <= year_range[1])]

# -----------------------------
# Visualizations
# -----------------------------

# 1. Publications by Year
st.subheader("📅 Publications by Year")
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8,5))
ax.bar(year_counts.index, year_counts.values)
st.pyplot(fig)

# 2. Top Journals
st.subheader("🏢 Top 10 Journals")
top_journals = filtered["journal"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8,5))
top_journals.plot(kind="bar", ax=ax)
plt.xticks(rotation=45, ha="right")
st.pyplot(fig)

# 3. Word Cloud of Titles
st.subheader("☁️ Word Cloud of Titles")
titles_text = " ".join(filtered["title"].dropna().astype(str).tolist())
font_path = matplotlib.matplotlib_fname().replace("matplotlibrc", "fonts/ttf/DejaVuSans.ttf")
wordcloud = WordCloud(width=800, height=400, background_color="white", font_path=font_path).generate(titles_text)
fig, ax = plt.subplots(figsize=(10,6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# 4. Distribution by Source
st.subheader("📚 Distribution by Source")
source_counts = filtered["source_x"].value_counts()
fig, ax = plt.subplots(figsize=(6,4))
source_counts.plot(kind="bar", ax=ax)
plt.xticks(rotation=0)
st.pyplot(fig)

st.write("✅ Built with Streamlit, Pandas, and Matplotlib.")
