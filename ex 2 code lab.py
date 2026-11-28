import tkinter as tk
import random

setup = ""
punchline = ""

def tellJoke():
    global setup, punchline

    file = open("randomJokes.txt", "r")
    jokes = file.readlines()
    file.close()

    joke = random.choice(jokes)

    parts = joke.split("?")

    setup = parts[0] + "?"
    punchline = parts[1].strip()

    jokeLabel.config(text=setup)
    punchlineLabel.config(text="")

def showPunchline():
    punchlineLabel.config(text=punchline)

root = tk.Tk()
root.title("Alexa Joke Assistant")
root.geometry("600x350")
root.configure(bg="light blue")

title = tk.Label(
    root,
    text="Alexa Joke Assistant",
    font=("Arial", 20, "bold"),
    bg="light blue",
    fg="navy"
)
title.pack(pady=10)

jokeLabel = tk.Label(
    root,
    text="Click the button to hear a joke",
    font=("Arial", 14),
    bg="light blue",
    wraplength=500
)
jokeLabel.pack(pady=20)

punchlineLabel = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="light blue",
    fg="purple",
    wraplength=500
)
punchlineLabel.pack(pady=20)

tk.Button(
    root,
    text="Alexa Tell Me A Joke",
    bg="green",
    fg="white",
    width=20,
    command=tellJoke
).pack(pady=5)

tk.Button(
    root,
    text="Show Punchline",
    bg="orange",
    fg="white",
    width=20,
    command=showPunchline
).pack(pady=5)

tk.Button(
    root,
    text="Next Joke",
    bg="blue",
    fg="white",
    width=20,
    command=tellJoke
).pack(pady=5)

tk.Button(
    root,
    text="Quit",
    bg="red",
    fg="white",
    width=20,
    command=root.destroy
).pack(pady=5)

root.mainloop()