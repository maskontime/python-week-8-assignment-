# analysis.py
"""
Data Cleaning and Visualization Script for CORD-19 Metadata
"""

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import matplotlib

# -----------------------------
# Load and clean data
# -----------------------------
def load_and_clean_data(filepath="metadata_sample2.csv"):
    df = pd.read_csv(filepath)

    # Drop columns with 100% missing
    df_clean = df.drop(columns=["mag_id", "who_covidence_id", "arxiv_id", "s2_id"], errors="ignore")

    # Convert publish_time to datetime
    df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")

    # Extract year
    df_clean["year"] = df_clean["publish_time"].dt.year

    # Abstract word count
    df_clean["abstract_word_count"] = df_clean["abstract"].fillna("").apply(lambda x: len(str(x).split()))

    return df_clean


# -----------------------------
# Visualization Functions
# -----------------------------
def plot_publications_by_year(df):
    year_counts = df["year"].value_counts().sort_index()
    plt.figure(figsize=(8, 5))
    plt.bar(year_counts.index, year_counts.values)
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.savefig("publications_by_year.png")
    plt.close()


def plot_top_journals(df):
    top_journals = df["journal"].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    top_journals.plot(kind="bar")
    plt.title("Top 10 Journals Publishing Research")
    plt.xlabel("Journal")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("top_journals.png")
    plt.close()


def plot_wordcloud_titles(df):
    titles_text = " ".join(df["title"].dropna().astype(str).tolist())
    font_path = matplotlib.matplotlib_fname().replace("matplotlibrc", "fonts/ttf/DejaVuSans.ttf")
    wordcloud = WordCloud(width=800, height=400, background_color="white", font_path=font_path).generate(titles_text)
    plt.figure(figsize=(10, 6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.savefig("titles_wordcloud.png")
    plt.close()


def plot_source_distribution(df):
    source_counts = df["source_x"].value_counts()
    plt.figure(figsize=(8, 5))
    source_counts.plot(kind="bar")
    plt.title("Distribution of Papers by Source")
    plt.xlabel("Source")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("source_distribution.png")
    plt.close()


# -----------------------------
# Main Function
# -----------------------------
if __name__ == "__main__":
    df_clean = load_and_clean_data()

    # Generate all plots
    plot_publications_by_year(df_clean)
    plot_top_journals(df_clean)
    plot_wordcloud_titles(df_clean)
    plot_source_distribution(df_clean)

    print("✅ Analysis complete! Charts saved as PNG files.")
