import tkinter as tk
from PIL import Image, ImageTk# Imports Image and ImageTk from the Pillow library to display images in Tkinter

# This stores the data in this list
data = [
["1345","John Curry",8,15,7,45],
["2345","Sam Sturtivant",14,15,14,77],
["9876","Lee Scott",17,11,16,99],
["3724","Matt Thompson",19,11,15,81],
["1212","Ron Herrema",14,17,18,66],
["8439","Jake Hobbs",10,11,10,43],
["2344","Jo Hyde",6,15,10,55],
["9384","Gareth Southgate",5,6,8,33],
["8327","Alan Shearer",20,20,20,100],
["2983","Les Ferdinand",15,17,18,92]
]

# this is a function that calculates the students grades
def getGrade(percent):

    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"

# this is a function to diplay one students information
def studentInfo(student):

    number = student[0]
    name = student[1]

    course = student[2] + student[3] + student[4]
    exam = student[5]

    total = course + exam
    percent = (total / 160) * 100

    return (
        "Name: " + name +
        "\nStudent Number: " + number +
        "\nCoursework Mark: " + str(course) +
        "\nExam Mark: " + str(exam) +
        "\nPercentage: " + str(round(percent, 2)) + "%" +
        "\nGrade: " + getGrade(percent) +
        "\n\n"
    )# this returns and displays a students full info \n used to put each in different line

# func to display all students
def viewAll():

    outputBox.config(state="normal")#allows text to be edited in output box
    outputBox.delete(1.0, tk.END)#clears info from output box

    totalPercent = 0#stores the total percent of all students in this variable

    for student in data:# Loops through every student record using for loop

        course = student[2] + student[3] + student[4]
        exam = student[5]

        percent = ((course + exam) / 160) * 100

        totalPercent += percent #adds the percent of the student to the totalpercent 

        outputBox.insert(tk.END, studentInfo(student))#displays student info in output box

    average = totalPercent / len(data)#average is equal to total percent divided by how many students there r 

    outputBox.insert(
        tk.END,
        "---------------------------\n"
        "Number of Students: " +
        str(len(data)) +
        "\nAverage Percentage: " +
        str(round(average, 2)) + "%"
    )#this displays the numberof students and the average percentage of all students to 2 dp

    outputBox.config(state="disabled")#disables user from editing output box

# FUNCTION THAT SEARCHES FOR AN INDIVIDUAL STUDENT
def viewStudent():

    window = tk.Toplevel(root)# Creates a small window on the top left to search for student

    window.title("Find Student")
    window.geometry("250x150")#this is the details of the small window

    tk.Label(
        window,
        text="Enter Student ID or Name"
    ).pack()#this is the question or the text written in that small window

    searchBox = tk.Entry(window)
    searchBox.pack()

    def search(event=None):#this is a sub function that runs when the search button is clicked it also allows the function to run when user click the button or clicks enter

        searchValue = searchBox.get().lower()#gets value entered by user and converts in lower case

        outputBox.config(state="normal")#enables editing of output box
        outputBox.delete(1.0, tk.END)#clears output box info

        found = False#varible to see if the student is found

        for student in data:
                            # Checks if the entered value matches the student ID or name
            if str(student[0]).lower() == searchValue or student[1].lower() == searchValue:

                outputBox.insert(
                    tk.END,
                    studentInfo(student)#displays in the output box the students info
                )

                found = True#if the student is found it breaks the loop
                break

        if not found:

            outputBox.insert(
                tk.END,
                "Student Not Found"
            )#if not found it displays this message in the output box

        outputBox.config(state="disabled")#disables editin of output box
        window.destroy()#closes the pop up on the left

    searchBox.bind("<Return>", search)#allows user to click enter instead of search

    tk.Button(
        window,
        text="Search",
        command=search
    ).pack(pady=10)#creates the search button inside the pop up window

# func to find student with HIGHEST MARK
def highest():

    best = data[0]# assigns and shows that the first student currently has the highest mark

    bestMark = (# Calculates the first student's total mark
        best[2] +
        best[3] +
        best[4] +
        best[5]
    )

    for student in data:#loops through all the student record data

        mark = (
            student[2] +
            student[3] +
            student[4] +
            student[5]
        )#calculates the current students total marks

        if mark > bestMark:# Checks if the current student's mark is higher than the first student

            bestMark = mark#if it is it updates the bestmark to the current student
            best = student# Stores the new highest-scoring student and we use student variable to display all the records of that student

    outputBox.config(state="normal")
    outputBox.delete(1.0, tk.END)

    outputBox.insert(tk.END, studentInfo(best))

    outputBox.config(state="disabled")

# func to find student with LOWEST MARK
def lowest():

    worst = data[0]

    worstMark = (
        worst[2] +
        worst[3] +
        worst[4] +
        worst[5]
    )

    for student in data:

        mark = (
            student[2] +
            student[3] +
            student[4] +
            student[5]
        )

        if mark < worstMark:

            worstMark = mark
            worst = student

    outputBox.config(state="normal")
    outputBox.delete(1.0, tk.END)

    outputBox.insert(tk.END, studentInfo(worst))

    outputBox.config(state="disabled")

# creates main layout
root = tk.Tk()
root.title("Student Manager")
# makes the window fill the screen
root.state("zoomed")

# gets monitor full size of screen
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

# loads image from the exact place the img is stored 
bgImage = Image.open(r"C:\Users\DELL\Desktop\code lab ASSESSMENT 1\ex 3 img.jpg")

# resizes image to fit the screen size
bgImage = bgImage.resize((width, height), Image.LANCZOS)

background = ImageTk.PhotoImage(bgImage)#changes the image into a form where tkinter can display it

backgroundLabel = tk.Label(root, image=background)#label to hold the background img
backgroundLabel.place(x=0, y=0, relwidth=1, relheight=1)#makes the image display across the entire window (background)

# main heading and title
title = tk.Label(
    root,
    text="STUDENT MANAGER",
    font=("Arial", 24, "bold"),
    bg="light yellow",
    fg="brown"
)
title.pack(pady=10)

# these are the buttons in the program
tk.Button(
    root,
    text="View All Students",
    bg="blue",
    fg="white",
    width=25,
    command=viewAll
).pack(pady=3)

tk.Button(
    root,
    text="View Individual Student",
    bg="green",
    fg="white",
    width=25,
    command=viewStudent
).pack(pady=3)

tk.Button(
    root,
    text="Highest Score",
    bg="orange",
    fg="white",
    width=25,
    command=highest
).pack(pady=3)

tk.Button(
    root,
    text="Lowest Score",
    bg="red",
    fg="white",
    width=25,
    command=lowest
).pack(pady=3)

# creates frame to store the output box and scroll bar
frame = tk.Frame(root)
frame.pack(pady=10)

scrollBar = tk.Scrollbar(frame)# Creates a vertical scrollbar inside the frame on the right
scrollBar.pack(side="right", fill="y")

outputBox = tk.Text(# Creates a text box where we can see all the student records
    frame,
    width=80,
    height=20,
    yscrollcommand=scrollBar.set,
    state="disabled" #so the user cant edit anything in output box
)

outputBox.pack(side="left")

scrollBar.config(command=outputBox.yview)# Links the scrollbar to the text box so we can scroll through the text

# runs the program
root.mainloop()