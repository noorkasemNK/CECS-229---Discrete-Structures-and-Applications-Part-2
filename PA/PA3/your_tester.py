from pa3 import affine_encrypt, affine_decrypt, rsa_encrypt, rsa_decrypt

def test():
    print("\nTesting Problem 1... affine_encrypt")
    print("-"  * 35)

    outcome1 = affine_encrypt("MATH", 1, 3)
    print(f"affine_encrypt: 'MATH', 1,3 = {outcome1}")
    print(f"Expected: PDWK ")



    print("\nTesting Problem 2...")
    print("-" * 35)
    outcome2 = affine_decrypt("PDWK", 1, 3)
    print(f"affine_decrypt: 'PDWK',1,3 = {outcome2}")
    print(f"Expected: MATH")


    print("\nTesting Problem 3...")
    print("-" * 35)
    outcome3 = rsa_encrypt("BLUE", 2537, 13)
    print(f"RSA_encrypt: 'BLUE', 2537,13 = {outcome3}")
    print(f"Expected:16480245")

    print("\nTesting Problem 4...")
    print("-" * 35)
    outcome4 = rsa_decrypt("16480245", 43, 59, 13)
    print(f"RSA_decrypt:'16480245', 43 * 59 = 2537, 11 = {outcome4}")
    print(f"Expected: BLUE")

    print("\n\nAll test finished!!!!!")
    return




test()



