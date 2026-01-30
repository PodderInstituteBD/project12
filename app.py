import tkinter as tk
import random

# ------------------------
# Main Window
# ------------------------
root = tk.Tk()
root.title("Rock Paper Scissor App")
root.geometry("400x400")
root.resizable(False, False)

# ------------------------
# Variables
# ------------------------
choices = ["Rock", "Paper", "Scissors"]

# ------------------------
# Functions
# ------------------------
def play(user_choice):
    computer_choice = random.choice(choices)

    user_label.config(text=f"Your Choice: {user_choice}")
    computer_label.config(text=f"Computer Choice: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=result)

# ------------------------
# UI Components
# ------------------------
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title.pack(pady=15)

user_label = tk.Label(root, text="Your Choice: ", font=("Arial", 12))
user_label.pack()

computer_label = tk.Label(root, text="Computer Choice: ", font=("Arial", 12))
computer_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# ------------------------
# Run App
# ------------------------
root.mainloop()
