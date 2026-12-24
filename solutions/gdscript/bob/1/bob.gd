func response(hey_bob: String) -> String:
	hey_bob = hey_bob.strip_edges()
    if hey_bob == "":
        return "Fine. Be that way!"
    if hey_bob.right(1) == "?":
        if hey_bob.to_upper() == hey_bob and hey_bob != hey_bob.to_lower():
            return "Calm down, I know what I'm doing!"
        return "Sure."
    if hey_bob == hey_bob.to_upper() and hey_bob != hey_bob.to_lower():
        return "Whoa, chill out!"
    return "Whatever."
