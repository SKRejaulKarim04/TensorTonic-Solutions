import numpy as np

def matrix_transpose(A):
    return np.array([ [row[i] for row in A] for i in range(len(A[0]))])
    #return np.array(A).T
    pass
