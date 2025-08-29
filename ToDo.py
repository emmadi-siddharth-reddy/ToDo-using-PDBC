import mysql.connector
import datetime


mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Siddu@8642",
    database="ToDoDB"
)

def add_task():
    description = input("Description : ")
    priority = input("Priority (High/Medium/Low) : ")
    deadline = input("Deadline (YYYY-MM-DD) : ")
    myCursor = mydb.cursor()
    myCursor.execute(
        "INSERT INTO tasks (description, priority, deadline, status) VALUES (%s, %s, %s, %s)",
        (description, priority, deadline, "Pending")
    )
    mydb.commit()
    myCursor.close()
    print("✅ Task added successfully!")

def view_task(filter_by=None):
    myCursor = mydb.cursor()
    query = "SELECT id, priority, deadline, status FROM tasks"
    if filter_by:
        query += " WHERE " + filter_by
    myCursor.execute(query)
    rows = myCursor.fetchall()
    if rows:
        for row in rows:
            print(f"ID: {row[0]} | Priority: {row[1]} | Deadline: {row[2]} | Status: {row[3]}")
    else:
        print("No Tasks Found")
    myCursor.close()

def update_task_status():
    task_id = input("Enter the task Id to update status : ")
    status = input("New Status (Pending/Done) : ")
    myCursor = mydb.cursor()
    myCursor.execute(
        "UPDATE tasks SET status = %s WHERE id = %s",
        (status, task_id)
    )
    mydb.commit()
    myCursor.close()
    print("✅ Task status updated!")

def delete_task():
    task_id = input("Enter task Id to delete : ")
    myCursor = mydb.cursor()
    myCursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    mydb.commit()
    myCursor.close()
    print("✅ Task Deleted!")

def main_menu():
    while True:
        print("\n ---- To-Do List ----")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. View Done Tasks")
        print("5. Update Task Status")
        print("6. Delete Task")
        print("7. Exit")

        choice = input("Enter your option : ")

        match choice:
            case "1":
                add_task()
            case "2":
                view_task()
            case "3":
                view_task("status='Pending'")
            case "4":
                view_task("status='Done'")
            case "5":
                update_task_status()
            case "6":
                delete_task()
            case "7":
                print("Done ✅ Goodbye!")
                break
            case _:
                print("❌ Select correct Choice from above")


if __name__ == "__main__":
    main_menu()
