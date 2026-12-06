""" ---------------- PROBLEM 1 ----------------"""


def equiv_to(a, m, low, high):
    # We need to find all integers x in [low, high] such that x ≡ a (mod m)
    # This means x - a = m * k for some integer k
    # So x = mk + a
    # We need: low ≤ mk + a ≤ high
    # Solving for k: (low - a)/m ≤ k ≤ (high - a)/m

    import math
    k_low = math.ceil((low - a) / m)  # ceiling to get smallest valid k
    k_high = math.floor((high - a) / m)  # floor to get largest valid k
    k_vals = list(range(k_low, k_high + 1))
    x_vals = [m * k + a for k in k_vals]  # compute x = mk + a for each k
    return x_vals


""" ---------------- PROBLEM 2 ----------------"""


def b_rep(n, b):
    if b < 2 or b > 36:
        raise ValueError("b_rep(n, b) does not support values b < 2 or b > 36.")

    digits = []  # stores the digits of the b-representation of n
    q = n
    while q != 0:
        digit = q % b  # remainder of q divided by b
        if b == 16 and digit > 9:
            hex_dict = {10: 'A', 11: 'B', 12: 'C', 13: 'D', 14: 'E', 15: 'F'}
            digit = hex_dict[digit]  # convert to hex letter
        digits.append(digit)
        q = q // b  # integer division by b

    # Reverse the digits since we built them backwards
    digits.reverse()
    # Convert to string, handling both numeric and character digits
    return ''.join(str(d) for d in digits)


""" ---------------- PROBLEM 3 ----------------"""


def binary_add(a, b):
    # removing all whitespace from the strings
    a = a.replace(' ', '')
    b = b.replace(' ', '')

    # padding the strings with 0's so they are the same length
    if len(a) < len(b):
        diff = len(b) - len(a)
        a = "0" * diff + a
    elif len(a) > len(b):
        diff = len(a) - len(b)
        b = "0" * diff + b

    # addition algorithm
    result = ""
    carry = 0
    for i in reversed(range(len(a))):
        a_i = int(a[i])
        b_i = int(b[i])

        # Binary addition: sum = a_i + b_i + carry
        total = a_i + b_i + carry
        result = str(total % 2) + result  # prepend the bit (0 or 1)
        carry = total // 2  # carry is 1 if total >= 2, else 0

    if carry == 1:
        result = "1" + result  # prepend the final carry
    return result


""" ---------------- PROBLEM 4 ----------------"""


def binary_mul(a, b):
    # removing all whitespace from the strings
    a = a.replace(' ', '')
    b = b.replace(' ', '')

    # multiplication algorithm
    partial_products = []
    i = 0  # index of the current bit of string 'a' beginning at 0, right-to-left
    for bit in reversed(a):
        if bit == '1':
            # Shift b left by i positions (append i zeros)
            partial_products.append(b + '0' * i)
        i += 1

    result = '0'
    while len(partial_products) > 0:
        result = binary_add(result, partial_products[0])
        del partial_products[0]
    return result