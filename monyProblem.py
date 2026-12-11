import random as r
def playGame():
    DOORS = {1,2,3}
    winining = r.randint(1,3)
    playerChoice = r.randint(1,3)
    print(f"contestant door {playerChoice}")
    print(f"winning door {winining}")
    revelable_doors = DOORS-DOORS.intersection({winining,playerChoice})
    print(revelable_doors)
    revealDoor = r.choice(list(revelable_doors))
    print(revealDoor)
    DOORS.remove(revealDoor)
    
    #contestant switches
    if r.randint(1,2) == 1:
        DOORS.remove(playerChoice)
        playerChoice = DOORS.pop()
        print(f"player swapped to {playerChoice}")
        if playerChoice == winining:
            return True, True
        else:
            return True, False
    else:
        if playerChoice == winining:
            return False, True
        else:
            return False, False
def runTrials(trials):
    stayWin = 0
    stayLose = 0
    switchWin = 0
    switchLose = 0
    for i in range(trials):
        switch, win = playGame()
        if switch and win:
            switchWin += 1
        elif switch:
            switchLose += 1
        elif not switch and win:
            stayWin += 1
        else:
            stayLose +=1
    return switchWin, switchLose, stayWin, stayLose
print(playGame())
trialNum = 100000
trials = tuple(runTrials(trialNum))
print(trials[0]/(trials[0]+trials[1]))
print(trials[2]/(trials[2]+trials[3]))