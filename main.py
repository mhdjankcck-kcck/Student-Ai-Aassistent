import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------
# Student Class (Encapsulation)
# ------------------------------

class Student:

    def __init__(self, name, roll, python, java, ai):
        self.__name = name
        self.__roll = roll
        self.__marks = np.array([python, java, ai])

    @property
    def name(self):
        return self.__name

    @property
    def roll(self):
        return self.__roll

    @property
    def marks(self):
        return self.__marks

    def total(self):
        return self.__marks.sum()

    def average(self):
        return self.__marks.mean()


# ------------------------------
# Assistant Class (Inheritance)
# ------------------------------

class AIStudentAssistant(Student):

    students = []

    def __init__(self):
        pass

    def add_student(self):

        print("\n🤖 AI : Enter Student Details")

        name = input("Name : ")
        roll = input("Roll No : ")

        python = int(input("Python Mark : "))
        java = int(input("Java Mark : "))
        ai = int(input("AI Mark : "))

        student = Student(name, roll, python, java, ai)

        AIStudentAssistant.students.append(student)

        print("✅ Student Added Successfully")

    def view_students(self):

        if len(AIStudentAssistant.students) == 0:
            print("No Student Found")
            return

        print("\n----------- STUDENT LIST -----------")

        for s in AIStudentAssistant.students:

            print(f"""
Name : {s.name}
Roll : {s.roll}
Marks : {s.marks}
Total : {s.total()}
Average : {s.average():.2f}
""")

    def topper(self):

        if len(AIStudentAssistant.students) == 0:
            print("No Data")
            return

        topper = max(AIStudentAssistant.students,
                     key=lambda x: x.total())

        print("\n🏆 TOPPER")
        print("Name :", topper.name)
        print("Total :", topper.total())

    def save_csv(self):

        data = []

        for s in AIStudentAssistant.students:

            data.append({

                "Name": s.name,
                "Roll": s.roll,
                "Python": s.marks[0],
                "Java": s.marks[1],
                "AI": s.marks[2],
                "Total": s.total(),
                "Average": round(s.average(),2)

            })

        df = pd.DataFrame(data)

        df.to_csv("students.csv", index=False)

        print("✅ Data Saved")

    def read_csv(self):

        try:

            df = pd.read_csv("students.csv")

            print(df)

        except:

            print("CSV File Not Found")

    def graph(self):

        if len(AIStudentAssistant.students) == 0:
            print("No Data")
            return

        names = []

        averages = []

        for s in AIStudentAssistant.students:

            names.append(s.name)
            averages.append(s.average())

        plt.bar(names, averages)

        plt.title("Student Average")

        plt.xlabel("Students")

        plt.ylabel("Average Marks")

        plt.show()


# ------------------------------
# Chatbot
# ------------------------------

bot = AIStudentAssistant()

print("""
===================================
🤖 AI STUDENT ASSISTANT
===================================
""")

while True:

    print("""

You can ask me...

1 Add Student

2 View Students

3 Show Topper

4 Save CSV

5 Read CSV

6 Show Graph

7 Exit

""")

    choice = input("You : ")

    if choice == "1":
        bot.add_student()

    elif choice == "2":
        bot.view_students()

    elif choice == "3":
        bot.topper()

    elif choice == "4":
        bot.save_csv()

    elif choice == "5":
        bot.read_csv()

    elif choice == "6":
        bot.graph()

    elif choice == "7":
        print("🤖 Bye...")
        break

    else:
        print("Invalid Choice")