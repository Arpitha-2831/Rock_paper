import tkinter as tk
import random

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Score tracking
player_score = 0
computer_score = 0

def play(choice):
    global player_score, computer_score
    computer_choice = random.choice(choices)
    result = determine_winner(choice, computer_choice)
    
    if result == "Player Wins!":
        player_score += 1
    elif result == "Computer Wins!":
        computer_score += 1
    
    update_labels(choice, computer_choice, result)

def determine_winner(player, computer):
    if player == computer:
        return "It's a Tie!"
    elif (player == "Rock" and computer == "Scissors") or \
         (player == "Paper" and computer == "Rock") or \
         (player == "Scissors" and computer == "Paper"):
        return "Player Wins!"
    else:
        return "Computer Wins!"

def update_labels(player, computer, result):
    player_label.config(text=f"Player: {player}")
    computer_label.config(text=f"Computer: {computer}")
    result_label.config(text=result)
    score_label.config(text=f"Score: Player {player_score} - {computer_score} Computer")

# GUI Setup
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")

# Labels
player_label = tk.Label(root, text="Player: ", font=("Arial", 14))
player_label.pack()

computer_label = tk.Label(root, text="Computer: ", font=("Arial", 14))
computer_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
result_label.pack()

score_label = tk.Label(root, text=f"Score: Player {player_score} - {computer_score} Computer", font=("Arial", 12))
score_label.pack()

# Buttons
btn_rock = tk.Button(root, text="Rock", font=("Arial", 12), command=lambda: play("Rock"))
btn_rock.pack()

btn_paper = tk.Button(root, text="Paper", font=("Arial", 12), command=lambda: play("Paper"))
btn_paper.pack()

btn_scissors = tk.Button(root, text="Scissors", font=("Arial", 12), command=lambda: play("Scissors"))
btn_scissors.pack()

# Run the app
root.mainloop()



