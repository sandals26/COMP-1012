import random

def isPerfect(num):
    sumNum = 0
    for item in sumsNum(num):
        sumNum += item
    if sumNum == num:
        return True
    else:
        return False
    
def sumsNum(num):
    divisorNums = []
    for i in range(2,num):
        if isDivisible(num,i):
            divisorNums.append(i)
    divisorNums.append(1)
    return divisorNums
    
def isDivisible(x,y):
    if x%y == 0:
        return True
    else:
        return False
    
def main():
    if input("Rand num?: ") == "y":
        randNum = random.randint(1,100)
    else:
        randNum = int(input("What number do you want to check: "))
    if isPerfect(randNum):
        print(f"{randNum} is perfect")
    else:
        print(f"{randNum} isn't perfect")
    print(finPerfs(10001))
    
def finPerfs(uperLimit):
    allPerfs = []
    for i in range(uperLimit):
        if isPerfect(i):
            allPerfs.append(i)
    return allPerfs
if __name__ == "__main__":
    main()