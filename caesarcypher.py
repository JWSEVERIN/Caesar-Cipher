def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift] # shift the alphabet by slicing and concatenating
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper()) # create a translation table for both lowercase and uppercase letters
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)



encryption_text = encrypt(input('Enter a message to encrypt: '), 13) # Shift of 13 is commonly used in Caesar cipher, also known as ROT13, which shifts letters by 13 positions in the alphabet.
print(encryption_text)

encrypted_text = (encryption_text)
# print(encrypted_text)
    
decrypted_text = decrypt(encrypted_text, 13) # Decrypting the text using the same shift value to retrieve the original message. In ROT13, applying the same shift again will return the original text since it is a symmetric cipher.
print(decrypted_text)
    