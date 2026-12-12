"""KarpenkoNickA4Q1
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A4 Question 1
AUTHOR Nick Karpenko
VERSION 2026-Dec-11
PURPOSE: to model the power output and connections between solar panel power generators on a graph from given documents
"""

import matplotlib.pyplot as plt

import numpy


def openFile(file):
    """Creates a dictionary of solar inverters from given file
    
    Input:
        file: string, the name of the file where the info is taken from
    Output:
        dictionary of tuples, the solar inverters with their ID being the key     
    """
    inverters = dict()
    
    with open(file) as myFile:
        
        for line in myFile:
            
            splitLine = line.split(",")
            #Splitline[-1] is the last element and thus has \n, so this cleans it
            splitLine[-1] = splitLine[-1].strip()
            #In the file, the 3rd element coresponds to the ID of the inverter, so it gets set to the key, and the
            # rest of the line (minus the name) gets sent into a list
            inverterList = splitLine[0:3] + splitLine[4:-1]
            #Initialising the list for the name of the inverter
            nameInverter = []
            #Checks if last element has ; symbol, splits if it does and returns list of the whole name
            if ";" in splitLine[-1]:
                nameInverter = splitLine[-1].split(";")
            inverterList.append(nameInverter)
            print(inverterList)
            inverters[splitLine[3]] = tuple(inverterList)        
            
    return inverters
    
    
def filterByPower(inverters, minPower:float):
    """Returns an array of inverters that have a power output above a specified minimum, it returns their 
    X components, Y components, and power output
    
    Input:
        inverters: dictionary of tuples, the list of all inverters
        minPower: float, the minimum power that the inverters are being filtered by
    Output:
        2D array of floats, Rows: each inverter Columns: 0 is x-pos 1 is y-pos and 2 is power output        
    """
    fulfilInverters = list()
    
    for id in inverters:
        #inverters[key][3] = the power output of the inverter with matching ID
        if float(inverters[id][3]) >= minPower:
            fulfilInverters.append(id)
    #The array needs 3 columns for x and y positions and power output, thats why the three is there
    filteredInverters = numpy.zeros((len(fulfilInverters), 3), dtype=float)
    
    for i in range(len(fulfilInverters)):
        
        id = fulfilInverters[i]
        #inverters[key][0] is the x pos, inverters[key][1] is the y pos, and inverters[key][3] is the power
        # output
        inverterInfo = numpy.array([float(inverters[id][0]), float(inverters[id][1]), float(inverters[id][3])])
        filteredInverters[i] = inverterInfo
        
    return filteredInverters


def getConnections(fileName, inverters):
    """Gets data for all conections between solar inverters and records their starting and ending pos
    
    Input:
        fileName: string, the name of the file with all the connections
        inverters: dictionary of tuples: dictionary of all inverters
    Output:
        3D array of floats, all connections, Axis 0: a connection, Axis 1: x pos or y pos, Axis 2: initial or final 
        component        
    """
    conectionNames = []
    
    with open(fileName) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            #last element has \n, cleans it
            splitLine[-1] = splitLine[-1].strip()
            #splitLine[0] and splitLine[1] is the names of the inverters the connection connects
            conectionNames.append(tuple([splitLine[0], splitLine[1]]))
            
    #The number of connections changes, but the number of components doesnt (x or y always) (initial var or 
    # final var always)
    connections = numpy.zeros((len(conectionNames),2,2),dtype=float)
    
    for i in range(len(conectionNames)):
        #Just in case the stations in the file arent in the inverter dictionary, defaults all components to 0
        x1 = 0
        y1= 0
        x2 = 0
        y2 = 0
        #connectionsNames [i][0] is the name of the first inverter of this connection, connectionNames[i][1]
        # is the name of the second inverter of this connection
        station1Name = conectionNames[i][0]
        for key in inverters:
            #Making sure the name list exists (inverters[key][0] is the name in list format)
            if len(inverters[key][-1]) != 0:
                #Inverters[key][-1][0] is the station name
                if inverters[key][-1][0] == station1Name:
                    #inverters[key][0] and inverters[key][1] correspond to x and y components respectivley
                    x1 = float(inverters[key][0])
                    y1 = float(inverters[key][1])

        station2Name = conectionNames[i][1]
        for key in inverters:
            if len(inverters[key][-1]) != 0:
                if inverters[key][-1][0] == station2Name:
                    x2 = float(inverters[key][0])
                    y2 = float(inverters[key][1])
        
        xComps = numpy.array([x1, x2])
        yComps = numpy.array([y1, y2])
        allComps = numpy.array([xComps, yComps])
        
        connections[i] = allComps
    return connections


def plotConnections(connections):
    """Plots the connections between inverters given a 3D array of cable connections
    
    Input:
        connections, 3D array of floats, all connections, Axis 0: a connection, Axis 1: x pos or y pos, Axis 2: initial or final 
        component 
    Output:
     
    """
    for item in connections:
        #item[0][0] and item[0][1] are the initial and final x-pos, item[1][0] and item[1][1] are the initial and
        # final y - pos
        plt.plot([item[0][0], item[0][1]], [item[1][0], item[1][1]], lw=2.0, c='b')


def main():
    """Runs the program, gets the inverter and connections data and plots them on a graph
    
    Input:

    Output:
     
    """
    solarFile = input("Please enter the name of the solar inverter file > ")
    inverters = openFile(solarFile)
    
    minPower = int(input("Please enter the minimum power output to display > "))
    inverterArr = filterByPower(inverters, minPower)
    
    #Using the size formula gicen by assignment, multiplying by constant 0.04 because that makes it look good
    # inverterArr[:,2] is all the power outputs because inverterArr[i][2] is an individual inverters power output
    size = (inverterArr[:,2] ** 2) * 0.04
    #inverterArr[:,0] is all the inverter x pos, and inverterArr[:,1] is all the Y pos
    plt.scatter(inverterArr[:,0], inverterArr[:,1], s=size, c='r', alpha=0.6)
    
    
    cableFile = input("Please enter the name of an electrical cable connection file >")
    connections = getConnections(cableFile, inverters)
    plotConnections(connections)
    
    plt.show()
    
    print("Program Terminated Normally")
    
    
if __name__ == "__main__":
    main()