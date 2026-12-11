"""KarpenkoNickA3Q2
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A3 Question 2
AUTHOR Nick Karpenko
VERSION 2026-Nov-20
PURPOSE: To find the growing degree days of a set growing season and how long it would take canola to mature in
said season
"""

import numpy as np

#Array of month names and the amount of days in the months
MONTH_NAMES = np.array(["May", "June", "July", "August", "September"])
MONTH_BOUNDS = np.array([31,30,31,31,30])

def readSeason(dataFile):
    """Reads the season file and gets all the days from it, what day number it was, what month it was, and what
        the mean temp it has
    
    Input:
        dataFile: string, the name of the data file where the info will be extracted
    Output:
        int array, what month it was for the day of the index
        int array, what the date is for the day of the index
        float array, what the mean temp of the day was
    """
    file = open(dataFile)
    file.readline()
    
    lines = file.readlines()
    months = np.zeros(len(lines), dtype=int)
    days = np.zeros(len(lines), dtype=int)
    meanTemp = np.zeros(len(lines), dtype=float)
    
    for i in range(0, len(lines)):
        
        splitLine = lines[i].split(",")
        
        months[i] = int(splitLine[6].strip('"'))
        days[i] = int(splitLine[7].strip('"'))
        
        if splitLine[13].strip('"') == "":
            meanTemp[i] = 0.0
        else:
            meanTemp[i] = float(splitLine[13].strip('"'))
            
    file.close()
    
    #Growing season is may to september, thus all days from May to September are kept (may is 5 and sep is 9)
    days = days[months >= 5]
    meanTemp = meanTemp[months >= 5]
    months = months[months >= 5]
    
    days = days[months <= 9]
    meanTemp = meanTemp[months <= 9]
    months = months[months <= 9]
    
    return months, days, meanTemp

def growingDegreeDays(meanTemp, baseTemp):
    """Gets the sum of all GDD of the growing season
    
    Input:
        meanTemp: float array, the mean temp of the days 
        baseTemp: float, the temperature which is used against the mean temp
    Output:
        int, the sum of all GDD of growing season
    """
    gDD = meanTemp[meanTemp > baseTemp]
    gDD = gDD - baseTemp
    
    totalGDD = sum(gDD)
    return totalGDD

def countDaysBelow(meanTemp, baseTemp):
    """Gets the number of days under the target temp
    
    Input:
        meanTemp: float array, the mean temp of the days 
        baseTemp: float, the temperature which is used against the mean temp
    Output:
        int, the number of days below target temp        
    """
    daysBelow = meanTemp < baseTemp
    numDaysBelow = sum(daysBelow)
    
    return numDaysBelow

def maturityDay(meanTemp, baseTemp, gDDTarget):
    """gets how many days a plant would need to mature in the growing season
    
    Input:
        meanTemp: float array, the mean temp of the days 
        baseTemp: float, the temperature which is used against the mean temp
        gDDTarget: float, the sum of GDD that it needs to mature
    Output:
        int, the number of days to mature (0 if it doesnt mature)        
    """
    gDD = np.where(meanTemp > baseTemp, meanTemp - baseTemp, 0)
    sumGDD = 0
    count = 0
    
    while sumGDD < gDDTarget and count < len(gDD):
        sumGDD += gDD[count]
        count+=1
        
    if count == len(gDD):
        count = 0
        
    return count

def main():
    """Runs program and outputs nescessary data
    
    Input:

    Output:
     
    """
    fileName = input("Enter the name of the data file: ")
    months, days, meanTemp = readSeason(fileName)
    
    print("Growing season report for {}".format(fileName))
    print("{} {} to {} {}: {} days".format(months[0], days[0], months[-1], days[-1], len(days)))
    
    totalMeanTemp = sum(meanTemp)/len(meanTemp)
    print("Mean temperature: {:.2f} C".format(totalMeanTemp))
    
    print("Coldest day: {:.2f} C".format(meanTemp.min()))
    print("Warmest day: {:.2f} C".format(meanTemp.max()))
    
    daysBelow5 = countDaysBelow(meanTemp, 5)
    print("Days below 5 C: {}".format(daysBelow5))
    print("Growing degree days (base 5 C): {:.1f}".format(growingDegreeDays(meanTemp,5)))
    print("Growing degree days (base 10 C): {:.1f}".format(growingDegreeDays(meanTemp,10)))
    
    canolaReady = maturityDay(meanTemp, 5, 1100)
    
    #Gets the date of maturity if day 1 = may 1 and day 2 = may 2 and day 3 = may 3...
    whatDay = canolaReady
    whatMonth = 0
    while whatDay > 0:
        whatDay -= MONTH_BOUNDS[whatMonth]
        if whatDay > 0:
            whatMonth += 1
    whatDay += MONTH_BOUNDS[whatMonth]
    
    if canolaReady > 0:
        print("Canola (1100 GDD, base 5 C) is ready on {} {} (day {} of the season)".format(MONTH_NAMES[whatMonth], whatDay, canolaReady))
    else:
        print("Canola does not reach maturity")
        
        
    print("Program terminated normally")
        
if __name__ == "__main__":
    main()
