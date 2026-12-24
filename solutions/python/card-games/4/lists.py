""" Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number: int) -> list:
    """Create a list containing the current and next two round numbers.

    Parameters:
        number: The current round number.

    Returns:
        The current round number and the two that follow.
    """

    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1: list, rounds_2: list) -> list:
    """ Concatenate two lists of round numbers.

    Parameters:
        rounds_1: The first rounds played.
        rounds_2: The second group of rounds played.

    Returns:
        list:  All rounds played.
    """

    return rounds_1 + rounds_2


def list_contains_round(rounds: list, number: int) -> bool:
    """ Check if the list of rounds contains the specified number.

    Parameters:
        rounds: The rounds played.
        number: The round number.

    Returns:
        Was the round played?
    """

    return number in rounds


def card_average(hand: list) -> float:
    """ Calculate and return the average card value from the list.

    Parameters:
        hand: The cards in the hand.

    Returns:
        The average value of the cards in the hand.
    """

    return sum(hand) / len(hand)


def approx_average_is_average(hand: list) -> bool:
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand: The cards in the hand.

    Returns:
        Does one of the approximate averages equal the `true average`?
    """

    middle_card = hand[len(hand) // 2]
    aproximate_average = card_average([hand[0], hand[-1]])
    return card_average(hand) in [middle_card,aproximate_average]


def average_even_is_average_odd(hand: list) -> bool:
    """Return if the (average of even-indexed card values) == (average of odd-indexed card values).

    Parameters:
        hand: The cards in the hand.

    Returns:
        Are the even and odd averages equal?
    """

    return card_average(hand[::2]) == card_average(hand[1::2])


def maybe_double_last(hand: list) -> list:
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand: The cards in the hand.

    Returns:
        The hand with Jacks' (if present) value doubled.
    """

    if hand[-1] == 11:
        hand[-1] *= 2
    return hand
