from tkinter import *
import random
SCREEN = Tk()
SCREEN.geometry("700x700")
SCREEN.config(background=("Green"))
words = [
    "python",
    "programming",
    "computer",
    "science",
    "algorithm",
    "function",
    "variable",
    "loop",
    "condition",
    "array",
    "string",
    "integer",
    "float",
    "boolean",
    "list",
    "dictionary",
    "tuple",
    "set",
    "class",
    "object",]
scrambled = []
score = 0

SCREEN.title("Jumbled word game")
SCREEN.resizable(False, False)
SCREEN.config(background="#050d1d")

answer = random.choice(words)
print(answer)

def scramble(scrambleword):
    letters = list(scrambleword)
    for _ in range(20):
        random.shuffle(letters)
        result = "".join(letters)
        if result.lower() != scrambleword.lower():
            return result
    return "".join(letters)


def reset_game():
    global answer
    answer = random.choice(words)
    scrambled_word.config(text=scramble(answer).lower())
    guess_entry.delete(0, END)
    result_label.config(text="")
    guess_entry.focus_set()
    print(answer)


def check_answer(event=None):
    global score
    guess = guess_entry.get().strip().lower()
    if guess == answer.lower():
        result_label.config(text="Correct!", fg="#00c853")
        score += 1
        score_label.config(text=f"Score: {score}")
        reset_game()
    elif guess:
        result_label.config(text="Try again", fg="#ff4d4d")
        score -= 1
        score_label.config(text=f"Score: {score}")
    else:
        result_label.config(text="Enter a word", fg="#ffd600")
        print("buddy you didn't enter a word")


title_label = Label(
    SCREEN,
    text="JUMBLED WORD GAME",
    font=("Helvetica", 44),
    fg="white",
    bg="#050d1d",
)
title_label.place(relx=0.5, y=38, anchor="n")

scrambled_word = Label(
    SCREEN,
    text=scramble(answer).lower(),
    font=("Helvetica", 40),
    fg="white",
    bg="#050d1d",
)
scrambled_word.place(relx=0.5, y=205, anchor="n")

guess_entry = Entry(
    SCREEN,
    font=("Helvetica", 28),
    justify="center",
    bd=0,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#d9d9d9",
)
guess_entry.place(relx=0.5, y=315, width=520, height=70, anchor="n")
guess_entry.bind("<Return>", check_answer)

result_label = Label(
    SCREEN,
    text="",
    font=("Helvetica", 20),
    fg="white",
    bg="#050d1d",
)
result_label.place(relx=0.5, y=395, anchor="n")

check_button = Button(
    SCREEN,
    text="Check",
    command=check_answer,
    font=("Comic Sans MS", 28),
    fg="#00d500",
    bg="#3a4458",
    activeforeground="#00ff00",
    activebackground="#4b566b",
    relief="flat",
    bd=1,
    highlightthickness=1,
    highlightbackground="#758197",
)
check_button.place(relx=0.5, y=448, width=220, height=96, anchor="n")

reset_button = Button(
    SCREEN,
    text="Reset",
    command=reset_game,
    font=("Comic Sans MS", 28),
    fg="#ffd600",
    bg="#555e6c",
    activeforeground="#ffe600",
    activebackground="#697386",
    relief="flat",
    bd=1,
    highlightthickness=1,
    highlightbackground="#758197",
)
reset_button.place(relx=0.5, y=600, width=220, height=96, anchor="n")

guess_entry.focus_set()
#display the score
score_label = Label(
    SCREEN,
    text=f"Score: {score}",
    font=("Helvetica", 20),
    fg="white",
    bg="#050d1d",
)
score_label.place(relx=0.5, y=560, anchor="n")
mainloop()