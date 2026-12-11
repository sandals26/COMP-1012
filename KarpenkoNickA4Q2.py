class Junction():
    
    def __init__(self, name, juncType):
        self.name = name
        self.juncType = juncType
        self.pipes = []
    
    def __str__(self):
        stringOtp = "{} is a {} junction connected to: ".format(self.name, self.juncType)
        for i in range(len(self.pipes)-1):
            stringOtp += "{}, ".format(self.pipes[i].getOtherJunc(self.name))
        stringOtp += "{}".format(self.pipes[-1].getOtherJunc(self.name))
        return stringOtp
    
    def getName(self):
        return self.name
    
    def getType(self):
        return self.juncType
    
    def addPipe(self, pipe):
        self.pipes.append(pipe)
        
    def getPipes(self):
        return self.pipes
   
class Pipe():

    def __init__(self, junc1, junc2, watFloTim):
        self.junc1 = junc1
        self.junc2 = junc2
        self.watFloTim = watFloTim
        
    def __str__(self):
        return "{} and {} are connected by a pipe with a water transit time of {} min.".format(self.junc1.name, self.junc2.name, self.watFloTim)
    
    def getWatFloTim(self):
        return self.watFloTim
    
    def getOtherJunc(self, juncName):
        returnStr = ""
        
        if self.junc1.name == juncName:
            returnStr = self.junc2.name
            
        elif self.junc2.name == juncName:
            returnStr = self.junc1.name
            
        else:
            returnStr = "ERROR: '{}' is not the name of a junction connected by this pipe"
            
        return returnStr

def checkConnection(junc1Name, junc2Name, juncDict):
    otpMsg = "ERROR: '{}' is not the name of a junction.".format(junc1Name)
    
    if junc1Name in juncDict:
        otpMsg = "ERROR: '{}' is not the name of a junction.".format(junc2Name)
        
        if junc2Name in juncDict:
            
            junc1 = juncDict[junc1Name]
            junc2 = juncDict[junc2Name]
            otpMsg = "There is NOT a direct pipe connection between {} and {}.".format(junc1.name, junc2.name)
            
            for i in junc1.pipes:
                if i.getOtherJunc(junc1.name) == junc2.name:
                    
                    otpMsg = "There IS a direct pipe connection between {} and {}.".format(junc1.name, junc2.name)
    return otpMsg

def findPath(juncDict, start:Junction, end:Junction, visited):
    hasFound = False
    visited.append(start)
    for i in start.pipes:
        if not hasFound:
            otherJunc = juncDict[i.getOtherJunc(start.name)]
            if not( otherJunc in visited):
                if otherJunc == end:
                    hasFound = True
                else:
                    hasFound = findPath(juncDict, otherJunc, end, visited)
    return hasFound

def totalWaterFlow(juncList):
    countedJuncs = []
    totalFlow = 0.0
    for i in juncList:
        countedJuncs.append(i.name)
        for j in i.pipes:
            if not (j.getOtherJunc(i.name) in countedJuncs):
                totalFlow += j.watFloTim
    return totalFlow
    
    
def main():
    
    juncFile = input("Please enter the name of the junction file > ")
    juncList = []
    juncDict = dict()
    
    with open(juncFile) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            splitLine[-1] = splitLine[-1].strip()
            myJunc = Junction(splitLine[0], splitLine[1])
            
            juncList.append(myJunc)
            juncDict[myJunc.name] = myJunc
            
            
    pipeFile = input("Please enter the name of the pipe file > ")
    print()
    with open(pipeFile) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            splitLine[-1] = splitLine[-1].strip()
            
            junc1 = splitLine[0]
            junc2 = splitLine[1]
            
            if junc1 in juncDict and junc2 in juncDict:
                
                newPipe = Pipe(juncDict[junc1], juncDict[junc2], float(splitLine[2]))
                juncDict[junc1].addPipe(newPipe)
                juncDict[junc2].addPipe(newPipe)
                        
            else:
                print("ERROR: pipe connects unowkn junction")
                
    
    for item in juncList:
        print(item)
    
    wantsContinue = True
    while wantsContinue:
        print()
        choice = input("Please enter an option (q to quit, t for total transit time, c to check direct connection, r to find route): ")
        if choice == "q":
            wantsContinue = False
        if choice == "t":
            print("The total water flow time across all pipes is {} minutes.".format(totalWaterFlow(juncList)))
        if choice == "c":
            firstJunc = input("Please enter the name of the first junction: ") 
            secondJunc = input("Please enter the name of the second junction: ")
            print(checkConnection(firstJunc, secondJunc, juncDict))     
        if choice == "r":
            firstJunc = input("Please enter the name of the first junction: ") 
            secondJunc = input("Please enter the name of the second junction: ")            
            isPath = findPath(juncDict, juncDict[firstJunc], juncDict[secondJunc], [])
            if isPath:
                print("There IS a water route from {} to {}.".format(firstJunc, secondJunc))
            else:
                print("There is NOT a water route from {} to {}.".format(firstJunc, secondJunc))
    print("Program Terminated Normally")
    
    
if __name__ == "__main__":
    main()