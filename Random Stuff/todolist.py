import json
import time
from pathlib import Path

savedTasks = []
data_file = Path("todolist.json")


def showMenu():
    print("\n=========================")
    print("       To-Do List")
    print("=========================")
    print("1. Add new task")
    print("2. View incomplete tasks")
    print("3. View completed tasks")
    print("4. Mark task as complete")
    print("5. Delete Task")
    print("0. Exit")

    while True:
        try:
            userChoice = int(input("--> "))

            if 0 <= userChoice <= 5:
                return userChoice

            print("Invalid input! Try again")
        except ValueError as error:
            print(f"Invalid! Try again. Error: {error}")


def showTask(task_list, type):
    print("\n=============================")
    print(f"  {type}  -  ({len(task_list)})")
    print("=============================")

    if len(task_list) != 0:
        for index, task in enumerate(task_list, start=1):
            print(f"{index}. {task['task']}")
    else:
        print("Nothing to show here!")


def mark_complete(com_task):
    for task in savedTasks:
        if task["id"] == com_task["id"]:
            task["status"] = True

    print("Marked as complete.")


def delete_task():
    if not savedTasks:
        return False

    showTask(savedTasks, "All Saved Tasks")

    try:
        user_choice = int(input("Enter the task idex to delete: "))

        if user_choice < 0 or user_choice > len(savedTasks):
            print("Out of range.")
            return False

        removed = savedTasks.pop(user_choice - 1)
        print(f"Removed - {removed['task']}")
        return True

    except ValueError as error:
        print(f"Error! {error}")


def addNewTask():
    try:
        userTask = input("Enter new task: ")

        newTask = {
            "id": time.time_ns(),
            "task": userTask,
            "status": False,
        }

        savedTasks.append(newTask)

    except ValueError as error:
        print(f"Invalid Vaue! Error: {error}")


def loadData():
    if not data_file.exists():
        return []

    try:
        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    except json.JSONDecodeError:
        return []


def saveData(savedTasks):
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(savedTasks, file, indent=4)


def main():
    global savedTasks
    savedTasks = loadData()

    running = False
    while not running:
        userChoice = showMenu()

        if userChoice == 0:
            print("GoobBye!!")
            running = True

        elif userChoice == 1:
            addNewTask()
            saveData(savedTasks)
            print("New task added!")

        elif userChoice == 2:
            incomplete_task = [task for task in savedTasks if not task["status"]]

            showTask(incomplete_task, "Incompleted Tasks")

        elif userChoice == 3:
            complete_task = [task for task in savedTasks if task["status"]]

            showTask(complete_task, "Completed Tasks")

        elif userChoice == 4:
            incomplete_task = [task for task in savedTasks if task["status"] == False]
            showTask(incomplete_task, "Incompleted Tasks")
            try:
                choosen_task = int(input("Enter the task index: "))

                if choosen_task > len(savedTasks) or choosen_task <= 0:
                    print(f"User choice - {choosen_task}. Out of range")
                    continue

                mark_complete(savedTasks[choosen_task - 1])
                saveData(savedTasks)
            except ValueError as error:
                print(f"Invalid! Error: {error}")

        elif userChoice == 5:
            if delete_task():
                saveData(savedTasks)

        else:
            print("Error! Invalid response.")

        userChoice = 0


if __name__ == "__main__":
    main()
