from pa31 import affine_encrypt, affine_decrypt, rsa_encrypt, rsa_decrypt


def test():
    print("Testing Problem 1: affine_encrypt...")
    print("-" * 50)

    # Test case 1: Simple encryption with a=1, b=3 (Caesar cipher with shift 3)
    result1 = affine_encrypt("HELLO", 1, 3)
    print(f"affine_encrypt('HELLO', 1, 3) = {result1}")
    print(f"Expected: KHOOR")

    # Test case 2: More complex key
    result2 = affine_encrypt("ATTACK", 5, 8)
    print(f"affine_encrypt('ATTACK', 5, 8) = {result2}")

    # Test case 3: With spaces (should be ignored)
    result3 = affine_encrypt("HELLO WORLD", 7, 10)
    print(f"affine_encrypt('HELLO WORLD', 7, 10) = {result3}")

    # Test case 4: Single letter
    result4 = affine_encrypt("A", 5, 8)
    print(f"affine_encrypt('A', 5, 8) = {result4}")
    print(f"Expected: I (since (5*0 + 8) mod 26 = 8 = I)")
    print()

    print("Testing Problem 2: affine_decrypt...")
    print("-" * 50)

    # Test case 1: Decrypt the result from encrypt test 1
    result5 = affine_decrypt("KHOOR", 1, 3)
    print(f"affine_decrypt('KHOOR', 1, 3) = {result5}")
    print(f"Expected: HELLO")

    # Test case 2: Decrypt with key (5, 8)
    result6 = affine_decrypt("I", 5, 8)
    print(f"affine_decrypt('I', 5, 8) = {result6}")
    print(f"Expected: A")

    # Test case 3: Round-trip test
    original = "CRYPTOGRAPHY"
    encrypted = affine_encrypt(original, 7, 3)
    decrypted = affine_decrypt(encrypted, 7, 3)
    print(f"Round-trip test: '{original}' -> '{encrypted}' -> '{decrypted}'")
    print(f"Match: {original == decrypted}")
    print()

    print("Testing Problem 3: rsa_encrypt...")
    print("-" * 50)

    # Test case 1: Given example
    result7 = rsa_encrypt("REPEAT", 2537, 13)
    print(f"rsa_encrypt('REPEAT', 2537, 13) = {result7}")
    print(f"Expected: 194319342299")

    # Test case 2: Short message
    result8 = rsa_encrypt("HI", 2537, 13)
    print(f"rsa_encrypt('HI', 2537, 13) = {result8}")

    # Test case 3: Single letter
    result9 = rsa_encrypt("A", 2537, 13)
    print(f"rsa_encrypt('A', 2537, 13) = {result9}")

    # Test case 4: Message with spaces
    result10 = rsa_encrypt("HELLO WORLD", 2537, 13)
    print(f"rsa_encrypt('HELLO WORLD', 2537, 13) = {result10}")
    print()

    print("Testing Problem 4: rsa_decrypt...")
    print("-" * 50)

    # Test case 1: Decrypt the given example
    # Note: p=43, q=59, so n=2537
    result11 = rsa_decrypt("194319342299", 43, 59, 13)
    print(f"rsa_decrypt('194319342299', 43, 59, 13) = {result11}")
    print(f"Expected: REPEAT (possibly with padding X's)")

    # Test case 2: Round-trip test with RSA
    original_rsa = "SECURITY"
    encrypted_rsa = rsa_encrypt(original_rsa, 2537, 13)
    decrypted_rsa = rsa_decrypt(encrypted_rsa, 43, 59, 13)
    print(f"Round-trip test: '{original_rsa}' -> '{encrypted_rsa}' -> '{decrypted_rsa}'")
    print(f"Match (ignoring padding): {decrypted_rsa.startswith(original_rsa)}")

    # Test case 3: Another round-trip with different message
    original_rsa2 = "CODE"
    encrypted_rsa2 = rsa_encrypt(original_rsa2, 2537, 13)
    decrypted_rsa2 = rsa_decrypt(encrypted_rsa2, 43, 59, 13)
    print(f"Round-trip test: '{original_rsa2}' -> '{encrypted_rsa2}' -> '{decrypted_rsa2}'")
    print(f"Match (ignoring padding): {decrypted_rsa2.startswith(original_rsa2)}")

    # Test case 4: Decrypt the "HI" encryption
    decrypted_hi = rsa_decrypt(result8, 43, 59, 13)
    print(f"Decrypt 'HI' result: {decrypted_hi}")
    print()

    print("=" * 50)
    print("All tests completed!")
    print("=" * 50)

    return


# Run the tests
if __name__ == "__main__":
    test()