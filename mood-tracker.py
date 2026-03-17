import sqlite3
from datetime import datetime

# DATABASE CONNECTION
conn = sqlite3.connect("study_tracker.db")
cursor = conn.cursor()

# CREATE TABLES
cursor.execute("""
CREATE TABLE IF NOT EXISTS mood(
id INTEGER PRIMARY KEY AUTOINCREMENT,
date TEXT,
mood TEXT,
energy INTEGER,
notes TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
task TEXT,
subject TEXT,
deadline TEXT,
status TEXT
)
""")

conn.commit()


# ADD MOOD ENTRY
def add_mood():
    mood = input("Enter your mood (Happy/Neutral/Sad/Focused): ")
    energy = int(input("Energy level (1-10): "))
    notes = input("Notes about today: ")

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "INSERT INTO mood(date,mood,energy,notes) VALUES (?,?,?,?)",
        (date, mood, energy, notes)
    )
    conn.commit()

    print("Mood entry saved!")


# VIEW MOOD HISTORY
def view_mood():
    cursor.execute("SELECT * FROM mood")
    rows = cursor.fetchall()

    print("\n--- Mood History ---")
    for r in rows:
        print(r)


# ADD STUDY TASK
def add_task():
    task = input("Enter study task: ")
    subject = input("Subject: ")
    deadline = input("Deadline (YYYY-MM-DD): ")

    cursor.execute(
        "INSERT INTO tasks(task,subject,deadline,status) VALUES (?,?,?,?)",
        (task, subject, deadline, "Pending")
    )
    conn.commit()

    print("Task added!")


# VIEW TASKS
def view_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    print("\n--- Study Tasks ---")
    for r in rows:
        print(r)


# MARK TASK COMPLETE
def complete_task():
    task_id = int(input("Enter task ID to mark complete: "))

    cursor.execute(
        "UPDATE tasks SET status='Completed' WHERE id=?",
        (task_id,)
    )

    conn.commit()
    print("Task completed!")


# PRODUCTIVITY ANALYSIS
def productivity_report():

    cursor.execute("SELECT AVG(energy) FROM mood")
    avg_energy = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]

    print("\n--- Productivity Report ---")
    print("Average Energy Level:", round(avg_energy,2) if avg_energy else 0)
    print("Tasks Completed:", completed)
    print("Total Tasks:", total)

    if total > 0:
        print("Completion Rate:", round((completed/total)*100,2), "%")


# MAIN MENU
def menu():

    while True:

        print("\n===== STUDY MOOD TRACKER =====")
        print("1 Add Mood Entry")
        print("2 View Mood History")
        print("3 Add Study Task")
        print("4 View Tasks")
        print("5 Complete Task")
        print("6 Productivity Report")
        print("7 Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_mood()

        elif choice == "2":
            view_mood()

        elif choice == "3":
            add_task()

        elif choice == "4":
            view_tasks()

        elif choice == "5":
            complete_task()

        elif choice == "6":
            productivity_report()

        elif choice == "7":
            print("Goodbye! Stay productive.")
            break

        else:
            print("Invalid choice")


menu()