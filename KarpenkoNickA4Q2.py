"""KarpenkoNickA4Q2
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A4 Question 2
AUTHOR Nick Karpenko
VERSION 2026-Dec-11
PURPOSE: to model a water distribution network and to give engineers the tools to analyze it
"""
class Junction():
    
    def __init__(self, name, juncType):
        """Initialises object
        
        Input:
            self: Junction, this object
            name: string, name of junction
            juncType: string, type of junction it is
        Output:

        """
        self.name = name
        self.juncType = juncType
        #A list of pipes
        self.pipes = []
    
    def __str__(self):
        """Returns string when object is typecast into string
        Input:
            self: Junction, this object
        Output:
            string, the output message
        """
        stringOtp = "{} is a {} junction connected to: ".format(self.name, self.juncType)
        #Acounts for variable number of pipes in list
        for i in range(len(self.pipes)-1):
            stringOtp += "{}, ".format(self.pipes[i].getOtherJunc(self.name))
        stringOtp += "{}".format(self.pipes[-1].getOtherJunc(self.name))
        return stringOtp
    
    def getName(self):
        """Returns objects name
        Input:
            self: Junction, this object
        Output:
            string, this junctions name
        """        
        return self.name
    
    def getType(self):
        """Returns junction type
        Input:
            self: Junction, this object
        Output:
            string, this junctions type
        """
        return self.juncType
    
    def addPipe(self, pipe):
        """Adds pipe object into a list of all pipes within this object
        Input:
            self: Junction, this object
            pipe: Pipe, pipe object connecting this junction
        Output:
            
        """
        self.pipes.append(pipe)
        
    def getPipes(self):
        """Returns pipe list of this object
        Input:
            self: Junction, this object
        Output:
            list, list of objects pipes
        """
        return self.pipes
   
class Pipe():

    def __init__(self, junc1, junc2, watFloTim):
        """Initialises object
        Input:
            self: Pipe, this object
            junc1: Junction, junction which pipe connects to
            junc2: Junction, other junction which pipe connects to
            watFloTim: float, the water flow time of pipe
        Output:
            
        """
        self.junc1 = junc1
        self.junc2 = junc2
        self.watFloTim = watFloTim
        
    def __str__(self):
        """Returns string when object is typecast into string
        Input:
            self: Pipe, this object
        Output:
            string, the output message
        """
        return "{} and {} are connected by a pipe with a water transit time of {} min.".format(self.junc1.name, self.junc2.name, self.watFloTim)
    
    def getWatFloTim(self):
        """Returns water flow time
        Input:
            self: Pipe, this object
        Output:
            float, water flow time
        """
        return self.watFloTim
    
    def getOtherJunc(self, juncName):
        """Returns connecting junction from junction name
        Input:
            self: Pipe, this object
            juncName: string, the name of the junction which is being searched from
        Output:
            float, water flow time
        """
        returnStr = ""
        
        if self.junc1.name == juncName:
            returnStr = self.junc2.name
            
        elif self.junc2.name == juncName:
            returnStr = self.junc1.name
            
        else:
            returnStr = "ERROR: '{}' is not the name of a junction connected by this pipe"
            
        return returnStr

def checkConnection(junc1Name, junc2Name, juncDict):
    """Checks if there is a direct connection between given junctions
    
    Input:
        junc1Name: string, the name of the first junction
        junc2Name: string, the name of the second junction
        juncDict: the dictionary of all junctions
    Output:
        string, output message of if there is a junction connectino or not (or error message if juncs werent
        recognized)    
    """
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
    """Finds out if there is a path from selected junction to selected other junction
    
    Input:
        juncDict: dictionary of all junctions, key: name of junction it holds the junction object with coresponding 
        name
        start: Junction, the junction object where the path search starts from
        end: Junction, the target destination
        visited: list of Junctions, every junctino this program has 'visited'
    Output:
        bool, True if there is a path False if not
    """
    #Assumes no path until one is found
    hasFound = False
    #Marks this junction as "visited" so no junction loops back to one it already went to
    visited.append(start)
    #For every pipe in the junction
    for i in start.pipes:
        #Checks if the path has been found (saves time on checking if all paths)
        if not hasFound:
            #otherJunc is the junction which is connected by this pipe
            otherJunc = juncDict[i.getOtherJunc(start.name)]
            #Makes sure that the other junction is not one that was visited
            if not(otherJunc in visited):
                #returns "true" if the other one is the target pipe
                if otherJunc == end:
                    hasFound = True
                #Runs search until all connected juncs have been visited
                else:
                    hasFound = findPath(juncDict, otherJunc, end, visited)
    #Pretty much, runs search on start, goes to second pipe which goes to next, until hits end and then returns true.
    # If it hits a dead end it returns to closest previous junction with available pipe (otherJunc) to search.
    # Doesn't run in circles because it never visits a junction it already has visited. The reason their shown as 
    # visited before anything else is done is because the entire time this is runnning, each junction is "searching"
    # for the target, thus it is treated as if it has alrady been completley visited.
    return hasFound

def totalWaterFlow(juncList):
    """Gets the total water flow time of this system. Counts once per pipe
    
    Input:
        juncList: list, list of all junctions
    Output:
        float, total water flow time
    """
    #initialising variables
    countedJuncs = []
    totalFlow = 0.0
    for i in juncList:
        countedJuncs.append(i.name)
        for j in i.pipes:
            #Kinda same principle as the recursion problem. Count all conections of given junction, then if any 
            # junctrion connects to it again we know it is already counted because we counted all pipes of said
            # junction
            if not (j.getOtherJunc(i.name) in countedJuncs):
                totalFlow += j.watFloTim
    return totalFlow
    
    
def main():
    """Runs program, gets the junction and pipe file and loads them into a list of junctions and dictionary of
    junctions, then runs the tools loop.
    
    Input:

    Output:

    """
    juncFile = input("Please enter the name of the junction file > ")
    juncList = []
    juncDict = dict()
    
    with open(juncFile) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            #Splitline[-1] is the end, has \n, thus it is stripped to remove
            splitLine[-1] = splitLine[-1].strip()
            #junction file contains the name and type of junction at positions 0 and 1, thus it is loaded
            # onto the junction
            myJunc = Junction(splitLine[0], splitLine[1])
            
            juncList.append(myJunc)
            juncDict[myJunc.name] = myJunc
            
            
    pipeFile = input("Please enter the name of the pipe file > ")
    print()
    with open(pipeFile) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            #Splitline[-1] is the end, has \n, thus it is stripped to remove
            splitLine[-1] = splitLine[-1].strip()
            
            #splitLine[0] and [1] are the names of the two connecting junctions, strings
            junc1 = splitLine[0]
            junc2 = splitLine[1]
            
            if junc1 in juncDict and junc2 in juncDict:
                
                #splitLine[2] is the water flow time of the pipe
                newPipe = Pipe(juncDict[junc1], juncDict[junc2], float(splitLine[2]))
                #Both the list and dictionary are references to objects, thus it affectslist as well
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