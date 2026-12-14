
"""
Movie & Book Recommender
Day 21 Final Project - M&T TechnoGuide Infosoft AI Internship
Tech: Python (lists, dictionaries), Pandas, Streamlit
"""

import random
import pandas as pd
import streamlit as st

# ---------------------------------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------------------------------
st.set_page_config(
    page_title="Movie & Book Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------------------------------------------
# 2. MOVIE DATA
# ---------------------------------------------------------------
MOVIES = [
    ("3 Idiots", 2009, "Comedy", "Happy", 8.4),
    ("Hera Pheri", 2000, "Comedy", "Happy", 8.2),
    ("PK", 2014, "Comedy", "Happy", 8.1),
    ("Chhichhore", 2019, "Comedy", "Motivated", 7.3),
    ("The Hangover", 2009, "Comedy", "Happy", 7.7),
    ("Inception", 2010, "Sci-Fi", "Curious", 8.8),
    ("Interstellar", 2014, "Sci-Fi", "Curious", 8.7),
    ("The Matrix", 1999, "Sci-Fi", "Thrilled", 8.7),
    ("The Dark Knight", 2008, "Action", "Thrilled", 9.0),
    ("Avengers: Endgame", 2019, "Action", "Thrilled", 8.4),
    ("Mad Max: Fury Road", 2015, "Action", "Thrilled", 8.1),
    ("The Shawshank Redemption", 1994, "Drama", "Emotional", 9.3),
    ("Dangal", 2016, "Drama", "Motivated", 8.3),
    ("Lagaan", 2001, "Drama", "Motivated", 8.1),
    ("Swades", 2004, "Drama", "Emotional", 8.2),
    ("Gully Boy", 2019, "Drama", "Motivated", 7.9),
    ("Titanic", 1997, "Romance", "Emotional", 7.9),
    ("Jab We Met", 2007, "Romance", "Happy", 7.9),
    ("The Notebook", 2004, "Romance", "Emotional", 7.8),
    ("Andhadhun", 2018, "Thriller", "Thrilled", 8.2),
    ("Drishyam", 2015, "Thriller", "Thrilled", 8.2),
    ("Parasite", 2019, "Thriller", "Curious", 8.5),
    ("Gone Girl", 2014, "Thriller", "Thrilled", 8.1),
    ("Toy Story", 1995, "Animation", "Relaxed", 8.3),
    ("Coco", 2017, "Animation", "Emotional", 8.4),
    ("Zootopia", 2016, "Animation", "Relaxed", 8.0),
    ("Spider-Man: Into the Spider-Verse", 2018, "Animation", "Happy", 8.4),
    ("The Conjuring", 2013, "Horror", "Thrilled", 7.5),
    ("Get Out", 2017, "Horror", "Thrilled", 7.7),
]

# ---------------------------------------------------------------
# 3. BOOK DATA
# ---------------------------------------------------------------
BOOKS = [
    ("Atomic Habits", "James Clear", "Self-Help", "Motivated", 4.4),
    ("Ikigai", "Hector Garcia & Francesc Miralles", "Self-Help", "Relaxed", 4.1),
    ("Deep Work", "Cal Newport", "Self-Help", "Motivated", 4.2),
    ("Think and Grow Rich", "Napoleon Hill", "Self-Help", "Motivated", 4.2),
    ("The Alchemist", "Paulo Coelho", "Fiction", "Relaxed", 3.9),
    ("Malgudi Days", "R.K. Narayan", "Fiction", "Relaxed", 4.2),
    ("To Kill a Mockingbird", "Harper Lee", "Fiction", "Emotional", 4.3),
    ("The Kite Runner", "Khaled Hosseini", "Fiction", "Emotional", 4.3),
    ("Five Point Someone", "Chetan Bhagat", "Comedy", "Happy", 3.4),
    ("Harry Potter and the Philosopher's Stone", "J.K. Rowling", "Fantasy", "Happy", 4.5),
    ("The Hobbit", "J.R.R. Tolkien", "Fantasy", "Curious", 4.3),
    ("The Immortals of Meluha", "Amish Tripathi", "Fantasy", "Curious", 3.9),
    ("Dune", "Frank Herbert", "Sci-Fi", "Curious", 4.3),
    ("Ender's Game", "Orson Scott Card", "Sci-Fi", "Thrilled", 4.3),
    ("The Martian", "Andy Weir", "Sci-Fi", "Curious", 4.4),
    ("1984", "George Orwell", "Sci-Fi", "Thrilled", 4.2),
    ("The Da Vinci Code", "Dan Brown", "Thriller", "Thrilled", 3.8),
    ("Gone Girl", "Gillian Flynn", "Thriller", "Thrilled", 4.1),
    ("The Girl with the Dragon Tattoo", "Stieg Larsson", "Thriller", "Thrilled", 4.1),
    ("Pride and Prejudice", "Jane Austen", "Romance", "Relaxed", 4.3),
    ("The Fault in Our Stars", "John Green", "Romance", "Emotional", 4.2),
    ("2 States", "Chetan Bhagat", "Romance", "Happy", 3.5),
    ("Sapiens", "Yuval Noah Harari", "Non-Fiction", "Curious", 4.4),
    ("Wings of Fire", "A.P.J. Abdul Kalam", "Biography", "Motivated", 4.3),
    ("Rich Dad Poor Dad", "Robert Kiyosaki", "Business", "Motivated", 4.1),
    ("The Psychology of Money", "Morgan Housel", "Business", "Curious", 4.4),
    ("Zero to One", "Peter Thiel", "Business", "Curious", 4.2),
    ("The Lean Startup", "Eric Ries", "Business", "Motivated", 4.1),
    ("Life 3.0", "Max Tegmark", "Technology", "Curious", 4.0),
    ("Python Crash Course", "Eric Matthes", "Technology", "Curious", 4.5),
]

# ---------------------------------------------------------------
# 4. CONVERT DATA INTO PANDAS DATAFRAMES
# ---------------------------------------------------------------
movies_df = pd.DataFrame(
    MOVIES,
    columns=["Title", "Year", "Genre", "Mood", "Rating"]
)

books_df = pd.DataFrame(
    BOOKS,
    columns=["Title", "Author", "Genre", "Mood", "Rating"]
)

# ---------------------------------------------------------------
# 5. RECOMMENDATION FUNCTION
# ---------------------------------------------------------------
def show_recommendations(df, kind, max_rating):

    col1, col2 = st.columns(2)

    genre = col1.selectbox(
        "Genre",
        ["Any"] + sorted(df["Genre"].unique()),
        key=kind + "g"
    )

    mood = col2.selectbox(
        "Mood",
        ["Any"] + sorted(df["Mood"].unique()),
        key=kind + "m"
    )

    min_rating = st.slider(
        "Minimum rating",
        0.0,
        max_rating,
        0.0,
        0.1,
        key=kind + "r"
    )

    result = df.copy()

    if genre != "Any":
        result = result[result["Genre"] == genre]

    if mood != "Any":
        result = result[result["Mood"] == mood]

    result = result[result["Rating"] >= min_rating]

    result = result.sort_values(
        "Rating",
        ascending=False
    )

    if result.empty:
        st.warning("No matches found. Try changing the filters.")
        return

    st.subheader(f"Found {len(result)} {kind}(s) for you")

    # Surprise recommendation
    if st.button("🎲 Surprise me!", key=kind + "s"):

        pick = result.iloc[random.randrange(len(result))]

        st.success(
            f"Try this: **{pick['Title']}** "
            f"(Rating: {pick['Rating']})"
        )

        st.balloons()

    # Display recommendation cards
    for _, row in result.iterrows():

        with st.container(border=True):

            st.markdown(f"### {row['Title']}")

            if kind == "movie":

                st.write(
                    f"📅 {row['Year']} | "
                    f"🎭 {row['Genre']} | "
                    f"😊 {row['Mood']} | "
                    f"⭐ {row['Rating']}/10"
                )

            else:

                st.write(
                    f"✍️ {row['Author']} | "
                    f"📚 {row['Genre']} | "
                    f"😊 {row['Mood']} | "
                    f"⭐ {row['Rating']}/5"
                )

    # Ratings chart
    st.subheader("Ratings chart")

    st.bar_chart(
        result.set_index("Title")["Rating"]
    )

# ---------------------------------------------------------------
# 6. STREAMLIT WEBSITE
# ---------------------------------------------------------------
st.title("🎬📚 Movie & Book Recommender")

st.caption(
    "Pick a genre and your mood, "
    "and get suggestions instantly."
)

tab_movies, tab_books, tab_about = st.tabs(
    ["🎬 Movies", "📚 Books", "ℹ️ About"]
)

with tab_movies:

    show_recommendations(
        movies_df,
        "movie",
        10.0
    )

with tab_books:

    show_recommendations(
        books_df,
        "book",
        5.0
    )

with tab_about:

    st.markdown("""
    **How it works**

    1. Movie and book data is stored in Python lists.
    2. Pandas turns the lists into tables (DataFrames).
    3. Your genre, mood and rating choices filter the table.
    4. Results are sorted by rating and shown as cards with a chart.

    **Tech stack:** Python, Pandas, Streamlit

    **Note:** Ratings are approximate and used for demo purposes.
    """)

st.divider()

st.caption(
    "Day 21 Final Project | M&T TechnoGuide Infosoft AI Internship"
)
