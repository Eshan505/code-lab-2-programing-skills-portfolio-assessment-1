import tkinter as tk
from tkinter import messagebox
import random
from PIL import Image, ImageTk# Imports Image and ImageTk from the Pillow library to display images in Tkinter

# Stores and assigns these variables at the start of program
score = 0
count = 0
attempt = 1

# easy mode func
def easy():
    startQuiz("Easy")

# medium mode func
def moderate():
    startQuiz("Moderate")

# advanced mode func
def advanced():
    startQuiz("Advanced")

# starts the quiz
def startQuiz(levelChoice):
    global level, score, count # we use global to get a variable created outside the function

    level = levelChoice
    score = 0
    count = 0

    menu.place_forget()
    quiz.place(relx=0.5, rely=0.45, anchor="center",width=550,height=350)#place is used to position the widget to a specific location

    scoreLabel.config(text="Score: 0")
    showQuestion()

# func that generates random numbers for the quiz
def getNumber():

    if level == "Easy":
        return random.randint(1, 9)

    elif level == "Moderate":
        return random.randint(10, 99)

    else:
        return random.randint(1000, 9999)

# displays the question
def showQuestion():
    global answer, attempt

    attempt = 1

    num1 = getNumber()
    num2 = getNumber()

    operator = random.choice(["+", "-"])

    if operator == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2

    questionLabel.config(
        text=f"{num1} {operator} {num2} = ?"
    )# Displays the maths question on the screen

    questionNum.config(
        text=f"Question {count + 1}/10"
    )# Shows the current question number out of 10

    answerBox.delete(0, tk.END)# Clears the answer box ready for the next answer to be typed
    answerBox.focus()

# check the users answer and if right gives points accordingly
def checkAnswer(event=None):
    global score, count, attempt

    try:
        userAnswer = int(answerBox.get())# Gets the user's answer from the entry box 

        if userAnswer == answer:

            if attempt == 1:
                score += 10
            else:
                score += 5

            count += 1#moves to next question

            scoreLabel.config(
                text=f"Score: {score}"
            )#updates the score

            messagebox.showinfo(
                "Correct",
                "Correct!"
            )

        else:#if answer is wrong

            if attempt == 1:
                attempt = 2 # this changes attempt number to 2

                messagebox.showwarning(
                    "Wrong",
                    "Try Again!"
                )

                return#stops function so same question shows again

            count += 1 # moves to the next question after the second incorrect attempt

            messagebox.showerror(
                "Wrong",
                f"Answer was {answer}"
            )#displays what the right answer was 

        if count == 10:
            showResult()#checks if all 10 questions r done
        else:
            showQuestion()# if not show next question

    except:#this runs if user enters something that is not a number

        messagebox.showerror(
            "Error",
            "Enter a Number"
        )

# this displays the final score based on the points we get
def showResult():

    playAgain = messagebox.askyesno(
        "Game Over",
        f"Final Score: {score}/100\n\nPlay Again?"
    )

    if playAgain:
        quiz.place_forget()# Hides the quiz screen
        menu.place(relx=0.5, rely=0.45, anchor="center")#shows the quiz again in the centre

    else:
        root.destroy()#closes program

# the main layout and main window for the quiz
root = tk.Tk()
root.title("Math Challenge")

# makes the window fill the screen
root.state("zoomed")

# gets monitor full size of screen
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

# loads image from the exact place the img is stored 
bgImage = Image.open(r"C:\Users\DELL\Desktop\code lab ASSESSMENT 1\ex 1 img.jpg")

# resizes image to fit the screen size
bgImage = bgImage.resize((width, height), Image.LANCZOS)

background = ImageTk.PhotoImage(bgImage)#changes the image into a form where tkinter can display it

backgroundLabel = tk.Label(root, image=background)#label to hold the background img
backgroundLabel.place(x=0, y=0, relwidth=1, relheight=1)#makes the image display across the entire window (background)

# sets the frame
menu = tk.Frame(root,bg="midnight blue",width=600,height=350)
menu.pack_propagate(False)#prevents frame to resize based on size of widgets
quiz = tk.Frame(root,bg="midnight blue",width=600,height=350)

quiz.pack_propagate(False)
quiz.grid_columnconfigure(0, weight=1)# centres the widgets in column 0 of the grid
quiz.grid_rowconfigure(5, weight=1)#allows space within the grid layout

# Title of the quiz
title = tk.Label(
    menu,
    text="MATH CHALLENGE",
    font=("Arial", 38, "bold"),
    bg="navy",
    fg="white",
    height=2
)
title.grid(row=0, column=0, pady=40)

# the difficulty buttons 
tk.Button(
    menu,
    text="Easy",
    bg="deep pink",
    fg="white",
    width=22,
    command=easy
).grid(row=1, column=0, pady=5)

tk.Button(
    menu,
    text="Moderate",
    bg="orange",
    fg="black",
    width=22,
    command=moderate
).grid(row=2, column=0, pady=5)

tk.Button(
    menu,
    text="Advanced",
    bg="purple",
    fg="white",
    width=22,
    command=advanced
).grid(row=3, column=0, pady=5)

# this displays the score
scoreLabel = tk.Label(
    quiz,
    text="Score: 0",
    font=("Arial", 26, "bold"),
    bg="navy",
    fg="gold"
)
scoreLabel.grid(row=0, column=0,pady=(35,10))

# this displays which question number we on
questionNum = tk.Label(
    quiz,
    text="Question 1/10",
    font=("Arial", 18),
    bg="navy",
    fg="white"
)
questionNum.grid(row=1, column=0,pady=(0,15))

# shows the question to us
questionLabel = tk.Label(
    quiz,
    text="",
    font=("Arial", 32, "bold"),
    bg="navy",
    fg="white"
)
questionLabel.grid(row=2, column=0, pady=25)

# a box that requres us to type the answer
answerBox = tk.Entry(
    quiz,
    width=15,
    font=("Arial", 18),
    justify="center",
    bg="white",
    fg="navy"
)
answerBox.grid(row=3, column=0, pady=10)

# submit button
tk.Button(
    quiz,
    text="SUBMIT",
    bg="gold",
    fg="black",
    width=15,
    font=("Arial", 12, "bold"),
    command=checkAnswer
).grid(row=4, column=0, pady=10)

# displays menu layout
menu.place(
    relx=0.5,
    rely=0.45,
    anchor="center"
)

# when u click enter it submits answer
root.bind("<Return>", checkAnswer)

# runs the program
root.mainloop()