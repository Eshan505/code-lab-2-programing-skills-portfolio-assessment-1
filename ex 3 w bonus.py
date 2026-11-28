import tkinter as tk
from PIL import Image, ImageTk# Imports Image and ImageTk from the Pillow library to display images in Tkinter

data = []# creates empty list called data and all student records will be stored here

fileName = r"C:\Users\DELL\Desktop\code lab ASSESSMENT 1\studentMarks (1).txt"#link of the file 

with open(fileName, "r") as file:
    lines = file.readlines() #opens file in read mode and stores the lines in the file as a list called lines

for line in lines[1:]:

    values = line.strip().split(",")# Removes spaces and splits the student record into separate values using commas

    if len(values) != 6:
        continue # Skips any blank or invalid lines that do not contain all student details checks if exactly 6 student details r there

    data.append([
        values[0],
        values[1],
        int(values[2]),
        int(values[3]),
        int(values[4]),
        int(values[5])
    ])

# Function used to save all student records back to the text file
def saveFile():

    file = open(fileName, "w")#opens file in write mode

    file.write(str(len(data)) + "\n")#writes total number of students in first line
    for student in data:#loops through the student records 
        line = (# Creates a comma-separated line containing the student's information
            student[0] + "," +
            student[1] + "," +
            str(student[2]) + "," +
            str(student[3]) + "," +
            str(student[4]) + "," +
            str(student[5]) + "\n"
        )
        file.write(line)# Writes the student's record to the file
    file.close()#closes andsaves the file

# FUNCTION TO CALCULATE A STUDENT'S GRADE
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

    coursework = student[2] + student[3] + student[4]
    exam = student[5]

    total = coursework + exam
    percent = (total / 160) * 100

    return (
        "Name: " + student[1] +
        "\nStudent Number: " + student[0] +
        "\nCoursework Mark: " + str(coursework) +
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

# FUNCTION TO FIND THE STUDENT WITH THE LOWEST MARK
def lowest():

    worstStudent = data[0]

    worstMark = (
        worstStudent[2] +
        worstStudent[3] +
        worstStudent[4] +
        worstStudent[5]
    )

    for student in data:

        total = (
            student[2] +
            student[3] +
            student[4] +
            student[5]
        )

        if total < worstMark:

            worstMark = total
            worstStudent = student

    outputBox.config(state="normal")
    outputBox.delete(1.0, tk.END)

    outputBox.insert(
        tk.END,
        studentInfo(worstStudent)
    )

    outputBox.config(state="disabled")

# FUNCTION TO SORT STUDENTS BY THEIR TOTAL MARKS
def sortStudents():

    sortWindow = tk.Toplevel(root)# Creates a small window on the top left

    tk.Label(sortWindow, text="A or D").pack()#asks the user to pick between A OR D

    sortBox = tk.Entry(sortWindow)#creates text box where user should enter a or d
    sortBox.pack()

    def sortNow():

        choice = sortBox.get().upper()#gets users choice and coverts to uppercase characters

        if choice == "A":
            data.sort(
                key=lambda student:# Lambda calculates each student's total mark so the records can be sorted by score
                student[2] + student[3] + student[4] + student[5]
            )

        elif choice == "D":
            data.sort(
                key=lambda student:
                student[2] + student[3] + student[4] + student[5],
                reverse=True#so the records are basically opposide of ascending which is descending order
            )

        viewAll()# Displays the sorted records of all student either ascending or descending order
        sortWindow.destroy()#closes the top left window

    tk.Button(
        sortWindow,
        text="Sort",
        command=sortNow
    ).pack()#button for sort after u type a or d


def getTotal(student):# Function that calculates a single student's total mark
    return student[2] + student[3] + student[4] + student[5]# Adds the three coursework marks and exam mark together

# FUNCTION TO ADD A NEW STUDENT
def addStudent():

    window = tk.Toplevel(root)
    window.title("Add Student")#creates a pop up window on the top left

    tk.Label(window,text="Number").pack()# creates label and entry box for the student number
    numberBox = tk.Entry(window)
    numberBox.pack()

    tk.Label(window,text="Name").pack()
    nameBox = tk.Entry(window)
    nameBox.pack()

    tk.Label(window,text="Coursework 1").pack()
    mark1Box = tk.Entry(window)
    mark1Box.pack()

    tk.Label(window,text="Coursework 2").pack() 
    mark2Box = tk.Entry(window)
    mark2Box.pack()

    tk.Label(window,text="Coursework 3").pack() # Creates a label and entry box for the corsework 3 marks
    mark3Box = tk.Entry(window)
    mark3Box.pack()

    tk.Label(window,text="Exam").pack() # Creates a label and entry box for the exam mark
    examBox = tk.Entry(window)
    examBox.pack()

    def add():

        data.append([
            numberBox.get(),
            nameBox.get(),
            int(mark1Box.get()),
            int(mark2Box.get()),
            int(mark3Box.get()),
            int(examBox.get())
        ])# Adds the new student's details to the data list

        saveFile() # Saves the updated records to the text file
        viewAll()# Displays the updated student records
        window.destroy()#closes the window

    tk.Button(
        window,
        text="Add",
        command=add
    ).pack(pady=10)#creates an add button in the pop up window

# FUNCTION TO DELETE A STUDENT
def deleteStudent():

    deleteWindow = tk.Toplevel(root)
    deleteWindow.title("Delete Student")#create a pop up window on the top left 

    tk.Label(
        deleteWindow,
        text="Enter Student ID or Name"
    ).pack()# Displays a label asking for a student ID or name

    deleteBox = tk.Entry(deleteWindow)# Creates an entry box where the user types the student's details
    deleteBox.pack()

    def deleteNow():# Function that runs when the Delete button is clicked
        search = deleteBox.get().lower()#gets value entered by user and converst to lowercase
        for student in data:#loops through student records
            if str(student[0]) == search or student[1].lower() == search:# Checks if the entered value matches the student ID or name

                data.remove(student)# Removes the matching student record from the list
                saveFile()#saves the updated text file

                break#ends the loop

        viewAll()# Displays the updated list of students
        deleteWindow.destroy()#closes the popup window

    tk.Button(
        deleteWindow,
        text="Delete",
        command=deleteNow
    ).pack(pady=10)#creates the delete button in the pop up window


# FUNCTION TO UPDATE A STUDENT'S MARKS
def updateStudent():

    window = tk.Toplevel(root)
    window.title("Update Student")#creates pop up window to update student value

    tk.Label(window, text="Student ID or Name").pack()# Creates a label and entry box for entering a student ID or name similar like the add
    searchBox = tk.Entry(window)
    searchBox.pack()

    tk.Label(window, text="New Coursework 1").pack()
    mark1Box = tk.Entry(window)
    mark1Box.pack()

    tk.Label(window, text="New Coursework 2").pack()
    mark2Box = tk.Entry(window)
    mark2Box.pack()

    tk.Label(window, text="New Coursework 3").pack()
    mark3Box = tk.Entry(window)
    mark3Box.pack()

    tk.Label(window, text="New Exam Mark").pack()
    examBox = tk.Entry(window)
    examBox.pack()

    def update():# Function that runs when the Update button is clicked

        search = searchBox.get().lower()

        for student in data:

            if str(student[0]) == search or student[1].lower() == search:# Checks if the entered ID or name matches a student record

                student[2] = int(mark1Box.get())
                student[3] = int(mark2Box.get())
                student[4] = int(mark3Box.get())
                student[5] = int(examBox.get())#if it does it converst and changes the values from student records to our new updated values and the student name and id will remain same

                break#ends the loop

        saveFile()#saves the notes file with the new values
        viewAll()#shows all of the records after updated 
        window.destroy()#closes pop up window

    tk.Button(
        window,
        text="Update",
        command=update
    ).pack(pady=10)#creates the update button in pop up window

# MAIN WINDOW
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


title = tk.Label(
    root,
    text="STUDENT MANAGER",
    font=("Arial", 24, "bold"),
    bg="light yellow",
    fg="brown"
)

title.pack(pady=10)

tk.Button(root, text="View All Students", width=25, bg="blue", fg="white", command=viewAll).pack(pady=3)#the command=viewALL basically tells tkinter which func to run when clicked
#the command=viewALL basically tells tkinter which func to run when clicked
tk.Button(root, text="View Individual Student", width=25, bg="green", fg="white", command=viewStudent).pack(pady=3)

tk.Button(root, text="Highest Score", width=25, bg="orange", fg="white", command=highest).pack(pady=3)

tk.Button(root, text="Lowest Score", width=25, bg="red", fg="white", command=lowest).pack(pady=3)

tk.Button(root, text="Sort Students", width=25, bg="purple", fg="white", command=sortStudents).pack(pady=3)

tk.Button(root, text="Add Student", width=25, bg="dark green", fg="white", command=addStudent).pack(pady=3)

tk.Button(root, text="Delete Student", width=25, bg="brown", fg="white", command=deleteStudent).pack(pady=3)

tk.Button(root, text="Update Student", width=25, bg="black", fg="white", command=updateStudent).pack(pady=3)


# A frame is created to store the scrollbar and outputbox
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