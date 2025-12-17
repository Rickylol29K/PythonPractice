tasks = [
    {"task": "Buy milk", "done": True},
    {"task": "Study Python", "done": False},
    {"task": "Workout", "done": True},
    {"task": "Clean room", "done": False}
]
DoneTasks = []

print("how many are tasks are done?")

countDone = 0
for task in tasks:
    if task["done"]:
       countDone += 1
       DoneTasks.append(task)


print(countDone)
print(" ")
for task in DoneTasks:
    print(task["task"])
