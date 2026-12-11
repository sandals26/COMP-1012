import random

import numpy

class FoodItem:
    shoppingList = []
    def __init__(self, thing1, thing2):
        self.price = thing1
        self.name = thing2
    def __str__(self):
        return f"{self.name} at {self.price}"
    def addItem(self,item,item2):
        self.shoppingList.append((item, item2))
dataSet = [99,15,26,15,8,10,27,8,96,69]
#[0,15,15,26,8]
for i in range(1,len(dataSet)):
    sortingNum = dataSet[i]
    j = i-1
    while j >= 0 and dataSet[j] < sortingNum:
        dataSet[j+1] = dataSet[j]
        j -= 1
    dataSet[j+1] = sortingNum
print(dataSet)

string = "Some , Stuff, and more. " 
data = numpy.array([1,2,3,4,5])

data2 = numpy.array([5,6,7,8,9])
data[1:3] = (0)
print(data)
print(data[data2] > 9)
