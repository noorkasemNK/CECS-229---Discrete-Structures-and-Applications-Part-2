""" ----------------- PROBLEM 1 ----------------- """
import math

def primes(a, b):

  if a < 1 or b < a:  # handling invalid range
    raise ValueError("Invalid range given")

  if a == 1:  # handling starting point a = 1
    a = 2  # this ensures 1 is not listed as a prime


  stop = int(b**.5) +1


  P = set(range(a, b + 1))

  for x in range(2, stop):


    multiples_x = set([k * x for k in range(2, b // x + 1)])

    P -= multiples_x

  return P


""" ----------------- PROBLEM 2 ----------------- """


def bezout_coeffs(a, b):

  if a < 0 or b < 0:
    raise ValueError(
      f"bezout_coeffs(a, b) does not support negative arguments.")
  s0 = 1
  t0 = 0
  s1 = -1 * (b // a)
  t1 = 1

  temp = b
  bk = a
  ak = temp % a

  while ak != 0:
    temp_s = s1
    temp_t = t1


    s1 = s0 -s1 * (bk //ak)


    t1 = t0 - t1 * (bk // ak)
    s0 = temp_s
    t0 = temp_t
    temp = bk


    bk = ak
    ak = temp % ak


  return {a: s0,  b: t0}


""" ----------------- PROBLEM 3 ----------------- """


def gcd(a, b):

  A = abs(a)
  B = abs(b)
  if A == B:
    return A
  bez = bezout_coeffs(A, B)
  return  A * bez[A] + B * bez[B]


""" ----------------- PROBLEM 4 ----------------- """


def mod_inv(a, m):

  if m < 0:
    raise ValueError(f"mod_inv(a, m) does not support negative modulo m = {m}")
  g = gcd(a, m)
  if g != 1:
    raise ValueError(
      f"mod_inv(a, m) does not support integers that are not relatively prime.\nGCD of {a} and {m} is {g}."
    )
  A = a
  while A < 0:

    A += m

  bez = bezout_coeffs(A,m)

  inverse = bez[A]

  while inverse < 0:

    inverse += m

  return inverse


""" ----------------- PROBLEM 5 ----------------- """


def solve_mod_equiv(a, b, m, low, high):

  if high < low:
    raise ValueError(
      f"solve_mod_equiv() does not support the upper bound {high} less than the lower bound {low}"
    )
  if m < 0:
    raise ValueError(
      f"solve_mod_equiv() does not support negative modulo m = {m}")
  a_inv = mod_inv(a, m)

  k_low = math.ceil((low-a_inv * b)/ m)

  k_high = math.floor((high-a_inv * b) / m)

  x =  [a_inv * b + k * m for k in range (k_low, k_high + 1)]
  return set(x)
