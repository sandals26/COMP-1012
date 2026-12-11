"""KarpenkoNickA2Q3
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A2 Question 3
AUTHOR Nick Karpenko
VERSION 2026-Nov-1
PURPOSE: Generate a "mansion" from a given file and simulate a set number of walks at a set seed from it and
calculate the maen and standard deviation of doors gone through and rooms seen to reach the exit
"""
import random
import math

def loadMansion(fileName):
    """Generates a mansion (creastes a dictionary of all rooms and what room they lead to, the seed for random, the 
       number of walks to simulate, where to start and the exit)
        
    Input:
        fileName: string, the name of the file where the mansion information is stored
    Output:
        seed: int, the seed for random
        walks: int, the number of walks to simulate
        start: int, the room number where the walks start at
        exitRoom: int, the exit room nume
        doors: dictionary, {[key: string, the room number]: [array, the rooms which this room leads to]}
    """
    #Opens the file which was passed into the function
    mansionFile = open(fileName)
    
    #Reads the first line
    readingLine = mansionFile.readline().split(" ")
    #The first line will always contain two things, the seed and the number of walks to simulate, so we go through
    # 2 things in the list and strip them
    for i in range(0,2):
        readingLine[i] = readingLine[i].strip()
        
    #Seed is always the first thing in the file on the first line
    seed = int(readingLine[0])
    #Number of walks to simulate is the second thing on the first line
    walks = int(readingLine[1])
    
    #Stores a list of the next line
    readingLine = mansionFile.readline().split(" ")
    
    #strips line as seen above
    for i in range(0,3):
        readingLine[i] = readingLine[i].strip()
        
    #The 2nd thing on the line is where the walks start and the 3rd thing on the line is where the exit room number 
    # is
    start = readingLine[1]
    exitRoom = readingLine[2]
    
    #initialises the doors dictionary which contains the list of rooms and which room they lead to (door number is the
    # key and the value is the list of rooms which that room leads to)
    doors = {}
    #Since in the file line 3 coresponds to room zero and the lines after that correspond to rooms 1,2,3... this 
    # initialises a count for which room this line corresponds to starting from 0
    whichRoom = 0
    
    #goes through every last line in the file
    for line in mansionFile:
        
        #splits and strips line as shown above except this since the length of how many rooms it can lead to, the
        # range is up to the length of the splitLine
        splitLine = line.split(" ")
        for i in range(0,len(splitLine)):
            splitLine[i] = splitLine[i].strip()
            
        #Makes an entry in the dictionary for which room this is and the list of doors and where they lead to
        doors[str(whichRoom)] = splitLine
        #Increments whichRoom by 1
        whichRoom += 1     
        
    #closes the file
    mansionFile.close()
    #Returns values as explained in the doc string
    return seed, walks, start, exitRoom, doors
    
    
def walkOnce(doors, start, exitRoom):
    """Completes one single walk and saves how long it took and how many rooms it visited to complete said walk
        
    Input:
        doors: dictionary, the dictionary of all rooms and what rooms they lead to
        start: string, the room where the walk starts
        exitRoom: string, the room in which the walk ends
    Output:
        howLong: int, how many doors did the program go theough to get to the exit room
        int, the length of the set of how many rooms the program has walked through to get to the exit
    """
    
    #Starts the program at the starting room
    currentRoom = start
    #Initialises the count of how many doors the program went through
    howLong = 0
    #Initialises the set of how many rooms have been seen, with the starting room already being in it
    roomsSeen = {start}
    
    #Loops until the room the program is in is the exit room
    while currentRoom != exitRoom:
        
        #Randomly chooses from the list of doors that lead to different rooms from the room it currently is in by
        # accessing the doors dictionary at they key of currentRoom
        currentRoom = random.choice(doors[currentRoom])
        
        #Adds the current room to the set of all rooms seen and since sets can only have one of each value, it doesnt
        # have to check if it is already in the set
        roomsSeen.add(currentRoom)
        
        #increments how long by one because the number of doors it went through increased by 1
        howLong += 1
        
    #returns values as seen in the doc string
    return (howLong, len(roomsSeen))
    
    
def runWalks(doors, start, exitRoom, walks):
    """Simulates a number of walks and saves each time per walk and the rooms seen per walk
        
    Input:
        doors: dictionary, the dictionary of all rooms and what rooms they lead to
        start: string, the room where the walk starts
        exitRoom: string, the room in which the walk ends    
        walks: int, the number of walks to simulate    
    Output:
        totalTime: list, a list of all the doors walked through for each walk per walk([4,5,4,3] where each number is 
        a different walk)
        totalSeen: list, a list of all the rooms seen in each ealk per walk ([4,5,4,3] where each number is a 
        different walk)
    """
    
    #Initialises the two lists of all walk times and all room seens
    totalTime = []
    totalSeen = []
    
    #Loop for however many walks is inputted into the function
    for i in range(0,walks):
        
        #Saves the result from one walk with the start and exit and doors as passed into this function
        result = walkOnce(doors, start, exitRoom)
        
        #Result[0] is the number of doors a walk passed through, thus it is added to the all walks list
        totalTime.append(result[0])
        #Result[1] is the number of rooms seen in a walk, thus it is appended to the all rooms seen list
        totalSeen.append(result[1])
        
    #Returns values as dictated in the doc string
    return (totalTime, totalSeen)
        

def meanAndStd(values):
    """Gets the mean and standard distribution of a list of values
        
    Input:
        values: list, a list of values   
    Output:
        mean: float, the average of the list of values
        deviation: float, the standard deviation of the values
    """
    
    #The total sum of all the values in the list
    sumValues = 0
    
    #Adds all the values of the list of values
    for x in values:
        sumValues += x
    #divides the sum by the total number of values to get the mean
    mean = sumValues/len(values)
    
    #The sum of all the values (for standard deviation)
    devValues = 0
    
    #The sum part of the standard deviation (Sum of all (values-mean)^2)
    for x in values:
        devValues += (x-mean)**2
    #Takes the square root of the sum of standard deviation by the number of all values (as needed for the standard 
    # deviation formula)
    deviation = math.sqrt(devValues / len(values))
    
    #Returns values as seen above
    return (mean, deviation)


def displayResults(rooms, start, exitRoom, walks, doorsWalked, roomsSeen):
    """Outputs the results of the trial
        
    Input:
        rooms: int, the number of rooms in the mansion
        start: string, the room where the walk starts
        exitRoom: string, the room in which the walk ends    
        walks: int, the number of walks to simulate   
        doorsWalked: list of all the doors walked through in the simulation
        roomsSeen: list of all rooms seen in the simulation 
    Output:
        None
    """
    
    #prints the number of rooms in the mantion, where it starts, and where the exit is
    print("Mansion: {} rooms , start in room {}, exit in room {}".format(rooms, start, exitRoom))
    
    #prints the number of walks simulated
    print("Walks simulated: {}".format(walks))
    
    #gets the mean and standard deviation of all doors walked through
    walkedAvg = meanAndStd(doorsWalked)
    #gets the mean and standard deviation of all rooms seen
    seenAvg = meanAndStd(roomsSeen)
    
    #prints the mean and standard deviation of all doors walked through
    print("Doors walked through: mean {:.2f}, standard deviation {:.2f} (doors)".format(walkedAvg[0], walkedAvg[1]))
    #prints the mean and standard deviation of all rooms seen
    print("Different rooms seen: mean {:.2f}, standard deviation {:.2f} (rooms)".format(seenAvg[0], seenAvg[1]))
    
    
def main():
    #Gets the name of the file containing the mantion
    fileName = input("Enter The mansion file name: ")
    #Loads the output of loadMansion into seed, walks, start, exitRoom, and doors
    seed, walks, start, exitRoom, doors = loadMansion(fileName)
    
    #seeds the seed from mantionFile
    random.seed(seed)
    
    #Stores the result (two lists) of runWalks into resultWalks and resultRooms
    resultWalks, resultRooms = runWalks(doors, start, exitRoom, walks)
    
    #runs display results with the needed parameters
    displayResults(len(doors), start, exitRoom, walks, resultWalks, resultRooms)

if __name__ == "__main__":
    main()