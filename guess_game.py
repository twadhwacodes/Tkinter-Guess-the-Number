import tkinter as tk
import random
root= tk.Tk()
root.title("Guess the number")
root.geometry("500x400")
root.config(bg="pink")

secret_number = random.randint(1,100)
attempt_left = 5

title_label=tk.Label(
    root,
    text="Guess the number between 1 and 100",
    font=("Times",16,"bold"),
    bg="light green",
    fg="red"
)
title_label.pack(pady=10)

guess_entry =tk.Entry(
    root,
    font=("Arial",16,"bold"),
    fg="blue",
    bg="yellow"
)
guess_entry.pack(pady=10)

feedback_label = tk.Label(
    root,
    text="please enter your guess !",
    font=("Arial",16,"bold"),
    fg="white",
    bg="green"
)
feedback_label.pack(pady=5)

feedback_2_label = tk.Label(
    root,
    text=f"attempts left :- {attempt_left}",
    font=("Arial",16,"bold"),
    fg="white",
    bg="green"
)
feedback_2_label.pack(pady=5)

def click_guess():
    global secret_number , attempt_left

    if attempt_left <= 0:
        feedback_label.config(text="Game over , click reset to play again")
        return

    try: 
      guess = int(guess_entry.get())

    except Exception as e:
        feedback_label.config(text="please enter whole numbers only")
        return      


    attempt_left -= 1
    feedback_2_label.config(text=f" attempt left = {attempt_left}")

  
    if secret_number == guess:
        feedback_label.config(text="yes, you won ")
        gusee_btn.config(state="disabled")
    elif attempt_left == 0:
        feedback_label.config(text=f" Sorry you lost , the  secret number was:- {secret_number}")
        gusee_btn.config(state="disabled")
    elif secret_number < guess:
        feedback_label.config(text="too high , try something low!")
    elif secret_number > guess:
        feedback_label.config(text="too low , try something high!")
    
    if attempt_left > 0 and secret_number != guess: 
        guess_entry.delete("0", tk.END)


def reset():
    global secret_number , attempt_left 

    secret_number = random.randint(1,100)
    attempt_left = 5
    feedback_label.config(text="new game ")
    feedback_2_label.config(text=f"attempts left :- {attempt_left}")
    guess_entry.config(state="normal") 
    guess_entry.delete("0", tk.END)
    gusee_btn.config(state="active")


gusee_btn = tk.Button(
    root,
    bg="cyan",
    fg="red",
    font=("Times",16, "bold"),
    text="submit",
    cursor="hand2",
    command= click_guess
)
gusee_btn.pack(pady=10)



reset_btn = tk.Button(
    root,
    bg="cyan",
    fg="red",
    font=("Times",16, "bold"),
    text="reset",
    cursor="hand2",
    command= reset
)
reset_btn.pack(pady=10)


root.mainloop()

