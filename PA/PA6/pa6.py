import copy
from structures import Matrix, Vec
""" ----------------- PROBLEM 1 ----------------- """


def norm(v : Vec, p: int):
    """
    returns the p-norm of Vec v
    :param v: Vec type; the Vec object for which the norm will be applied
    :param p: int type; the integer determining the norm to be calculated
    :returns: float type; the norm as a float
    """
    return sum(abs(x) **p for x in v.elements)**(1/p)


""" ----------------- PROBLEM 2 ----------------- """


def _ref(A : Matrix):
    """
    returns the Row Echelon Form of the Matrix A
    :param A: Matrix type; the matrix A for which to perform Row-Echelon Form
    :returns: Matrix type; distinct Matrix object that is the
              Row-Echelon Form of A
    """
    B = Matrix(copy.deepcopy(A.rows))
    m, n = B.dim()
    k = 1  # initializing the row-index of where to begin searching for the pivot
    for j in range(1, n + 1):
        
        p = _pivot_idx(k, j, B) # gets the index of the pivot at column j
        
        if p is None:
            continue
          
        if p != k: # we must swap row k with row p
            B.set_row(k, B.get_row(p))
            B.set_row(p, B.get_row(k))
  
        pivot = B.get_entry(k, j)
        new_row = Vec(B.get_row(k))/pivot
      
        B.set_row(k, new_row)
  
        # reducing the rows below row k by a scalar multiple of row k
        for i in range(k + 1, m + 1): 
            scalar = B.get_entry(i, j)
          
            reduced_row = Vec(B.get_row(i)) - scalar * Vec(B.get_row(k))
          
            B.set_row(i, reduced_row)
        k += 1
    return B


""" ----------------- PROBLEM 3 ----------------- """


def rank(A : Matrix):
    """
    returns the rank of the given Matrix object
    as an integer
    """
    ref_matrix = _ref(A)
    count = 0
    for row in ref_matrix.get_rows():
        if any(abs(x) > 1e-6 for x in row):
            count += 1
        return count


""" ----------------- PROBLEM 4 ----------------- """


def gauss_solve(A : Matrix, b : Vec):
    """
    returns the Row Echelon Form of the Matrix A
    :param A: Matrix type
    :returns: Matrix type; distinct Matrix object that is the
              Row-Echelon Form of A
    """
    new_cols = copy.deepcopy(A.cols)
    new_cols.append(b.elements)
  
    Ag = Matrix(new_cols).transpose()
    Arank = rank(A)
    Agrank = rank(Ag)
    m, n = A.dim()
    if Arank != Agrank:
        return None
    elif Arank < n:
        return n - Arank
    else:
        ref_ag = _ref(Ag)
        x = [0] * n
        for i in range(n,0,-1):
            row = ref_ag.get_row(i)
            x[i-1] = row[-1]
            for j in range(i, n):
                x[i-1] -=  row[j] * x[j]
        return Vec(x)


""" ----------------- PROBLEM 5 ----------------- """


def gram_schmidt(S : set):
    """
    returns the solution to the system Ax = b
    :param A: Matrix type; the matrix of coefficients in the system of equations
    :param b: Vec type; the vector of constants in the system of equations
    :returns:
              - None type if the system does not have a solution
              - int type; if the system has infinitely-many solutions, the number of free
                          variables is returned
              - Vec type; the vector solution of the system if it has a unique solution
    """
    S_list = list(S)
    u = []
    for i, vec in enumerate(S_list):
        w= Vec(vec.elements[:])
        for j in range(i):
            proj_coef = (vec * u[j] / (u[j] *u[j]))
            w = w - proj_coef * u[j]
            w_norm  =abs(w)
            if w_norm > 1e-10:
                u.append(w / w_norm)
    return set(u)



""" ----------------- HELPER METHOD ----------------- """

def _pivot_idx(i: int, j: int, A: Matrix):
    """
    finds the row index >= i of the first non-zero entry
    in column j of the given Matrix.  If no non-zero entry
    exists in column j at or after row i, then None is returned.
    :param i: int type; the row index of where to begin search
    :param j: int type; the column index of where to begin search
    :param A: Matrix type; the matrix of interest
    :return: int type or None type; if int, the row index of the
             first non-zero entry in column j.
    """
    column = A.get_col(j)
    for k in range(i - 1, len(column)):
        if abs(column[k]) > 1E-6:
            return k + 1
        else:
            A.set_entry(k, j, 0)
    return None