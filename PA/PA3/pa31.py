""" ----------------- PROBLEM 1 ----------------- """

from util import digits2letters, letters2digits, blocksize
from pa2 import mod_inv, gcd


def affine_encrypt(text, a, b):
    """
    encrypts the plaintext 'text', using an affine transformation key (a, b)
    :param text: str type; plaintext as a string of letters
    :param a: int type; integer satisfying gcd(a, 26) = 1
    :param b: int type; shift value
    :raise: ValueError if gcd(a, 26) is not 1.
    :return: str type; the encrypted message as string of uppercase letters
    """

    if gcd(a, 26) != 1:
        raise ValueError("The GCD(a,26) must be 1 for the affine cipher to work")

    cipher = ""
    for letter in text:
        if letter.isalpha():
            num = int(letters2digits(letter))

            encryptedNum = (a * num + b) % 26

            cipherDigits = str(encryptedNum)

            if len(cipherDigits) == 1:
                cipherDigits = '0' + cipherDigits

            cipher += digits2letters(cipherDigits)

    return cipher


""" ----------------- PROBLEM 2 ----------------- """


def affine_decrypt(ciphertext, a, b):
    """
    decrypts the given cipher, assuming it was encrypted using an affine transformation key (a, b)
    :param ciphertext: str type; a string of digits
    :param a: int type; integer satisfying gcd(a, 26) = 1.
    :param b: int type; shift value
    :return: str type; the decrypted message as a string of uppercase letters
    """

    a_inv = mod_inv(a, 26)

    text = ""
    for letter in ciphertext:
        if letter.isalpha():
            letter = letter.upper()

            num = ord(letter) - 65

            decrypted_num = (a_inv * (num - b)) % 26
            letter_digits = str(decrypted_num)
            if len(letter_digits) == 1:
                letter_digits = "0" + letter_digits

            text += digits2letters(letter_digits)
    return text


""" ----------------- PROBLEM 3 ----------------- """


def rsa_encrypt(plaintext, n, e):
    """
    encrypts plaintext using RSA and the key (n, e)
    :param plaintext: str type; plaintext as a string of letters
    :param n: int type; positive integer that is the modulo in the RSA key
    :param e: - int type; positive integer that is the exponent in the RSA key
    :return: str type; the encrypted message as a string of digits
    """

    text = plaintext.replace(' ', '')  # removing whitespace

    # the two-digit integers that correspond to the letters of 'text'
    digits = letters2digits(text)

    l = blocksize(n)

    # so that it can be broken up into blocks of length l
    while len(digits) % l != 0:
        digits += "23"

    # creating a list of RSA blocks
    blocks = [digits[i:i + l] for i in range(0, len(digits), l)]

    cipher = ""
    for b in blocks:
        # the encryption of block 'b' as a string
        encrypted_block = str(pow(int(b), e, n))

        if len(encrypted_block) < l:
            # than the block size l, prepend the block with enough
            # 0's so that the numeric value of the block
            # remains the same, but the new block size is l,
            # e.g. if l = 4 and encrypted block is '451' then prepend
            # one 0 to obtain '0451'
            encrypted_block = encrypted_block.zfill(l)

        cipher += encrypted_block
    return cipher


""" ----------------- PROBLEM 4 ----------------- """


def rsa_decrypt(cipher, p, q, e):
    """
    decrypts the cipher, which was encrypted using RSA and the key (p * q, e)
    :param cipher: str type; ciphertext as a string of digits
    :param p: int type; prime number used as part of the key n = p * q to encrypt the ciphertext
    :param q: int type; prime number used as part of the key n = p * q to encrypt the ciphertext
    :param e: int type; integer satisfying gcd((p-1)*(q-1), e) = 1
    :return: str type; the decrypted message as a string of letters
    """

    n = p * q
    ciphertext = cipher.replace(' ', '')

    # each RSA block
    l = blocksize(n)

    # into blocks of equal length 'l'. Initialize 'blocks' so that it
    # contains these blocks as elements
    blocks = [ciphertext[i:i + l] for i in range(0, len(ciphertext), l)]

    text = ""  # initializing the variable that will hold the decrypted text

    e_inv = mod_inv(e, (p - 1) * (q - 1))

    for b in blocks:
        # the current block
        decrypted_block = str(pow(int(b), e_inv, n))

        if len(decrypted_block) < l:
            # than the block size l, prepend the block with
            # enough 0's so that the numeric value of the block
            # remains the same, but the new block size is l,
            # e.g. if l = 4 and decrypted block is '19' then prepend
            # two 0's to obtain '0019'
            decrypted_block = decrypted_block.zfill(l)

        # Use util.py to append to text the decrypted block
        # transformed into letters
        text += digits2letters(decrypted_block)

    return text