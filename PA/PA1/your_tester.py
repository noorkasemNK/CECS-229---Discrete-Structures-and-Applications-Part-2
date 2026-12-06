from pa1 import equiv_to
from pa1 import b_rep
from pa1 import binary_add
from pa1 import binary_mul


def test():
    print("Testing Problem 1...",equiv_to(3, 5, 1, 15))
    #equiv_to(3, 5, 1, 15)

    print("Testing Problem 2...", b_rep(10,2))
    #b_rep(10,2)

    print("Testing Problem 3...", binary_add('101011', '11011'))
    #binary_add('101011', '11011')

    print("Testing Problem 4...", binary_mul('101011', '11011'))
    #binary_mul('101011', '11011')

    return
