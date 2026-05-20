\-
# NextRead AI

NextRead AI is a desktop-based book recommendation system built using Python, Tkinter, SQLite, and Machine Learning.

The application recommends books using Collaborative Filtering and Cosine Similarity based on user rating patterns. It also includes book search, real-time cover fetching, analytics, and search history tracking.

---

## Features

* Book search functionality
* AI-based book recommendations
* Collaborative Filtering recommendation engine
* Cosine Similarity matching
* Real-time book cover fetching
* SQLite database integration
* Search history logging
* Popular and top-rated books analytics
* Interactive desktop GUI using Tkinter

---

## Technologies Used

| Technology   | Purpose                |
| ------------ | ---------------------- |
| Python       | Core programming       |
| Tkinter      | GUI development        |
| Pandas       | Data processing        |
| Scikit-learn | Similarity calculation |
| SQLite3      | Database management    |
| Matplotlib   | Data visualization     |
| Pillow       | Image handling         |
| Requests     | API handling           |

---

## How It Works

1. The dataset is loaded and cleaned.
2. A pivot table is created using user ratings.
3. Cosine similarity is calculated between books.
4. Similar books are recommended based on rating patterns.
5. Results are displayed through the GUI.

---

## Project Structure

```bash id="p1ixv6"
NextRead-AI/
│
├── main.py
├── model.py
├── database.py
├── ui.py
│
├── data/
│   ├── Books.csv
│   ├── Ratings.csv
│   └── Users.csv
│
├── db/
│   └── books.db
│
├── requirements.txt
└── README.md
└── screenshots/

```

---

## Installation

### Clone the repository

```bash id="v04d8h"
git clone https://github.com/your-username/NextRead-AI.git
```

### Move to project folder

```bash id="clvf9h"
cd NextRead-AI
```

### Install dependencies

```bash id="exb55m"
pip install -r requirements.txt
```

### Run the application

```bash id="c5v0b7"
python main.py
```

---

## Dataset

This project uses the Book-Crossing Dataset containing:

* Book details
* User information
* Book ratings

The dataset was cleaned and reduced for faster processing and better performance.

---

## Future Improvements

* Web application deployment
* User authentication
* Personalized recommendations
* Genre-based filtering
* Improved UI design
* Better recommendation accuracy

---

## Learning Outcomes

This project helped in understanding:

* Recommendation systems
* Collaborative Filtering
* Data preprocessing
* Similarity algorithms
* GUI development
* Database handling
* API integration

---

## Author

Prachi Kinkhabwala
MSc AI ML
dept. computer science, VNSGU


---

## License

This project was developed for educational purposes only.


