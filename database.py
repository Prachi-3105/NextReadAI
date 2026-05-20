import sqlite3
import pandas as pd

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect("db/books.db")

    def create_tables(self):
        books = pd.read_csv(
            "data/Books.csv",
            sep=';',
            encoding='latin-1',
            on_bad_lines='skip',
            low_memory=False
        )

        ratings = pd.read_csv(
            "data/Ratings.csv",
            sep=';',
            encoding='latin-1',
            on_bad_lines='skip',
            low_memory=False
        )

        books.columns = books.columns.str.strip().str.lower()
        ratings.columns = ratings.columns.str.strip().str.lower()

        if 'book-title' in books.columns:
            books.rename(columns={'book-title': 'title'}, inplace=True)

        if 'user-id' in ratings.columns:
            ratings.rename(columns={'user-id': 'user_id'}, inplace=True)

        if 'book-rating' in ratings.columns:
            ratings.rename(columns={'book-rating': 'rating'}, inplace=True)

        books = books[['isbn', 'title']]
        ratings = ratings[['user_id', 'isbn', 'rating']]

        ratings = ratings[ratings['rating'] > 0]

        df = ratings.merge(books, on='isbn')

        df = df.sample(50000, random_state=42)

        books.to_sql("books", self.conn, if_exists='replace', index=False)
        df.to_sql("books_ratings", self.conn, if_exists='replace', index=False)

    def search_books(self, keyword):
        query = """
        SELECT * FROM books
        WHERE title LIKE ?
        LIMIT 20
        """
        return pd.read_sql(query, self.conn, params=(f"%{keyword}%",))

    # 🔥 NEW: CREATE LOG TABLE
    def create_log_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS search_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            search_query TEXT,
            recommended_books TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    # 🔥 NEW: SAVE SEARCH + RECOMMENDATION
    def save_search_log(self, search_query, recommendations):
        recs = ", ".join(recommendations)

        query = """
        INSERT INTO search_logs (search_query, recommended_books)
        VALUES (?, ?)
        """
        self.conn.execute(query, (search_query, recs))
        self.conn.commit()
 
