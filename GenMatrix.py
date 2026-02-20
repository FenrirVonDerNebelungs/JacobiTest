import math
import numpy as np

def gen1DEigenVector(N, k):
    first_el = math.sin((k*math.pi)/(N+1)) # 1*k*math.pi
    eigenVec = np.array([first_el])
    for j in range(2,(N+1)):
        cur_el = math.sin((j*k*math.pi)/(N+1))
        eigenVec = np.append(eigenVec, cur_el)
    return eigenVec

def gen1DEigenVecMatrix(N):
    ret_M = gen1DEigenVector(N,1)
    for k in range (2,(N+1)):
        eigenVec = gen1DEigenVector(N,k)
        ret_M = np.column_stack([ret_M,eigenVec])
    return ret_M

def gen1DinvEigenVecMatrix(N):
    eigenVec_M = gen1DEigenVecMatrix(N)
    inv_M = np.linalg.inv(eigenVec_M)
    return inv_M

def genLowerDiagMatrix(N):
    M = np.zeros((N,N))
    for row in range(1, N):
        col = row-1
        M[row][col]=1
    return M

def genUpperDiagMatrix(N):
    M=np.zeros((N,N))
    for row in range(0,(N-1)):
        col = row+1
        M[row][col]=1
    return M

def genJacIterMatrix(N):
    M_lo = genLowerDiagMatrix(N);
    M_up = genUpperDiagMatrix(N);
    return M_lo+M_up

def genLambdaArray(N):
    arr = np.zeros(N)
    #-2cos(\frac{\pi j}{N+1})
    frac_bot = N+1
    for k in range(1,N+1):
        frac_top = np.pi*k
        frac = frac_top/frac_bot
        eigen_val = 2.0*math.cos(frac)
        arr[k-1]=eigen_val
    return arr

def genLambdaMatrix(N):
    lambda_arr = genLambdaArray(N)
    M =np.zeros((N,N))
    for i in range(N):
        M[i][i]=lambda_arr[i]
    return M

def mulByPow(orig_M, mul_M, pow):
    new_M = orig_M
    for i in range((pow-1)):
        new_M = np.multiply(new_M,mul_M)
    return new_M