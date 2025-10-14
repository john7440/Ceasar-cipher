#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys


def cesar_encryption(text, key):
    """We take a text (in lower()) and a key, then we return an encrypted text.
    We are doing it with the index of each character in the text
    compared to a sorted alphabet, then we add the n key to that
    same alphabet to determine the encrypted character and put it
    in the encrypted text.

    :param text: the validated text to be encrypted
    :param key: the key to be used to encrypt the text
    :return: the encrypted text
    """

    # We initiate a str variable 'encrypted_text'
    encrypted_text = ''

    # We create an alphabet_low which contains all alphabet letter
    # in lower case in a tuple
    alphabet_low = tuple('abcdefghijklmnopqrstuvwxyz')

    for char in text:
        # If the char is in alphabet_low
        # then we find its index (in alphabet),add the key and copy the new char into the encrypted_text,
        # the overall process in % 26 so after z it come back to a and so on...
        if char in alphabet_low:
            value = (alphabet_low.index(char) +  key)  % 26
            encrypted_text += alphabet_low[value]

        else:
            encrypted_text += char

    # We return the encrypted text.
    return encrypted_text

def main():
    """
    This is the main function.
    It will read parameters from command line and if there's none,
    it will ask user for input (the text to encrypt) and the key
    (which is an int).

    :return: print out the key, original text and the encrypted text.
    """
    # Inputs with command line
    direct_inputs = sys.argv[1:]
    if direct_inputs:
        original_text = direct_inputs[0].lower()
        input_key = int(direct_inputs[1])

    # Inputs with user input if no parameters in command line
    else:
        original_text = input('Enter the text to be encrypted: ').lower()
        while True:
            input_key = input('Key:').strip()

            # We check if the key is valid to avoid error
            if input_key.isdigit():
                input_key = int(input_key)
                break
            else:
                print('Invalid Key! Please try again.')

    # Our Outputs
    print(f'The key is {input_key}')
    print(f'Original version : {original_text} \nEncrypted version:', cesar_encryption(original_text, input_key))


if __name__ == '__main__':
    main()

