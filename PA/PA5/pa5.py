from Vec import Vec


"""-------------------- PROBLEM 1 --------------------"""
class Matrix:

    def __init__(self, rows):
        """
        initializes a Matrix with given rows
        :param rows: the list of rows that this Matrix object has
        """
        self.rows = rows
        self.cols = []
        self._construct_cols()
        return

    """
  INSERT MISSING SETTERS AND GETTERS HERE
  
  """
    #setters
    def set_row(self, i, new_row):
        m, n = self.dim()
        if i < 1 or i > m:
            raise IndexError
        if len(new_row) != n:
            raise ValueError("incompatiable row length")
        self.rows[i-1]= list(new_row)
        self._construct_cols()

    def set_col(self, j, new_col):
        if len(new_col) != len(self.cols[0]):
            raise ValueError("incompatiable column length")
        self.cols[j-1] = new_col

        self._construct_rows()
    def set_entry(self, i,j, val):
        m,n =self.dim()
        if not(1 <=i<=m) or not (1 <=j <=n):
            raise IndexError
        self.rows[i -1][j-1] =val
        self._construct_cols()

    #getters


    def get_row(self, i):
       # ##if not ( 1<= i <= len(self.rows)):
        #    #raise IndexError
        ##return self.rows[i-1]
        ##m= len(self.rows)
        #if not (1 <= i <len(self.rows)):
         #   raise IndexError
        #return self.rows[i-1]
        m = len(self.rows)
        if not (1 <= i<= m):
            raise IndexError
        return self.rows[i-1]

    def get_col(self,j):
        if not (1 <= j <= len(self.cols)):
            raise IndexError
        return self.cols[j-1]

    def get_entry(self, i, j):
        m,n = self.dim()
        if not (1<= i<=m) or not (1<=j <= n):
            raise IndexError
        return self.rows[i-1][j-1]

    def get_rows(self):
        return self.rows
    def get_columns(self):
        return self.cols

    def get_diag(self, k):
        m, n = self.dim()
        diag =[]
       # i, j = (0,k) if k >= 0 else (abs(k), 0)
        if k >= 0:
            r = 0
            c =k
        else:
            r = -k
            c = 0
        while 0 <= r <m and 0 <= c < n:
            diag.append(self.rows[r][c])
            r += 1
            c+= 1
        return diag





    def _construct_cols(self):
        """
        HELPER METHOD: Resets the columns according to the existing rows
        """
        self.cols = []
        if not self.rows:
            return
        numC =len(self.rows[0])
        for j in range(numC):
            C = [self.rows[i][j] for i in range(len(self.rows))]
            self.cols.append(C)
        return

    def _construct_rows(self):
        """
        HELPER METHOD: Resets the rows according to the existing columns
        """
        self.rows = []
        if not self.cols:
            return
        numRows = len(self.cols[0])
        for i in range(numRows):
            r = [self.cols[j][i] for j in range(len(self.cols))]
            self.rows.append(r)
        return


    def __add__(self, other):
        """
        overloads the + operator to support Matrix + Matrix
        :param other: the other Matrix object
        :raises: ValueError if the Matrix objects have mismatching dimensions
        :raises: TypeError if other is not of Matrix type
        :return: Matrix type; the Matrix object resulting from the Matrix + Matrix operation
        """
        if type(other) != Matrix:
            raise TypeError
        if self.dim() != other.dim():
            raise ValueError
        m, n = self.dim()
        resultRows = []
        for i in range(m):
            r = []
            for j in range(n):
                r.append(self.rows[i][j] + other.rows[i][j])
            resultRows.append(r)



        return Matrix(resultRows)

    def __sub__(self, other):
        """
        overloads the - operator to support Matrix - Matrix
        :param other:
        :raises: ValueError if the Matrix objects have mismatching dimensions
        :raises: TypeError if other is not of Matrix type
        :return: Matrix type; the Matrix object resulting from Matrix - Matrix operation
        """
        if type(other) != Matrix:
            raise TypeError
        if self.dim() != other.dim():
            raise ValueError
        m, n = self.dim()
        resultRows = []
        for i in range(m):
            r= []
            for j in range(n):
                r.append(self.rows[i][j] - other.rows[i][j])
            resultRows.append(r)

        return Matrix(resultRows)

    def __mul__(self, other):
        """
        overloads the * operator to support
            - Matrix * Matrix
            - Matrix * Vec
            - Matrix * float
            - Matrix * int
        :param other: the other Matrix object
        :raises: ValueError if the Matrix objects have mismatching dimensions
        :raises: TypeError if other is not of Matrix type
        :return: Matrix type; the Matrix object resulting from the Matrix + Matrix operation
        """
        if type(other) == float or type(other) == int:
             m, n = self.dim()
             resultRows = []
             for i in range (m):
                 row = [self.rows[i][j] * other for j in range(n)]
                 resultRows.append(row)
             return Matrix(resultRows)
        elif type(other) == Matrix:
            m1, n1 = self.dim()
            m2, n2 = other .dim()
            if n1 != m2:
                raise ValueError
            resultRows = []
            for i in range(m1):
                row = []
                for j in range(n2):
                    val = sum(self.rows[i][k] * other.cols[j][k] for k in range(n1))
                    row.append(val)
                resultRows.append(row)
            return Matrix(resultRows)
        elif type(other) == Vec:
            m, n = self.dim()
            if n != len(other.elements):
                raise ValueError
            resultElements = []
            for i in range(m):
                val =sum(self.rows[i][j] * other.elements[j] for j in range(n))
                resultElements.append(val)
            return Vec(resultElements)
        else:
            raise TypeError(f"Matrix * {type(other)} is not supported.")
        #return

    def __rmul__(self, other):
        """
        overloads the * operator to support
            - float * Matrix
            - int * Matrix
        :param other: the other Matrix object
        :raises: ValueError if the Matrix objects have mismatching dimensions
        :raises: TypeError if other is not of Matrix type
        :return: Matrix type; the Matrix object resulting from the Matrix + Matrix operation
        """
        if type(other) == float or type(other) == int:

            return self.__mul__(other)
        else:
            raise TypeError(f"{type(other)} * Matrix is not supported.")
        #return

    '''-------- ALL METHODS BELOW THIS LINE ARE FULLY IMPLEMENTED -------'''

    def dim(self):
        """
        gets the dimensions of the mxn matrix
        where m = number of rows, n = number of columns
        :return: tuple type; (m, n)
        """
        m = len(self.rows)
        n = len(self.cols)
        return (m, n)

    def __str__(self):
        """prints the rows and columns in matrix form """
        mat_str = ""
        for row in self.rows:
            mat_str += str(row) + "\n"
        return mat_str

    def __eq__(self, other):
        """
        overloads the == operator to return True if
        two Matrix objects have the same row space and column space
        """
        if type(other) != Matrix:
            return False
        this_rows = [round(x, 3) for x in self.rows]
        other_rows = [round(x, 3) for x in other.rows]
        this_cols = [round(x, 3) for x in self.cols]
        other_cols = [round(x, 3) for x in other.cols]

        return this_rows == other_rows and this_cols == other_cols

    def __req__(self, other):
        """
        overloads the == operator to return True if
        two Matrix objects have the same row space and column space
        """
        if type(other) != Matrix:
            return False
        this_rows = [round(x, 3) for x in self.rows]
        other_rows = [round(x, 3) for x in other.rows]
        this_cols = [round(x, 3) for x in self.cols]
        other_cols = [round(x, 3) for x in other.cols]

        return this_rows == other_rows and this_cols == other_cols


"""-------------------- PROBLEM 2 --------------------"""

import math
def rotate_2Dvec(v: Vec, tau: float):
    """
    computes the 2D-vector that results from rotating the given vector
    by the given number of radians
    :param v: Vec type; the vector to rotate
    :param tau: float type; the radians to rotate by
    :return: Vec type; the rotated vector
    """
    rmatrix = Matrix([[math.cos(tau), -math.sin(tau)], [math.sin(tau), math.cos(tau)]])
    return rmatrix * v
