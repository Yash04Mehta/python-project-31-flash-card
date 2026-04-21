# Flashcard Language Learning App

---

## Project Overview

This project is a **French vocabulary flashcard learning application** built using **Python, Tkinter, and Pandas**.
The app displays French words and automatically flips the card after a short delay to reveal their English meanings. Words marked as known are removed from the learning list and saved for future sessions.

This project demonstrates how GUI applications can integrate timers, file handling, and persistent progress tracking.

---

## Concepts Practiced

* Tkinter GUI development
* Event-driven button interaction
* Timer-based UI updates using `window.after()`
* Random word selection using Python
* CSV file handling with Pandas
* Progress persistence across sessions
* Dataset fallback handling using `try-except`
* Canvas-based flashcard rendering

---

## Project Structure

**main.py handles:**

* Application window setup
* Flashcard display logic
* Card flip timer handling
* User interaction events
* Progress saving system

**data/**

* `french_words.csv` (default dataset)
* `words_to_learn.csv` (auto-generated progress file)

**images/**

* `card_front.png`
* `card_back.png`
* `right.png`
* `wrong.png`

---

## Controls

| Button | Action                                  |
| ------ | --------------------------------------- |
| ❌      | Display next word                       |
| ✅      | Mark word as known and remove from list |

Cards automatically flip after **3 seconds** to reveal translations.

---

## Features Implemented

✔ Random vocabulary selection

✔ Automatic flashcard flip timer

✔ Persistent progress tracking

✔ CSV-based word removal system

✔ Dataset fallback protection

✔ Session resume capability

---

## How to Run the Project

Make sure Python 3 is installed.

Install dependency:

```
pip install pandas
```

Run:

```
python main.py
```

---

## Learning Outcome

By building this project, you practice:

* Working with Tkinter canvas widgets
* Managing timers inside GUI apps
* Handling CSV data using Pandas
* Saving learning progress across sessions
* Designing simple educational applications

---

## Tech Stack

* Python (Intermediate Level)
* Tkinter
* Pandas
