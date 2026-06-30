import tkinter as tk
from tkinter import messagebox

quiz_data = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Hyderabad", "Chennai"],
        "answer": "Delhi"
    },
    {
        "question": "Which language is used for AI and Data Science?",
        "options": ["Java", "Python", "C", "PHP"],
        "answer": "Python"
    },
    {
        "question": "Who is known as the Father of Computers?",
        "options": ["Newton", "Einstein", "Charles Babbage", "Tesla"],
        "answer": "Charles Babbage"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Processing Unit",
            "Control Program Unit",
            "Central Program Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which company developed Windows?",
        "options": ["Google", "Apple", "Microsoft", "IBM"],
        "answer": "Microsoft"
    }
]

current_question = 0
score = 0
user_name = ""


def start_quiz():
    global user_name

    user_name = name_entry.get()

    if user_name == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your name"
        )
        return

    start_frame.pack_forget()
    quiz_frame.pack()
    load_question()


def load_question():
    question_label.config(
        text=f"Q{current_question+1}. "
             f"{quiz_data[current_question]['question']}"
    )

    selected.set("")

    for i in range(4):
        options[i].config(
            text=quiz_data[current_question]["options"][i],
            value=quiz_data[current_question]["options"][i]
        )


def next_question():
    global current_question, score

    if selected.get() == "":
        messagebox.showwarning(
            "Warning",
            "Please select an answer"
        )
        return

    if selected.get() == quiz_data[current_question]["answer"]:
        score += 1

    current_question += 1

    if current_question < len(quiz_data):
        load_question()
    else:
        show_result()


def show_result():
    percentage = (score / len(quiz_data)) * 100

    result = "PASS" if percentage >= 60 else "FAIL"

    messagebox.showinfo(
        "Result",
        f"Name: {user_name}\n\n"
        f"Score: {score}/{len(quiz_data)}\n"
        f"Percentage: {percentage:.0f}%\n"
        f"Result: {result}"
    )

    retry = messagebox.askyesno(
        "Retry",
        "Do you want to try again?"
    )

    if retry:
        restart()
    else:
        root.destroy()


def restart():
    global current_question, score

    current_question = 0
    score = 0

    load_question()


root = tk.Tk()
root.title("Online Quiz Application")
root.geometry("600x450")
root.resizable(False, False)

# Welcome Screen
start_frame = tk.Frame(root)
start_frame.pack(pady=100)

title = tk.Label(
    start_frame,
    text="ONLINE QUIZ APPLICATION",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

tk.Label(
    start_frame,
    text="Enter Your Name:",
    font=("Arial", 12)
).pack()

name_entry = tk.Entry(
    start_frame,
    font=("Arial", 12)
)
name_entry.pack(pady=10)

tk.Button(
    start_frame,
    text="Start Quiz",
    font=("Arial", 12),
    command=start_quiz
).pack()

# Quiz Screen
quiz_frame = tk.Frame(root)

question_label = tk.Label(
    quiz_frame,
    text="",
    font=("Arial", 14),
    wraplength=500
)
question_label.pack(pady=20)

selected = tk.StringVar()

options = []

for i in range(4):
    rb = tk.Radiobutton(
        quiz_frame,
        text="",
        variable=selected,
        font=("Arial", 12),
        value=""
    )
    rb.pack(anchor="w", padx=50, pady=5)
    options.append(rb)

tk.Button(
    quiz_frame,
    text="Next",
    font=("Arial", 12, "bold"),
    command=next_question
).pack(pady=20)

root.mainloop()