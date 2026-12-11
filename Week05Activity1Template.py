
allStudents = []  #the list of students

print("Let's build a database of students!")

continueInput = True #enter the loop for the first student

while continueInput:
    #TODO: ask for information for one student
    
    
    #TODO: add the student to the list
   
    
    #decide whether to add another student
    keepGoing = '?' #make sure loop is entered
    while keepGoing != "y" and keepGoing != "n": #keep asking until y or n is entered
        keepGoing = input( "Would you like to enter another student? (Enter y or n): ")
        
    if keepGoing == "n":
        continueInput = False  #stop the loop
    #else must be "y" and we want continue to stay True - no action needed
        
#TODO: print the student names, one per line

    
print("Program terminated normally.")
    
    
