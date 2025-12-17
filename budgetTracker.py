amount = input("how many expenses would you like to track? ")

nameList = []
costList = []

for i in range(int(amount)):
    name = input("name: ")
    nameList.append(name)
    cost = input("cost: ")
    costList.append(cost)

def nameMethod(i):
    return nameList[i]

def costMethod(i):
    return costList[i]

for i in range(int(amount)):
    print(nameMethod(i), costMethod(i))