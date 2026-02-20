import GenMatrix as gm1
import numpy as np

def gen2DEigenVector(N,k1,k2): #N is 1D N
    N_full = N*N
    eigenVec = np.zeros(N_full)
    eigenVec1 = gm1.gen1DEigenVector(N,k1)
    eigenVec2 = gm1.gen1DEigenVector(N,k2)
    for j in range(N):
        lambda2 = eigenVec2[j]
        for i in range(N):
            lambda1 = eigenVec1[i]
            index_2d = j*N + i
            eigenVec[index_2d]=lambda1*lambda2
    return eigenVec

def gen2DEigenVecMatrix(N): #N is 1D N
    ret_M = gen2DEigenVector(N)
    return ret_M