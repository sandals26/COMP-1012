import numpy

def det(matrix):
    if len(matrix[0]) == len(matrix):
        if len(matrix[0]) == 2 and len (matrix) == 2:
            return det2(matrix)
        else:
            sum = 0
            for n in range(len(matrix)):
                subMatrix = numpy.delete(matrix, 0, axis=0)
                subMatrix = numpy.delete(subMatrix, n, axis=1)
                sum += ((-1)**(n))*(matrix[0][n]*det(subMatrix))
            return sum
    else:
        return "Not a square matrix"
def det2(matrix):
    det = matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    return det

def det3(matrix):
    matrix1 = matrix[1:3,1:3]
    matrix2 = matrix[1:3,0:3:2]
    matrix3 = matrix[1:3,0:2]
    det = matrix[0][0] * det2(matrix1) - matrix[0][1] * det2(matrix2) + matrix[0][2] * det2(matrix3)
    return det

def add(a,b):
    if len(a) == len(b) and len(a[0]) == len(b[0]):
        return a + b
    
def sub(a,b):
    if len(a) == len(b) and len(a[0]) == len(b[0]):
            return a - b
        
        
matrix = numpy.array([[1,2,1,3],[3,4,1,3],[0,0,1,3],[0,0,0,4]])
print(f"determinate of matrix {matrix} is {det3(matrix)}")

a = numpy.array([[1,2],[3,4]])
b = numpy.array([[5,6],[7,8]])

print(add(a,b))
print(sub(a,b))

print(det(matrix))