import string

def encode(plain_text: str) -> str:
    new_key = string.ascii_lowercase[::-1]
    reference = str.maketrans(string.ascii_lowercase + string.ascii_uppercase, new_key + new_key.upper(), string.punctuation)
    new_text = plain_text.lower().translate(reference).replace(" ","")
    new_text = new_text.replace(" ","")
    final_text = [new_text[number: number + 5] for number in range(0, len(new_text), 5)]
    return " ".join(final_text)

def decode(ciphered_text: str) -> str:
    letters = string.ascii_lowercase[::-1]
    reference = str.maketrans(letters, string.ascii_lowercase)
    old_text = ciphered_text.lower().translate(reference)
    return old_text.replace(" ","")
