import numpy
numpy.random.seed(1012)
DATASIZE = 1000
MAX_VALUE = 100
data = numpy.random.randint(0, MAX_VALUE, size=DATASIZE)


def bubbleSortOnce(arr, loopCount):
    isSorted = False
    for i in range(len(arr)-loopCount):
        sortingNum = arr[i]
        if i < len(arr)-1:
            if sortingNum > arr[i+1]:
                isSorted = True
                arr[i] = arr[i+1]
                arr[i+1] = sortingNum    
    return isSorted

def bubbleSortMore(arr):
    shouldLoop = True
    i = 0
    while shouldLoop:
        shouldLoop = bubbleSortOnce(arr,i)
        i += 1
        if i >= len(arr)-1:
            shouldLoop = False
    return i 
    
def main():
    numLoops = bubbleSortMore(data)
    print(f"{data} \n done in {numLoops} loops")
    
if __name__ == "__main__":
    main()