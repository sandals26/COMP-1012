"""KarpenkoNickA2Q1
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A2 Question 1
AUTHOR Nick Karpenko
VERSION 2026-Nov-1
PURPOSE: Intakes an insurance policy file and a claims file, then outputs information about the territories which
are covered 
"""
#---------------------------------------------------------------------------------------------------------------
#Declaring variables
#---------------------------------------------------------------------------------------------------------------


#Dictionary of policies, their territories and their exposure, where the policies are the keys, [0] is the territory
#and [1] is the eposure
policyDict = {}

#Dictionary of all territories, Key is the territory, [0] is the total exposure of the territory, [1] is the total
#number of claims of the territory, and [2] is the total losses of the territory, "ALL" is initialised at the start 
# with 0 total exposure, 0 number of claims, and 0 losses
territoryDict = {"ALL":[0,0,0]}

#list of tuples where tuple[0] is the Claim ID, tuple[1] is the policy ID, and tuple[2] is the loss of the claim
unmatchedClaims = []
# a total of the unmatched claims [0] is the number of unmatched claims and [1] is their total losses
totalUnmatchedClaims = [0,0]

#Dictionary containing measured values of each province. Key is territories, [0] is the frequencey, [1] is the 
# sevreity, [2] is the total loss cost, [3] is the relativity (all of the territory)
measureDict = {}

#Foramtting output, Row format is used when the severity can't be calculated, otherwise NUM_ROW_FORMAT is used
HEADER_FORMAT = "{:10s} {:8s} {:6s} {:10s} {:9s} {:12s} {:13s} {:s}"
ROW_FORMAT = "{:10s} {:8.2f} {:6d} {:10.2f} {:9.4f}          {:2s} {:13.2f} {:s}"
NUM_ROW_FORMAT = "{:10s} {:8.2f} {:6d} {:10.2f} {:9.4f} {:12.2f} {:13.2f} {:.3f}"

#Getting the file names, oppening the files, then skipping over their headers to the actual information
policyFileName = input("Enter the policy file name: ")
claimFileName = input("Enter the claim file name: ")

policyFile = open(policyFileName)
policyFile.readline()

claimFile = open(claimFileName)
claimFile.readline()


#---------------------------------------------------------------------------------------------------------------
#Creating policy and territory dictionaries
#---------------------------------------------------------------------------------------------------------------


#Reads through policy file
for line in policyFile:
    
    #Seperates each piece of info 
    splitLine = line.split(",")
    
    #Because there are always 3 pieces of info (Policy ID, Territory, exposure), it only needs to strip 3 things
    for i in range(0,3):
        splitLine[i] = splitLine[i].strip()
        
    #creating the policy dict, where splitLine[0] is the policy code, [1] is the territory and [2] is the 
    # exposure, thus it is cast to a float
    policyDict[splitLine[0]] = (splitLine[1], float(splitLine[2]))

#Goes through the policies and sums up the total exposure per teritory
for key in policyDict:
    
    #Checks if the current policies territory is already in the teritory dictionary. Policy[key] is a policy 
    # (A1,A2 etc etc) [0] is the territory [1] is the exposure
    if policyDict[key][0] in territoryDict:
        
        #If it is in the territories dictionary, adds the exposure to the total exposure of the territory
        territoryDict[policyDict[key][0]][0] += policyDict[key][1]
        
    else:
        
        #Makes a new territory entry with the key of the territory of the policy, where policyDict[key] is current
        # policy, [0] is the territory of the policy, and [1] is the exposure of the policy. Since this program
        # deals with claims and losses later, it initialises the fields at 0 for now
        territoryDict[policyDict[key][0]] = [policyDict[key][1],0,0]
        
    #Since "all"[0] is always defined, we add the current exposure to total exposure
    territoryDict["ALL"][0] += policyDict[key][1]


#---------------------------------------------------------------------------------------------------------------
#Calculating claims and losses
#---------------------------------------------------------------------------------------------------------------

#Goes through the claim file
for line in claimFile:
    
    #Splits and strips a line as explained previously
    splitLine = line.split(",")
    for i in range(0,3):
        splitLine[i] = splitLine[i].strip()
        
    #since splitLine[2] is the loss on a claim, we cast it to a float
    splitLine[2] = float(splitLine[2])
    
    #since splitline[1] is the policy num, we check if it is in the policies provided
    if splitLine[1] in policyDict:
        
        #if it is:
        # policyDict[splitLine[1]][0] is just the territory of the policy of the claim's policy, and since 
        # territory[key][1] is the claims count, it is incremented by 1, and so is "ALL"[1] (because it is a total of
        # all teritories)
        territoryDict[policyDict[splitLine[1]][0]][1] += 1
        territoryDict["ALL"][1] += 1
        #territoryDict[key][2] is the total losses, so we increment it by the loss taken on the claim, this is also
        # done for "ALL"[2] (because it is a total of all territories)
        territoryDict[policyDict[splitLine[1]][0]][2] += splitLine[2]
        territoryDict["ALL"][2] += splitLine[2]
        
    else:
        #We add the whole line to unmatched claims ([0] is claim ID, [1] is the Policy num, and [2] is the losses)
        unmatchedClaims.append(tuple(splitLine))

#Goes through each item in umatched claims and
for item in unmatchedClaims:
    
    #Increments the count of total unmatche dclaims by 1
    totalUnmatchedClaims[0] += 1
    #adds the losses of the unmatched claim to all unmatched claims
    totalUnmatchedClaims[1] += float(item[2])


#---------------------------------------------------------------------------------------------------------------
#Measuring values of territories
#---------------------------------------------------------------------------------------------------------------


#Goes through the territory dictionary and for eaach item calculates needed values
for key in territoryDict:
    
    #Checks if there are any claims so that it doesn't divide by 0 (there will always be some number of exposure, 
    # otherwise there wouldn't be the territory in the list)
    if territoryDict[key][1] != 0:
        
        #Frequency is the num of claims / exposure
        frequency = territoryDict[key][1] / territoryDict[key][0]
        #severity is the total losses / num of claims
        severity = territoryDict[key][2] / territoryDict[key][1]
        #loss cost = total losses / exposure 
        lossCost = territoryDict[key][2] / territoryDict[key][0]
        
    #Only happens if no claims    
    else:
        
        #Since there are 0 claims, the frequency is 0
        frequency = 0
        #Severity is N/A because it cant't be calculated
        severity = "N/A"
        #Loss cost is 0 because total losses is 0
        lossCost = 0
        
    #Runs only for "ALL" key   
    if key == "ALL": 
        
        #Makes sure that there is a frequency (and therefore loss cost) for the "ALL" key
        if frequency != 0:
            
            #Relativity will always be 1 for the all case, because relativity is loss cost of territory / all loss 
            # cost, and this would be all loss cost / all loss cost, thus it woudl be 1            
            measureDict[key] = [frequency, severity, lossCost, 1]
            
        else:
            #If there isn't a loss cost, then relativity can't be measured thus it is N/A
            measureDict[key] = [frequency, severity, lossCost, "N/A"]
            
    #For every other key
    else:
        
        #As long as the total loss cost exists
        if measureDict["ALL"][2] != "N/A":
            #Relativity = loss cost / total loss cost
            relativity = lossCost / measureDict["ALL"][2]
            
        #Otherwise,
        else:
            #relativity isn't applicable
            relativity = "N/A"   
        #We plug in all the values into the measureDict
        measureDict[key] = [frequency, severity, lossCost, relativity]


#---------------------------------------------------------------------------------------------------------------
#Calculating claims and losses
#---------------------------------------------------------------------------------------------------------------


#Printing the header
print(HEADER_FORMAT.format("Territory", "Exposure", "Claims", "Losses ($)", "Frequency", "Severity ($)", "Loss Cost ($)", "Relativity"))

#Goes through every territory
for key in territoryDict:
    
    #If it has a severity:
    if measureDict[key][1] != "N/A":
        #Print's out the numbered verison of the ROW_FORMAT
        print(NUM_ROW_FORMAT.format(key, territoryDict[key][0], territoryDict[key][1], territoryDict[key][2], measureDict[key][0], measureDict[key][1], measureDict[key][2], measureDict[key][3]))
        
    #If the relativity is 0 and thus the severity is N/A
    elif measureDict[key][3] == 0.0:
        #prints out the ROW_FORMAT, but the end is replaced with 0.000 so that i wouldn't have to make another row
        # format
        print(ROW_FORMAT.format(key, territoryDict[key][0], territoryDict[key][1], territoryDict[key][2], measureDict[key][0], measureDict[key][1], measureDict[key][2], "0.000"))
        
    else:
        #prints the row format
        print(ROW_FORMAT.format(key, territoryDict[key][0], territoryDict[key][1], territoryDict[key][2], measureDict[key][0], measureDict[key][1], measureDict[key][2], measureDict[key][3]))
        
#Prints the unmatched claims
print("Unmatched claims (left out of the table): {}, totalling {:.2f}".format(totalUnmatchedClaims[0], totalUnmatchedClaims[1]))

#Closes the files
policyFile.close()
claimFile.close()

#Signifies the end of processing
print("End of processing")