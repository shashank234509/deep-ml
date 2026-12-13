import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    try :
        T=np.array(T,dtype=float)
        S=np.array(S,dtype=float)
        A=np.array(A,dtype=float)
        t_inv=np.linalg.inv(T)
        np.linalg.inv(S)

        transform_matrix=t_inv@A@S 
        return transform_matrix.tolist()
    except:
        return -1
    