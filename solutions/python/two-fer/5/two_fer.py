"""Find the right way to say two-fer."""

def two_fer(name: str = "you") -> str:
    """Returns the sentence to say when doing two-fer.
    
    Variables:
        name Returns the name of the person you are two-fering to.If none provided,defaults to "you"

    Returns:
        The two-fer sentence.
    """
    return f"One for {name}, one for me."
