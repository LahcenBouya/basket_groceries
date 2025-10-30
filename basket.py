food = [["apples", "bananas"],["milk", "water"]]
print(food)
input("press enter to change content...... ")
print("here is the updated basket")
#for fruits
food[0].insert(0, "oranges")
food[0].append("kiwis")
#for drinks
food[1].remove("water")
food[1].insert(1, "coffee")
food[1].append("tea")
#for integers
food.append([1, 2, 3])

print(food)