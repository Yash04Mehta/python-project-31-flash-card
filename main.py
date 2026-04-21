from tkinter import *
import pandas
from random import choice

current_card = {}
BACKGROUND_COLOR = "#B1DDC6"
FONT1 = ("Arial", 40, "italic")
FONT2 = ("Arial", 60, "bold")
FLIP_TIMER = None
USER_KNOWS = True

try:
    data = pandas.read_csv("./data/words_to_learn.csv", encoding="utf-8")
except FileNotFoundError:
    data = pandas.read_csv("./data/french_words.csv", encoding="utf-8")

data_dict = data.to_dict(orient="records")

def flip_card():
    canvas.itemconfig(canvas_img, image=back_image)
    canvas.itemconfig(title, text="English", fill="white")
    canvas.itemconfig(word, text=current_card["English"], fill="white")

def display_words():
    global FLIP_TIMER, current_card

    if FLIP_TIMER is not None:
        window.after_cancel(FLIP_TIMER)

    current_card = choice(data_dict)

    canvas.itemconfig(canvas_img, image=front_image)
    canvas.itemconfig(title, text="French", fill="black")
    canvas.itemconfig(word, text=current_card["French"], fill="black")

    FLIP_TIMER = window.after(3000, flip_card)

def is_known():
    data_dict.remove(current_card)

    new_data = pandas.DataFrame(data_dict)
    new_data.to_csv("./data/words_to_learn.csv", index=False)

    display_words()


window = Tk()
window.title("Flash Game")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

front_image = PhotoImage(file="./images/card_front.png")
back_image = PhotoImage(file="./images/card_back.png")

canvas = Canvas(height=526, width=800)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas_img = canvas.create_image(0, 0, image=front_image, anchor="nw")
title = canvas.create_text(400, 150, font=FONT1, text="")
word = canvas.create_text(400,263, font=FONT2, text="")
canvas.grid(row=0, column=0, columnspan=2)

wrong_image = PhotoImage(file="./images/wrong.png")
wrong_btn = Button(image=wrong_image, bg=BACKGROUND_COLOR, highlightthickness=0, command=display_words)
wrong_btn.grid(row=1, column=0)

right_image = PhotoImage(file="./images/right.png")
right_btn = Button(image=right_image, bg=BACKGROUND_COLOR, highlightthickness=0, command=is_known)
right_btn.grid(row=1, column=1)

display_words()
window.mainloop()
