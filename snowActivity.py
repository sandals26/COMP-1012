import numpy
with open("snowDepth.txt") as myFile:
    line = myFile.readline().strip().split(" ")
    line[0] = int(line[0])
    line[1] = int(line[1])
    allSnow = numpy.zeros(tuple(line))
    for row in range(len(allSnow)):
        for column in range(len(allSnow[row])):
            someLine = myFile.readline()
            allSnow[row][column] = someLine
print(allSnow)
allSnow = allSnow*10
sum = 0
for row in allSnow:
    for item in row:
        sum += item
print(sum)