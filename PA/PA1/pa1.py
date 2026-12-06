""" ---------------- PROBLEM 1 ----------------"""

import math
def equiv_to(a, m, low, high):



    k_low = math.ceil((low - a) / m)
    k_high = math.floor((high - a) / m)
    k_vals = list(range(k_low, k_high + 1))
    x_vals = [m * k + a for k in k_vals]
    return x_vals


""" ---------------- PROBLEM 2 ----------------"""


def b_rep(n, b):
    if b < 2 or b > 36:
        raise ValueError("b_rep(n, b) does not support values b < 2 or b > 36.")

    digits = []
    q = n
    while q != 0:
        digit = q % b
        if b == 16 and digit > 9:
            hex_dict = {10: 'A', 11: 'B', 12: 'C', 13: 'D', 14: 'E', 15: 'F'}
            digit = hex_dict[digit]
        digits.append(digit)
        q = q // b


    digits.reverse()

    return ''.join(str(d) for d in digits)


""" ---------------- PROBLEM 3 ----------------"""


def binary_add(a, b):

    a = a.replace(' ', '')
    b = b.replace(' ', '')


    if len(a) < len(b):
        diff = len(b) - len(a)
        a = "0" * diff + a
    elif len(a) > len(b):
        diff = len(a) - len(b)
        b = "0" * diff + b


    result = ""
    carry = 0
    for i in reversed(range(len(a))):
        a_i = int(a[i])
        b_i = int(b[i])


        sum_total = a_i + b_i + carry

        result += str(sum_total % 2)

        carry = sum_total // 2

    if carry == 1:
        result += "1"


    return result[::-1]


""" ---------------- PROBLEM 4 ----------------"""


def binary_mul(a, b):

    a = a.replace(' ', '')
    b = b.replace(' ', '')


    if a == '0' or b == '0':
        return '0'


    partial_products = []
    i = 0
    for bit in reversed(a):
        if bit == '1':
            partial_products.append(b + '0' * i)
        i += 1


    if not partial_products:
        return '0'

    result = '0'
    while len(partial_products) > 0:
        result = binary_add(result, partial_products[0])
        del partial_products[0]
    return result