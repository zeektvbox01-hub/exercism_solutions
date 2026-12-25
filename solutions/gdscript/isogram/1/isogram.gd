const LETTERS = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

func is_isogram(str: String) -> bool:
    var seen = []
    for character in str.to_lower():
        if character in LETTERS:
            if character in seen:
                return false
            seen.append(character)
    return true
