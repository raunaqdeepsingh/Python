alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
# TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
#  by the shift amount and print the decrypted text.
# TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
#  Use the value of the user chosen 'direction' variable to determine which functionality to use.


def encrypt(original_text, shift_amount):
    text_list = list(original_text)
    encrypted_list = []
    for i in range(len(text_list)):
        new_index = alphabet.index(text_list[i]) + shift_amount
        if new_index <= 25:
            new_letter = alphabet[new_index]
            encrypted_list.append(new_letter)
        else:
            a = int(new_index/26)
            new_letter = alphabet[new_index - 26*a]
            encrypted_list.append(new_letter)

    encrypted_text = "".join(encrypted_list)
    print(encrypted_text)

def decrypt(original_text, shift_amount):
    text_list = list(original_text)
    decrypted_list = []
    for i in range(len(text_list)):
        new_index = alphabet.index(text_list[i]) - shift_amount
        if new_index >= 0:
            new_letter = alphabet[new_index]
            decrypted_list.append(new_letter)
        else:
            a = int(-new_index/26)
            new_letter = alphabet[new_index + 26*a]
            decrypted_list.append(new_letter)

    decrypted_text = "".join(decrypted_list)
    print(decrypted_text)


decrypt(text, shift)

