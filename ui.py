from tkinter import *
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt

from PIL import Image, ImageTk
import requests
from io import BytesIO


class App:

    def __init__(self, root, rec, db):

        self.root = root
        self.rec = rec
        self.db = db

        root.title("NextRead AI")
        root.geometry("1250x850")
        root.configure(bg="linen")

        self.build_ui()

    def build_ui(self):

        # ---------------- HEADER ----------------
        header = Frame(self.root, bg="linen")
        header.pack(fill="x", pady=15)

        Label(
            header,
            text="NextRead AI",
            font=("Segoe UI", 30, "bold"),
            bg="linen",
            fg="black"
        ).pack()

        Label(
            header,
            text="Collaborative Filtering Recommendation Engine",
            font=("Segoe UI", 12),
            bg="linen",
            fg="saddle brown"
        ).pack()

        # ---------------- STATUS ----------------
        self.status = Label(
            self.root,
            text="Model Ready",
            fg="green",
            bg="linen",
            font=("Segoe UI", 10, "bold")
        )

        self.status.pack(pady=5)

        Label(
            self.root,
            text="Dataset: 50,000 Ratings | Cosine Similarity",
            font=("Segoe UI", 10),
            bg="linen",
            fg="brown4"
        ).pack(pady=5)

        # ---------------- SEARCH ----------------
        search_frame = Frame(self.root, bg="linen")
        search_frame.pack(pady=15)

        self.entry = Entry(
            search_frame,
            width=45,
            font=("Segoe UI", 13),
            bg="ivory",
            fg="black",
            relief=SOLID,
            bd=1
        )

        self.entry.grid(row=0, column=0, padx=10, ipady=8)

        Button(
            search_frame,
            text="Search",
            command=self.search,
            bg="sienna",
            fg="white",
            relief=FLAT,
            padx=20,
            pady=8,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=1, padx=5)

        Button(
            search_frame,
            text="Clear",
            command=self.clear_all,
            bg="gray70",
            fg="black",
            relief=FLAT,
            padx=20,
            pady=8,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=2, padx=5)

        # ---------------- LISTBOX ----------------
        self.listbox = Listbox(
            self.root,
            width=95,
            height=7,
            bg="ivory",
            fg="black",
            selectbackground="sienna",
            selectforeground="white",
            font=("Segoe UI", 11),
            relief=SOLID,
            bd=1
        )

        self.listbox.pack(pady=15)

        # ---------------- RECOMMEND BUTTON ----------------
        Button(
            self.root,
            text="Readers Who Enjoyed This Also Liked",
            command=self.recommend,
            bg="black",
            fg="white",
            relief=FLAT,
            padx=25,
            pady=10,
            font=("Segoe UI", 11, "bold")
        ).pack(pady=10)

        # ---------------- MAIN AREA ----------------
        main_container = Frame(self.root, bg="linen")
        main_container.pack(fill="both", expand=True)

        scrollbar = Scrollbar(
            main_container,
            orient=VERTICAL
        )

        scrollbar.pack(side=RIGHT, fill=Y)

        canvas = Canvas(
            main_container,
            bg="linen",
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )

        canvas.pack(side=LEFT, fill="both", expand=True)

        scrollbar.config(command=canvas.yview)

        self.main_frame = Frame(
            canvas,
            bg="linen"
        )

        canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        # ---------------- CARD CONTAINER ----------------
        self.card_container = Frame(
            self.main_frame,
            bg="linen"
        )

        self.card_container.pack(
            fill="both",
            expand=True,
            pady=15
        )

        # ---------------- GRAPH BUTTONS ----------------
        graph_frame = Frame(
            self.main_frame,
            bg="linen"
        )

        graph_frame.pack(pady=25)

        Button(
            graph_frame,
            text="Popular Books",
            command=self.show_chart,
            bg="olive drab",
            fg="white",
            relief=FLAT,
            padx=20,
            pady=8,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, padx=10)

        Button(
            graph_frame,
            text="Top Rated",
            command=self.show_top_rated,
            bg="rosy brown",
            fg="white",
            relief=FLAT,
            padx=20,
            pady=8,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=1, padx=10)

        Button(
            graph_frame,
            text="Search History",
            command=self.show_logs,
            bg="sienna",
            fg="white",
            relief=FLAT,
            padx=20,
            pady=8,
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=2, padx=10)

    # ---------------- SEARCH ----------------
    def search(self):

        self.listbox.delete(0, END)

        keyword = self.entry.get().strip()

        if not keyword:

            messagebox.showwarning(
                "Warning",
                "Enter a book name"
            )

            return

        results = self.db.search_books(keyword)

        if results.empty:

            messagebox.showinfo(
                "Not Found",
                "No books found"
            )

            return

        for _, row in results.iterrows():

            self.listbox.insert(
                END,
                f"{row['title']}|||{row['isbn']}"
            )

        if self.listbox.size() > 0:
            self.listbox.selection_set(0)

    # ---------------- CREATE CARD ----------------
    def create_card(self, parent, title, isbn=None):

        total_cards = len(parent.winfo_children())

        row = total_cards // 4
        col = total_cards % 4

        card = Frame(
            parent,
            bg="ivory",
            width=240,
            height=360,
            relief=SOLID,
            bd=1
        )

        card.grid(
            row=row,
            column=col,
            padx=15,
            pady=15
        )

        card.grid_propagate(False)

        # ---------------- BOOK COVER ----------------
        try:

            if isbn and str(isbn).strip() != "":

                url = (
                    f"https://covers.openlibrary.org/"
                    f"b/isbn/{isbn}-L.jpg"
                )

                response = requests.get(
                    url,
                    timeout=2
                )

                if response.status_code == 200:

                    img = Image.open(
                        BytesIO(response.content)
                    )

                    img = img.resize((140, 200))

                    photo = ImageTk.PhotoImage(img)

                    img_label = Label(
                        card,
                        image=photo,
                        bg="ivory"
                    )

                    img_label.image = photo
                    img_label.pack(pady=15)

                else:
                    raise Exception("Image not found")

            else:
                raise Exception("Invalid ISBN")

        except Exception as e:

            print("Image Error:", e)

            Label(
                card,
                text="📚",
                font=("Segoe UI Emoji", 50),
                bg="ivory",
                fg="gray40"
            ).pack(pady=40)

        # ---------------- TITLE ----------------
        Label(
            card,
            text=title,
            wraplength=190,
            justify="center",
            bg="ivory",
            fg="black",
            font=("Segoe UI", 10, "bold")
        ).pack(
            padx=10,
            pady=10
        )

        # ---------------- ISBN ----------------
        if isbn:

            Label(
                card,
                text=f"ISBN: {isbn}",
                bg="ivory",
                fg="gray50",
                font=("Segoe UI", 8)
            ).pack(pady=5)

    # ---------------- RECOMMEND ----------------
    def recommend(self):

        try:

            selected = self.listbox.get(
                self.listbox.curselection()
            )

            title, isbn = selected.split("|||")

            clean = title.strip()

        except Exception as e:

            print("Selection Error:", e)

            messagebox.showwarning(
                "Warning",
                "Select a book first"
            )

            return

        # clear old cards
        for widget in self.card_container.winfo_children():
            widget.destroy()

        self.status.config(
            text="Loading Recommendations...",
            fg="orange"
        )

        try:

            recs = self.rec.recommend(clean)

            print("Recommendations:", recs)

        except Exception as e:

            print("Recommendation Error:", e)

            self.status.config(
                text="Recommendation Failed",
                fg="red"
            )

            return

        if not recs:

            self.status.config(
                text="No Recommendations Found",
                fg="red"
            )

            return

        self.status.config(
            text="Model Ready",
            fg="green"
        )

        # ---------------- SAVE SEARCH LOG ----------------
        try:

            self.db.save_search_log(
                clean,
                [r for r, sim in recs]
            )

        except Exception as e:

            print("Log Error:", e)

        # ---------------- CREATE CARDS ----------------
        for r, sim in recs:

            try:

                query = """
                SELECT isbn FROM books
                WHERE title = ?
                LIMIT 1
                """

                df = pd.read_sql(
                    query,
                    self.db.conn,
                    params=(r,)
                )

                book_isbn = None

                if not df.empty:
                    book_isbn = df.iloc[0]['isbn']

                self.create_card(
                    self.card_container,
                    f"{r}\n\nMatch Score: {sim}%",
                    book_isbn
                )

                self.root.update_idletasks()

            except Exception as e:

                print("Card Error:", e)

    # ---------------- SEARCH HISTORY ----------------
    def show_logs(self):

        try:

            query = """
            SELECT search_query, timestamp
            FROM search_logs
            ORDER BY id DESC
            LIMIT 10
            """

            df = pd.read_sql(
                query,
                self.db.conn
            )

            if df.empty:

                messagebox.showinfo(
                    "History",
                    "No search history found"
                )

                return

            history = ""

            for _, row in df.iterrows():

                history += (
                    f"• {row['search_query']} "
                    f"({row['timestamp']})\n\n"
                )

            messagebox.showinfo(
                "Recent Searches",
                history
            )

        except Exception as e:

            print("History Error:", e)

            messagebox.showinfo(
                "Info",
                "History unavailable"
            )

    # ---------------- CLEAR ----------------
    def clear_all(self):

        self.entry.delete(0, END)

        self.listbox.delete(0, END)

        for widget in self.card_container.winfo_children():
            widget.destroy()

    # ---------------- POPULAR BOOKS ----------------
    def show_chart(self):

        try:

            books = pd.read_sql(
                "SELECT title FROM books",
                self.db.conn
            )

            top = books['title'].value_counts().head(10)

            plt.figure(figsize=(10, 5))

            top.plot(kind='bar')

            plt.title("Popular Books")

            plt.xticks(rotation=30)

            plt.tight_layout()

            plt.show(block=False)

        except Exception as e:

            print("Chart Error:", e)

    # ---------------- TOP RATED ----------------
    def show_top_rated(self):

        try:

            query = """
            SELECT title,
                   AVG(rating) as avg_rating,
                   COUNT(*) as count
            FROM books_ratings
            GROUP BY title
            HAVING count > 20
            ORDER BY avg_rating DESC
            LIMIT 10
            """

            df = pd.read_sql(
                query,
                self.db.conn
            )

            if df.empty:
                return

            df = df.sort_values(
                by="avg_rating",
                ascending=True
            )

            plt.figure(figsize=(10, 6))

            plt.barh(
                df['title'],
                df['avg_rating']
            )

            plt.title("Top Rated Books")

            plt.xlabel("Average Rating")

            plt.tight_layout()

            plt.show(block=False)

        except Exception as e:

            print("Top Rated Error:", e)