from string import ascii_lowercase

"""The pangram tester"""

def is_pangram(sentence: str) -> bool:
    """Returns whether a word is a pangram or not.

    Parameters:
    sentence: The sentence to be tested

    Returns:
        Is the word a pangram?
    """
    return all(letter in sentence.lower() for letter in ascii_lowercase)