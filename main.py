from tkinter import Tk
from model import Recommender
from database import DatabaseManager
from ui import App
import threading

print("🚀 Starting NextRead AI...")

rec = Recommender()

# 🔥 LOAD MODEL IN BACKGROUND (FIX FREEZE)
threading.Thread(target=rec.load_data, daemon=True).start()

db = DatabaseManager()
db.create_tables()

db.create_log_table()

root = Tk()
app = App(root, rec, db)
root.mainloop()
