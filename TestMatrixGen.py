import GenMatrix as gm
import PrintOut as po
import numpy as np

def test():
    N_str = input("Size of Matrix? ")
    N=int(N_str)
    if(N<2):
        N=2
    M_eigen = gm.gen1DEigenVecMatrix(N)
    print("\nMatrix of eigenvectors is: ")#, M_eigen)
    po.pr(M_eigen)
    M_eigen_inv = gm.gen1DinvEigenVecMatrix(N)
    print("\nInv matrix is: ")
    po.pr(M_eigen_inv)
    I_test = np.dot(M_eigen,M_eigen_inv)
    print("\nthis should be I: ")
    po.pr(I_test)
    print("\n a lower diagonal matrix: ")
    lo_jak = gm.genLowerDiagMatrix(N)
    po.pr(lo_jak)
    print("\n an upper diagonal matrix: ")
    hi_jak = gm.genUpperDiagMatrix(N)
    po.pr(hi_jak)
    print("\n the jacobi iteration matrix is: ")
    jak = gm.genJacIterMatrix(N)
    po.pr(jak)
    print("\n the eigenvalue diagonal matrix is: ")
    lambda_M = gm.genLambdaMatrix(N)
    po.pr(lambda_M)
    print("\n the diagonalized jacobi matrix in eigen vector basis is: ")
    mat_diag = np.dot(jak,M_eigen)
    mat_diag = np.dot(M_eigen_inv,mat_diag)
    po.pr(mat_diag)
    print("\n multiplied by itself once: ")
    lambda_pow2 = gm.mulByPow(lambda_M, lambda_M,2)
    po.pr(lambda_pow2)