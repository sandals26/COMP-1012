"""KarpenkoNickA3Q3
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A3 Question 3
AUTHOR Nick Karpenko
VERSION 2026-Nov-20
PURPOSE: To calculate the positions of a projectile being shot straight up and if it ever reaches a target heigh
and from what times it does and for how long
"""

import numpy as np

GRAVITY = 9.81


def getPositiveInteger(prompt):
    """Gets a number from an input and verifies that its an integer thats positive
    
    Input:
        prompt: string, the prompt that is printed into the console for the input
    Output:
        int, the user input        
    """
    usrInput = input(prompt)
    
    while not usrInput.isnumeric():
        print("Please enter a posisitive whole number")
        usrInput = input(prompt)
        
    return int(usrInput)

def heightProfile(launch, items):
    """Gets the height of the ball at different times
    
    Input:
        launch: int, the initial launch speed of the ball
        items: float array, the different times at which the heights will be calculated at
    Output:
        float array, the positions of the ball at the times in items     
    """
    #uses equation dx = (ut) + (1/2)(at^^2)
    allPositions = (launch * items) - (GRAVITY * items * items) / 2
    return allPositions

def timesAbove(heights, times, target):
    """Finds the times at which the ball is above a desired height
    
    Input:
        heights: float array, all the heights of the ball
        times: float array, the times of the ball, corresponds to heights array
        target: float, the desired height of the ball
    Output:
        float array, the times at which the ball is above the target height   
    """
    targetTimes = times[heights >= target]
    return targetTimes

def main():
    """Runs the program, gets the desired height, launch speed and prints corresponding info
    
    Input:
        heights: float array, all the heights of the ball
        times: float array, the times of the ball, corresponds to heights array
        target: float, the desired height of the ball
    Output:
        float array, the times at which the ball is above the target height   
    """
    launchSpeed = getPositiveInteger("Enter the launch spped (m/s): ")
    targetHeight = getPositiveInteger("Enter the target height (m): ")
    #dx = ut + 1/2 at^^2, dx = 0, ut + (1/2)at^2 = 0, ut - gt^2 = 0, t(u - gt(1/2)) = 0,gt(1/2) = u, t = 2u/g 
    totalTime = 2 * launchSpeed / GRAVITY
    spacedTimes = np.linspace(0, totalTime, num=1001)
    allHeights = heightProfile(launchSpeed, spacedTimes)
    allTargetTimes = timesAbove(allHeights, spacedTimes, targetHeight)
    
    print("Ball launched straight up in the air at {} m/s".format(launchSpeed))
    print("Time in the air: {:.2f}".format(totalTime))
    print("Maximum height: {:.2f}".format(allHeights.max()))
    
    #Because timesAbove() returns an empty array if ball doesn't reach the target height, if the arrays length is
    # greater than 0 it's not empty and thus there is times when the ball is above target
    if len(allTargetTimes) > 0:
        print("Above {}m from {:.2f}s to {:.2f}s ({:.2f}s in total)".format(targetHeight, allTargetTimes[0], allTargetTimes[-1], allTargetTimes[-1] - allTargetTimes[0]))
    else:
        
        print("The ball never reached {}m".format(targetHeight))
    
    print("Program terminated normally")

if __name__ == "__main__":
    main()