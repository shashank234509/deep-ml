import math
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a,b=matrix[0]
    c,d=matrix[1]

    trace=a+d
    determinant=a*d-b*c 

    discr=trace**2-4*determinant
    eigen1=(trace+math.sqrt(discr))/(2*1)
    eigen2=(trace-math.sqrt(discr))/(2*1)
    eigenvalues=sorted([eigen1,eigen2],reverse=True)
    return eigenvalues