import math
import numpy as np

def gen1DEigenVector(N, k):
    first_el = math.sin((1*k*math.pi)/(N+1))
    eigenVec = np.array([first_el])
    for j in range(2,(N+1)):
        cur_el = math.sin((j*k*math.pi)/(N+1))
        eigenVec = np.append(eigenVec, cur_el)
    return eigenVec

def gen1DEigenVecMatrix(N):
    ret_M = gen1DEigenVector(N,1)
    for k in range (2,(N+1)):
        eigenVec = gen1DEigenVector(N,k)
        ret_M = np.vstack([ret_M,eigenVec])
    return ret_M

def gen1DinvEigenVecMatrix(N):
    eigenVec_M = gen1DEigenVecMatrix(N)
    inv_M = np.linalg.inv(eigenVec_M)
    return inv_M

N = input("Size of Matrix? ")
if(N<2):
    N=2
M_eigen = gen1DEigenVecMatrix(N)
print("Matrix of eigenvectors is: ", M_eigen)
M_eigen_inv = gen1DinvEigenVecMatrix(N)
print("Inv matrix is: ", M_eigen_inv)
I_test = np.dot(M_eigen,M_eigen_inv)
print(" this should be I: ", I_test)
