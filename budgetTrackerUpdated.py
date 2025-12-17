amount = input("how many expenses would you like to track? ")

expenses = []


for i in range(int(amount)):
    name = input("name: ")
    cost = float(input("cost: "))
    expense = {"name" : name, "cost" : cost}
    expenses.append(expense)


sum = 0
for expense in expenses:
    sum += expense["cost"]

for expense in expenses:
    print(expense["name"], expense["cost"])

print(f"total is: ", sum)
