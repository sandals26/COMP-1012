import numpy
numpy.random.seed(1012)
DATASIZE = 1000
MAX_VALUE = 100
data = numpy.random.randint(0, MAX_VALUE, size=DATASIZE)


def selectionSortOnce(arr, loopCount):
    for i in range(len(arr)-loopCount):
        if arr[i] > arr[len(arr)-1-loopCount]:
            temp = arr[i]
            arr[i] = arr[len(arr)-1-loopCount]
            arr[len(arr)-1-loopCount] = temp

def selectionSortMore(arr):
    count = 0
    for i in range(len(arr)):
        selectionSortOnce(arr, i)
        count += 1
    return count
    
def main():
    numLoops = selectionSortMore(data)
    print(f"{data} \n done in {numLoops} loops")
    
if __name__ == "__main__":
    main()