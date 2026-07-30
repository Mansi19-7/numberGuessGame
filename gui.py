import random
import tkinter as tk
root = tk.Tk()
secretNum = random.randint(100000, 999999)
root.title("Number Guessing Game")
root.geometry("500x350")

title = tk.Label(
    root, 
    text = "Number Guessing Game",
    font = ("Arial",18,"bold"))
title.pack()

guessEntry = tk.Entry(root)
guessEntry.pack()

resultLabel = tk.Label(root, text="")
resultLabel.pack()

attemptLabel = tk.Label(root, text="Attempts: 0")
attemptLabel.pack()

count = 0
def check_guess() :
    global count
    try:
        guess = int(guessEntry.get())
        guessEntry.delete(0, tk.END)
        if len(str(guess)) != 6:
                resultLabel.config(text="Please enter exactly a 6-digit number!")
                return
        count += 1
        attemptLabel.config(text=f"Attempts: {count}")
        if guess == secretNum :
            resultLabel.config(text="Congratulations! You are Winner!")
            button.config(state="disable")
        elif guess == secretNum - 1 or guess == secretNum + 1:
            resultLabel.config(text="You are very close!")
        elif guess > secretNum :
            resultLabel.config(text="Your guess is higher!")
        elif guess < secretNum :
            resultLabel.config(text="Your guess is lower!")
    except ValueError:
        resultLabel.config(text="Please enter only number!!")

def newGame() :
    global secretNum, count
    secretNum = random.randint(100000,999999)
    count = 0
    attemptLabel.config(text="Attepts: 0")
    resultLabel.config(text="")
    guessEntry.delete(0, tk.END)
    button.config(state = "normal")

button = tk.Button(root, text="Check Guess", command=check_guess)
button.pack()
root.bind("<Return>", lambda event: check_guess())
newButton = tk.Button(root, text="Reset Game", command=newGame)
newButton.pack()
root.mainloop()