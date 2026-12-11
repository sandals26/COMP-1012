import random as r
flipCoins = True
count = 0
attempts = int(input("How many coins would you like to flip: "))
def flipCoin():
        if r.randint(0,1) == 0:
            return True
        else:
           return False
while flipCoins:
    count += 1
    headCount = 0
    tailCount = 0
    for n in range(attempts):
        if flipCoin():
           headCount += 1
        else:
            tailCount += 1
    headsProbability = round((headCount/attempts),3)
    if headsProbability == 0.50:
        print(f"It took {count} attempts for 50-50")
        flipCoins = False