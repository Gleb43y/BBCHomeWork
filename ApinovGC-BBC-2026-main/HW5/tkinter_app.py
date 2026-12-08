import sqlite3
import tkinter as tk
from pathlib import Path
from random import randint
from tkinter import messagebox


BLACK = "#000000"
PURPLE = "#8800ff"
YELLOW = "#ffff00"
FISH = {"Карась": (1, 4), "Окунь": (3, 7), "Щука": (5, 10)}
DB_PATH = Path(__file__).resolve().with_name("fish_trades.db")


def random_prices():
    prices = {}
    for fish, (low, high) in FISH.items():
        prices[fish] = randint(low, high)
    return prices


def open_database(path=DB_PATH):
    db = sqlite3.connect(path)
    try:
        with db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS trades (
                    id INTEGER PRIMARY KEY,
                    fish TEXT NOT NULL,
                    quantity INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 9999),
                    rate INTEGER NOT NULL CHECK (rate > 0),
                    traded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
    except sqlite3.Error:
        db.close()
        raise
    return db


def trade(db, fish, quantity, rate):
    with db:
        db.execute("INSERT INTO trades (fish, quantity, rate) VALUES (?, ?, ?)",
                   (fish, quantity, rate))
    return quantity * rate


def recent_trades(db):
    return db.execute("""
        SELECT fish, quantity, rate, quantity * rate
        FROM trades
        ORDER BY id DESC
        LIMIT 20
    """).fetchall()


def create_window(db):
    root = tk.Tk()
    root.title("Рыба за бананы")
    root.geometry("430x390")
    root.minsize(380, 360)
    root.configure(bg=BLACK)
    root.columnconfigure(0, weight=1)
    root.columnconfigure(1, weight=1)
    root.rowconfigure(7, weight=1)

    prices = random_prices()
    fish = tk.StringVar(root, name="fish", value="Карась")

    title = tk.Label(root, text="РЫБА ЗА БАНАНЫ", bg=PURPLE, fg=YELLOW)
    title.grid(row=0, column=0, columnspan=2, sticky="ew", padx=12, pady=8, ipady=5)
    tk.Label(root, text="Какая рыба?", bg=BLACK, fg=YELLOW).grid(row=1, column=0)

    quote = tk.Label(root, name="quote", bg=PURPLE, fg=YELLOW)
    quote.grid(row=2, column=0, columnspan=2, sticky="ew", padx=12, pady=8)

    def show_price(_choice=None):
        quote.configure(text=f"За 1 шт. платим {prices[fish.get()]} бан.")

    def refresh_prices():
        prices.update(random_prices())
        show_price()

    choices = tk.OptionMenu(root, fish, *FISH, command=show_price)
    choices.configure(bg=PURPLE, fg=YELLOW, activebackground=YELLOW,
                      activeforeground=BLACK, highlightthickness=0, width=10)
    choices["menu"].configure(bg=PURPLE, fg=YELLOW, activebackground=YELLOW, activeforeground=BLACK)
    choices.grid(row=1, column=1)

    tk.Label(root, text="Сколько штук?", bg=BLACK, fg=YELLOW).grid(row=3, column=0)
    amount = tk.Entry(root, name="quantity", bg=PURPLE, fg=YELLOW, insertbackground=YELLOW, width=14)
    amount.insert(0, "1")
    amount.grid(row=3, column=1, pady=4)

    result = tk.Label(root, name="result", bg=BLACK, fg=YELLOW, wraplength=340)
    result.grid(row=5, column=0, columnspan=2, padx=12, pady=8)
    tk.Label(root, text="Последние обмены", bg=PURPLE, fg=YELLOW).grid(
        row=6, column=0, columnspan=2, sticky="ew", padx=12
    )
    history_panel = tk.Frame(root, name="history_panel", bg=BLACK)
    history_panel.grid(row=7, column=0, columnspan=2, sticky="nsew", padx=12, pady=(0, 10))
    history = tk.Listbox(history_panel, name="history", bg=BLACK, fg=YELLOW, height=6,
                         selectbackground=PURPLE, selectforeground=YELLOW)
    scroll = tk.Scrollbar(history_panel, command=history.yview, bg=PURPLE, troughcolor=BLACK)
    history.configure(yscrollcommand=scroll.set)
    scroll.pack(side="right", fill="y")
    history.pack(side="left", fill="both", expand=True)

    def show_history():
        history.delete(0, tk.END)
        rows = recent_trades(db)
        if not rows:
            history.insert(tk.END, "Пока обменов нет.")
        for sold_fish, quantity, rate, bananas in rows:
            history.insert(tk.END, f"{sold_fish} × {quantity} по {rate} → {bananas} бан.")

    def sell(_event=None):
        try:
            quantity = int(amount.get())
            if quantity < 1 or quantity > 9999:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Введи целое количество от 1 до 9999.", parent=root)
            return
        name = fish.get()
        try:
            bananas = trade(db, name, quantity, prices[name])
        except sqlite3.Error:
            messagebox.showerror("Ошибка", "Не удалось сохранить обмен.", parent=root)
            return
        result.configure(text=f"За рыбу получено {bananas} бан.")
        show_history()

    tk.Button(root, name="trade", text="Обменять", command=sell, bg=YELLOW, fg=BLACK,
              activebackground=PURPLE, activeforeground=YELLOW).grid(row=4, column=0)
    tk.Button(root, name="refresh", text="Обновить курс", command=refresh_prices,
              bg=YELLOW, fg=BLACK, activebackground=PURPLE, activeforeground=YELLOW).grid(row=4, column=1)
    root.bind("<Return>", sell)
    show_price()
    show_history()
    amount.focus_set()
    return root


if __name__ == "__main__":
    database = open_database()
    try:
        create_window(database).mainloop()
    finally:
        database.close()
