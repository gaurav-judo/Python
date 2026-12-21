import tkinter as tk
from tkinter import ttk
import random, json, os

SCORE_FILE = "best_scores.json"
LEVELS = {"Easy (1-50)": 50, "Medium (1-100)": 100, "Hard (1-500)": 500}


def load_scores():
    try:
        with open(SCORE_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_scores(scores):
    with open(SCORE_FILE, "w") as f:
        json.dump(scores, f)


class GuessingGame:
    def __init__(self, root):
        self.root = root
        root.title("Number Guessing Game")
        root.geometry("380x470")
        root.resizable(False, False)

        self.scores = load_scores()
        self.level = tk.StringVar(value="Medium (1-100)")

        tk.Label(root, text="🎯 Guess the Number", font=("Arial", 20, "bold")).pack(pady=(15, 5))

        box = ttk.Combobox(root, textvariable=self.level, values=list(LEVELS),
                           state="readonly", width=18)
        box.pack(pady=5)
        box.bind("<<ComboboxSelected>>", lambda e: self.new_game())

        self.info = tk.Label(root, font=("Arial", 11))
        self.info.pack()

        self.entry = tk.Entry(root, font=("Arial", 18), justify="center", width=8)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        self.guess_btn = tk.Button(root, text="Guess", font=("Arial", 12),
                                   width=10, command=self.check_guess)
        self.guess_btn.pack()

        self.message = tk.Label(root, font=("Arial", 13, "bold"), wraplength=340)
        self.message.pack(pady=10)

        tk.Label(root, text="Your guesses:", font=("Arial", 10)).pack()
        self.history = tk.Listbox(root, height=6, width=30, justify="center")
        self.history.pack(pady=5)

        tk.Button(root, text="New Game", command=self.new_game).pack(pady=8)

        self.new_game()

    def new_game(self):
        self.high = LEVELS[self.level.get()]
        self.secret = random.randint(1, self.high)
        self.tries = 0
        self.history.delete(0, tk.END)
        self.entry.config(state="normal")
        self.guess_btn.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus()
        self.message.config(text="Make your first guess!", fg="black")
        self.update_info()

    def update_info(self):
        best = self.scores.get(self.level.get())
        best_text = f"{best} tries" if best else "none yet"
        self.info.config(text=f"Range: 1-{self.high}   |   Tries: {self.tries}   |   Best: {best_text}")

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            self.message.config(text="Please enter a valid number.", fg="orange")
            return
        if not 1 <= guess <= self.high:
            self.message.config(text=f"Enter a number between 1 and {self.high}.", fg="orange")
            return

        self.tries += 1
        self.entry.delete(0, tk.END)
        diff = abs(guess - self.secret)

        if guess == self.secret:
            self.history.insert(tk.END, f"{guess}  ✅")
            self.win()
            return

        direction = "⬆️ Go higher" if guess < self.secret else "⬇️ Go lower"
        if diff <= self.high * 0.05:
            temp, color = "🔥 Very hot!", "red"
        elif diff <= self.high * 0.15:
            temp, color = "♨️ Warm", "darkorange"
        else:
            temp, color = "❄️ Cold", "blue"

        self.message.config(text=f"{direction}\n{temp}", fg=color)
        self.history.insert(tk.END, f"{guess}  {'↑' if guess < self.secret else '↓'}")
        self.update_info()

    def win(self):
        key = self.level.get()
        text = f"🎉 Correct! You got it in {self.tries} tries."
        if key not in self.scores or self.tries < self.scores[key]:
            self.scores[key] = self.tries
            save_scores(self.scores)
            text += "\n🏆 New best score!"
        self.message.config(text=text, fg="green")
        self.entry.config(state="disabled")
        self.guess_btn.config(state="disabled")
        self.update_info()


root = tk.Tk()
GuessingGame(root)
root.mainloop()