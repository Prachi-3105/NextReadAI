import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

class Recommender:
    def __init__(self):
        self.pivot = None
        self.similarity = None

    def load_data(self):
        print("📊 Loading data...")

        books = pd.read_csv("data/Books.csv", sep=';', encoding='latin-1',
                            on_bad_lines='skip', low_memory=False)
        ratings = pd.read_csv("data/Ratings.csv", sep=';', encoding='latin-1',
                              on_bad_lines='skip', low_memory=False)

        books.columns = books.columns.str.strip().str.lower()
        ratings.columns = ratings.columns.str.strip().str.lower()

        # Rename columns
        if 'book-title' in books.columns:
            books.rename(columns={'book-title': 'title'}, inplace=True)

        if 'user-id' in ratings.columns:
            ratings.rename(columns={'user-id': 'user_id'}, inplace=True)

        if 'book-rating' in ratings.columns:
            ratings.rename(columns={'book-rating': 'rating'}, inplace=True)

        books = books[['isbn', 'title']]
        ratings = ratings[['user_id', 'isbn', 'rating']]

        # Remove zero ratings
        ratings = ratings[ratings['rating'] > 0]

        # Merge
        df = ratings.merge(books, on='isbn')
        df.drop_duplicates(subset=['user_id', 'title'], inplace=True)

        # 🔥 IMPORTANT SPEED FIX
        df = df.sample(50000, random_state=42)

        # Keep popular books
        book_counts = df['title'].value_counts()
        df = df[df['title'].isin(book_counts[book_counts > 20].index)]

        print("⚡ Creating pivot table...")

        self.pivot = df.pivot_table(
            index='title',
            columns='user_id',
            values='rating'
        ).fillna(0)

        # 🔥 LIMIT SIZE
        if self.pivot.shape[0] > 2000:
            self.pivot = self.pivot.iloc[:2000, :]

        print("🧠 Computing similarity...")

        self.similarity = cosine_similarity(self.pivot)
        print("✅ Model Ready!")

    def recommend(self, book_name):

        if self.pivot is None or self.similarity is None:
            return []

        # partial match
        matches = [
            title for title in self.pivot.index
            if book_name.lower() in title.lower()
        ]

        if not matches:
            return []

        book_name = matches[0]

        idx = self.pivot.index.get_loc(book_name)

        scores = list(enumerate(self.similarity[idx]))

        scores = sorted(
            scores,
            key=lambda x: x[1],
            reverse=True
        )[1:6]

        results = []

        for i in scores:

            title = self.pivot.index[i[0]]

            similarity_score = round(i[1] * 100, 2)

            results.append((title, similarity_score))

        return results