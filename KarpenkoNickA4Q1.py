import matplotlib.pyplot as plt

import numpy


def openFile(file):
    
    inverters = dict()
    
    with open(file) as myFile:
        
        for line in myFile:
            
            splitLine = line.split(",")
            splitLine[-1] = splitLine[-1].strip()
            inverters[splitLine[3]] = tuple(splitLine[0:3] + splitLine[4:])
            
    return inverters
    
    
def filterByPower(inverters, minPower):
    
    fulfilInverters = list()
    
    for id in inverters:
        if float(inverters[id][3]) >= minPower:
            fulfilInverters.append(id)
            
    filteredInverters = numpy.zeros((len(fulfilInverters), 3), dtype=float)
    
    for i in range(len(fulfilInverters)):
        
        id = fulfilInverters[i]
        inverterInfo = numpy.array([float(inverters[id][0]), float(inverters[id][1]), float(inverters[id][3])])
        filteredInverters[i] = inverterInfo
        
    return filteredInverters


def getConnections(fileName, inverters):
    conectionNames = []
    
    with open(fileName) as myFile:
        for line in myFile:
            
            splitLine = line.split(",")
            splitLine[-1] = splitLine[-1].strip()
            conectionNames.append(tuple([splitLine[0], splitLine[1]]))
            
    connections = numpy.zeros((len(conectionNames),2,2),dtype=float)
    
    for i in range(len(conectionNames)):
        #Look through inverters, last value
        #See if last value matches with connection names[i][0]
        #If does, send it
        station1Name = conectionNames[i][0]
        for key in inverters:
            if inverters[key][-1][:-4] == station1Name:
                x1 = float(inverters[key][0])
                y1 = float(inverters[key][1])

        station2Name = conectionNames[i][1]
        for key in inverters:
            if inverters[key][-1][:-4] == station2Name:
                x2 = float(inverters[key][0])
                y2 = float(inverters[key][1])
        
        #Here were gonna need a bigger boat, aka two x components
        xComps = numpy.array([x1, x2])
        #Here were gonna need another boat, aka two y components
        yComps = numpy.array([y1, y2])
        #Here were gonna need to slam them together into one array
        allComps = numpy.array([xComps, yComps])
        
        #Here were gonna toss it into another array, axis 1: Some connection, Axis 2: x or y Axis 3: a1 a2
        connections[i] = allComps
    return connections


def plotConnections(connections):
    
    for item in connections:
        plt.plot([item[0][0], item[0][1]], [item[1][0], item[1][1]], lw=2.0, c='b')


def main():
    
    solarFile = input("Please enter the name of the solar inverter file > ")
    inverters = openFile(solarFile)
    
    minPower = int(input("Please enter the minimum power output to display > "))
    inverterArr = filterByPower(inverters, minPower)
    
    size = (inverterArr[:,2] ** 2) * 0.04
    plt.scatter(inverterArr[:,0], inverterArr[:,1], s=size, c='r', alpha=0.6)
    
    
    cableFile = input("Please enter the name of an electrical cable connection file >")
    connections = getConnections(cableFile, inverters)
    plotConnections(connections)
    
    plt.show()
    
    print("Program Terminated Normally")
    
    
if __name__ == "__main__":
    main()