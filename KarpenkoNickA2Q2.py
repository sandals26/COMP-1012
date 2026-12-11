"""KarpenkoNickA2Q2
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A2 Question 2
AUTHOR Nick Karpenko
VERSION 2026-Nov-1
PURPOSE: Intakes a "scans" files which contains scans, damaged scans, and products, and outputs the scans and products
and potential fixes
"""

def isValid(digit: str):
    """Calcualates if a code is valid (divisible by 10)
    
    Input:
        digit: string, code that is being checked
    Output:
        boolean, if its valid or not
    """
    #The sum of all digits with their respective weights
    sumNum = 0
    
    #checks to see if the digit is 12 charachters long, if it isn't, returns false
    if len(digit) != 12:
        return False
    
    #Since the length is 12, it goes through digits 1-12
    for i in range(0,12):
        
        #Checks to see if the current digit is numeric
        if digit[i].isnumeric():
            
            #If it's divisible by 2 (even)
            if i % 2 != 0:
                
                #The digits weight is 1 and it is added to the total as is
                sumNum += int(digit[i])
                
            #If its odd  
            else:
                
                #The digits weight is 3, and it is added to the total multiplied by 3
                sumNum += (int(digit[i]) * 3)
        
        #If any of the digits aren't numbers returns False
        else:
            return False        
    #Checks to see if the sum is divisble by 10            
    if sumNum % 10 == 0:
        #returns true if it is divisble by 10
        return True
    else:
        #returns false if otherwise
        return False



def fillUnreadable(code: str):
    """Checks what numbers a code could fill if it has a missing number
    
    Input:
        code: string, the code which it is going to repair
    Output:
        validCodes: list of codes (strings) that could be valid repairs
    """   
    #Initialises the valid codes list 
    validCodes = []
    
    #Codes that are passed through here will always be 12 charachters long, so this goes through each charachter
    # once
    for i in range(0,12):
        
        #Checks if the charachter at this index is the missing code
        if code[i] == "?":
            
            #Goes through each unit numbe (1-9)
            for j in range(0,10):
                
                #Replaces the index at which the damaged code was found with a digit (0-9)
                testCode = code[:i] + str(j) + code[i+1:]
                #Checks if the text code is valid
                if isValid(testCode):
                    #if it is, add the valid code to the list of all valid codes
                    validCodes.append(testCode)
    #returns list of all valid codes
    return validCodes

def findSwaps(code: str):
    """Checks if a code could be valid if you swap the numbers arounf
    
    Input:
        code: string, the code which it is going to repair
    Output:
        validCodes: list of codes (strings) that could be valid repairs
    """ 
    #Initialises valid code list
    validOutputs = []
    
    #Since all codes passed into this function are 12 chars long, we go through each charachter and swap them with 
    # the next one, and since the last charachter can't be swapped with anything, we only go from charachters 0-10
    for i in range(0,11):
        
        #swaps code at index i with code at index i+1
        testCode = code[:i] + code[i+1] + code[i] + code[i+2:]
        
        #checks to see if the code is valid
        if isValid(testCode):
            #Adds code to possible list of repairs if valid
            validOutputs.append(testCode)
    #Returns list of all possible repairs
    return validOutputs

def checkScan(code):
    """Checks what type of code this is (valid,replace,swap,can't) and returns possible solutions if needed or if 
       there are any 
    
    Input:
        code: string, the code which it is going to repair
    Output:
        tuple, (string of what type this is, returnCodes: list of valid code repairs)
    """ 
    
    #checks that the length of the code is 12 chars long, if it isn't returns a can't repair and no solutions
    if len(code) != 12:
        return (("Cannot Repair", []))
    
    else:
        #Checks if the base code is valid
        if isValid(code):
            #if it is just returns "valid" and no code repairs
            return("valid",[])
        #passes fillUnreadable() into return codes
        returnCodes = fillUnreadable(code)
        #if returnCodes isn't [] and thus fillUnreadable returned an actual solution
        if returnCodes != []:
            #returns that the problem was an unreadable digit and the possible solutions
            return(("unreadable digit", returnCodes))
        
        #Runs if fillUnreadable didn't work. passes findSwaps into returncode
        returnCodes = findSwaps(code)
        #if return code isn't blank and therfore findSwaps worked
        if returnCodes != []:
            #returns that the problem was a swapped code and that the possible fixes
            return(("possible swap", returnCodes))
        
        #if nothing worked returns that it can't be repaired and no solutions in the list
        else:
            return (("cannot repair", []))
        

def main():
    #Gets the name and opens the file with the scans
    scanFileName = input("Enter the scan file name: ")
    scanFile = open(scanFileName)
    
    #Initialises the different sums of types of codes
    valid = 0
    unreadable = 0
    swaps = 0
    cantRepair = 0
    
    #prints the header
    print("{:16s}{:20s}{:s}".format("Code","Product","Result"))
    
    #goes through the file with the scans
    for line in scanFile:
        #splits the line which contains a product and a code
        splitLine = line.split(",")
        #since there will always be 2 things in the line, it goes through the two things and strips them
        for i in range(0,2):
            splitLine[i] = splitLine[i].strip()
        #passes the results of checkScan of the code of this line into results
        results = checkScan(splitLine[0])
        
        #If the result of checkScan was valid
        if results[0] == "valid":
            
            #Increments alid by 1
            valid += 1
            #prints out the format for valid is outputted
            print("{:16s}{:20s}valid".format(splitLine[0], splitLine[1]))
            
        #If the results of the scan was that it was an unreadable digit
        elif results[0] == "unreadable digit":
            
            #increments unreadable by 1
            unreadable += 1
            
            #prints out the original code and product, and that this was an unreadable digit without ending line
            print("{:16s}{:20s}unreadable digit: ".format(splitLine[0], splitLine[1]), end="")
            
            #a loop for every result from the unreadable digit
            for i in range(0,len(results[1])):
                
                #If this is the last item in the valid codes
                if i == len(results[1])-1:
                    #prints the result and ends the line
                    print(results[1][i])
                    
                else:
                    #prints the code and an " or " as the end
                    print(results[1][i], end=" or ")
        
        #If the results was that the scan was a swap
        elif results[0] == "possible swap":
            
            #Increments swaps by 1
            swaps += 1
            #prints out the original code and product and that it was a possible swap without ending line
            print("{:16s}{:20s}possible swap: ".format(splitLine[0], splitLine[1]), end="")
            #prints out possible codes as shown above
            for i in range(0,len(results[1])):
                
                if i == len(results[1])-1:
                    print(results[1][i])
                    
                else:
                    print(results[1][i], end=" or ")            
        #If there was no solution
        else:
            #increments the cant repair by 1
            cantRepair += 1
            #prints out the format for a cant repair code
            print("{:16s}{:20s}cannot repair".format(splitLine[0], splitLine[1])) 
    #prints out the number of codes for each group
    print("Codes in each group:\nValid: {}\nUnreadable digit: {}\nPossible swap: {}\nCannot repair: {}".format(valid,unreadable,swaps,cantRepair))
    #closes the files
    scanFile.close()
    
    #Prints our end of processing
    print("End of proccessing")
    
if __name__ == "__main__":
    main()
    
