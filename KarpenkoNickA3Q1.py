"""KarpenkoNickA3Q1
COMP 1012 SECTION A01
INSTRUCTOR Saulo Santos
ASSIGNMENT: A3 Question 1
AUTHOR Nick Karpenko
VERSION 2026-Nov-20
PURPOSE: To find data regarding a Galton Board and output said data in the form of count of balls per bin, 
percentage of balls in bin compared to total balls, and a histogram of said data
"""

import numpy as np
import math

SEED = 1012
NUM_ROWS = 12
NUM_BALLS = 10000
DISTANCE = 2

def dropBall(numRows):
    """Simulates what bin a ball being dropped into the machines and what bin would it land in
    
    Input:
        numRows: int, the number of rows pins in the machine
    Output:
        int, the bin in which the ball got dropped in, starting from 0
    """ 
    
    #bounces from 0 or 1 depending on left or right
    ballBounces = np.random.randint(0, 2, size=numRows, dtype=int)
    ballBin = sum(ballBounces)
    return ballBin

def runBoard(numBalls, numRows):
    """Simulates the galton board for a number of balls and how many rows of pegs in the galton board
    
    Input:
        numBalls: int, the number of balls to simulate for the board
        numRows: int, the number of rows pins in the machine
    Output:
        int array, the array of all bins and the number of balls in the bins
    """
    
    #there is always 1 more bin than rows thus we increment length by 1
    counts = np.zeros(numRows + 1, dtype=int) 
    
    for i in range(numBalls):
        ballBin = dropBall(numRows)
        counts[ballBin] += 1
    return counts

def countNearCentre(counts, distance):
    """Counts the amount of balls that are in the center and a certain distance away, assumes there is an odd 
    number of bins
    
    Input:
        counts: int array, the number of balls in the bins 
        distance: int, how far the balls will be counted
    Output:
        int, number of balls in the bins in center and the balls in the bins beside it from the distance
            specified
    """
    
    totalBalls = 0
    middle = int(len(counts) / 2 - 0.5)
    totalBalls = sum(counts[middle - distance: middle + distance + 1])
    return totalBalls

def printHistogram(counts):
    """Prints the data gathered from the number of balls in all bins in a histogram format
    
    Input:
        counts: int array, the number of balls in the bins 
    Output:
        
    """
    
    percentages = counts / sum(counts)
    
    #Num stars formula (current num*50/max num)
    barLength = counts * 50 / counts.max()
    print("Bin Balls Percent")
    for i in range(len(counts)):
        print("{} {} {:.2f}% ".format(i, counts[i], percentages[i]) + "*" * math.floor(barLength[i]))
        
def main():
    """Runs the galton board simulation and prints necesssary data
    
    Input:
        
    Output:
        
    """    
    print("Bean machine: {} balls, {} rows of pegs".format(NUM_BALLS, NUM_ROWS))
    counts = runBoard(NUM_BALLS, NUM_ROWS)
    printHistogram(counts)
    print("Total balls: {}".format(sum(counts)))
    ballsInDistance = countNearCentre(counts, DISTANCE)
    print("Balls within {} bins of centre: {} ({}%)".format(DISTANCE, ballsInDistance, ballsInDistance / sum(counts)))
    print("Program terminated normally")
            
if __name__ == "__main__":
    main()
