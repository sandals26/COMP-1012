import random as r
count = 0
attempts = int(input("How many draws would you want: "))
for n in range(attempts):
    gettingCard = True
    card1 = r.randint(0,51)
    card2 = r.randint(0,51)
    while gettingCard:
        if card1 == card2:
            card2 = r.randint(0,51)
        else:
            gettingCard = False
    if card1%13 == card2%13:
        count += 1
print(f"The percentage of drawing a pair in {attempts} is {count/attempts}")


def getPair(cards):
    if cards[0]%13==cards[1]%13:
        return True
    else:
        return False
    
    
def getCards(amount):
    cardList = []
    for card in range(amount):
        if len(cardList) != 0:
            isSame = True
            cardList.append(r.randint(0,51))
            while isSame:
                if cardList[card] == cardList[card-1]:               
                    cardList[card] = (r.randint(0,51))
                else:
                    isSame = False
        else:
            cardList.append(r.randint(0,51))
    return cardList


count = 0
for n in range(attempts):
    if getPair(getCards(2)):
        count += 1
print(count/attempts)