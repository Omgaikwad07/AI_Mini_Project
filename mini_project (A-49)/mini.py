import random
import tkinter as tk

moves = ['rock', 'paper', 'scissors']

winning_cases = {
    'rock': 'scissors',
    'scissors': 'paper',
    'paper': 'rock'
}

emojis = {
    'rock': '✊',
    'paper': '✋',
    'scissors': '✌️'
}

# Track score
score = {"User": 0, "AI": 0, "Ties": 0}

def get_ai_move():
    return random.choice(moves)

def decide_winner(user, ai):
    if user == ai:
        score["Ties"] += 1
        return "It's a tie!"
    elif winning_cases[user] == ai:
        score["User"] += 1
        return "You win!"
    else:
        score["AI"] += 1
        return "AI wins!"

def on_user_move(user_move):
    ai_move = get_ai_move()
    result = decide_winner(user_move, ai_move)

    # Colors for result text
    if "win" in result.lower():
        color = "lime green" if "you win" in result.lower() else "tomato"
    else:
        color = "light gray"

    # Update result label with styled text
    result_label.config(
        text=(f"You chose: {emojis[user_move]} {user_move.capitalize()}\n"
              f"AI chose: {emojis[ai_move]} {ai_move.capitalize()}\n"
              f"{'-'*30}\n"
              f"{result}"),
        fg=color,
        font=("Arial", 16, "bold")
    )


def on_enter(e):
    e.widget['background'] = '#4CAF50'  # Green

def on_leave(e):
    e.widget['background'] = '#f0f0f0'  # Default

# Set up main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x400")
root.configure(bg='#282c34')  # Dark background
root.resizable(False, False)

# Title label
title = tk.Label(root, text="Rock Paper Scissors", font=("Helvetica", 20, "bold"), fg='white', bg='#282c34')
title.pack(pady=15)

# Frame for buttons
button_frame = tk.Frame(root, bg='#282c34')
button_frame.pack(pady=10)

# Create buttons with hover effect
for move in moves:
    btn = tk.Button(button_frame, text=f"{emojis[move]} {move.capitalize()}",
                    font=("Arial", 14), width=12, height=2,
                    bg='#f0f0f0', relief='raised', bd=3,
                    command=lambda m=move: on_user_move(m))
    btn.pack(pady=8)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 14), fg='white', bg='#282c34', justify="center")
result_label.pack(pady=20)

# Scoreboard frame
score_frame = tk.Frame(root, bg='#282c34')
score_frame.pack(pady=10)

user_score_label = tk.Label(score_frame, text="Your Score: 0", font=("Arial", 12), fg='white', bg='#282c34')
user_score_label.grid(row=0, column=0, padx=10)

ai_score_label = tk.Label(score_frame, text="AI Score: 0", font=("Arial", 12), fg='white', bg='#282c34')
ai_score_label.grid(row=0, column=1, padx=10)

ties_score_label = tk.Label(score_frame, text="Ties: 0", font=("Arial", 12), fg='white', bg='#282c34')
ties_score_label.grid(row=0, column=2, padx=10)

root.mainloop()
