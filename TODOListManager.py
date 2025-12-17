tasksList = []

def tasks():
    choice = input("1.Add task: \n2.List tasks \n3.Mark task as done \n4.Delete task \n5.Quit \n")

    if choice == "1":
        add_task()

    if choice == "2":
        list_tasks()

    if choice == "3":
        mark_task()

    if choice == "4":
        delete_task()

    if choice == "5":
        quit()

def add_task():
    name = input("Name of task: ")

    task = {"name": name, "done": "false"}
    tasksList.append(task)

    tasks()

def list_tasks():
    for task in tasksList:
        print(task["name"], task["done"])
        print(" ")

    tasks()

def mark_task():
    for task in tasksList:
        print(task["name"], task["done"])
        print(" ")

    choiceTaskForMark = (int(input("What Task would you like to mark? (0 = index 1)")))
    for i in range(0, len(tasksList)):
        if choiceTaskForMark == i and choiceTaskForMark <= i:
            TrueOrFalse = input("Is this task done or not? ")
            if(TrueOrFalse == "yes"):
                tasksList[i]["done"] = "true"
            if (TrueOrFalse == "no"):
                tasksList[i]["done"] = "false"
        elif choiceTaskForMark > len(tasksList)-1:
            print("Sorry, that's not a valid task.")
    tasks()


def delete_task():
    for task in tasksList:
        print(task["name"], task["done"])
        print(" ")

    choiceTaskForDelete = (int(input("What Task would you like to delete? (0 = index 1)")))
    for i in range(len(tasksList)):
        if choiceTaskForDelete == i:
            tasksList.remove(tasksList[i])

    tasks()

def quit():
    print("application ended")

tasks()
