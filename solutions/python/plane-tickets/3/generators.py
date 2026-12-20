""" Functions to automate the airlineConda airlines ticketing system."""

from collections.abc import Iterator

SEATS = ["A", "B", "C", "D"]
CODE_LENGTH = 12

def generate_seat_letters(number: int) -> Iterator[str]:
    """ Generate a series of letters for airline seats.

    Parameters:
        number: Total number of seat letters to be generated.

    Returns:
        A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D, the sequence starts again with A.
        For example: A, B, C, D, A, B

    """

    for current_number in range(number):
        yield SEATS[current_number % 4]


def generate_seats(number: int) -> Iterator[str]:
    """ Generate a series of identifiers for airline seats.

    Parameters:
        number: The total number of seats to be generated.

    Returns:
        A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """

    for current_number in range(number):
        rows = (current_number // 4) + 1
        if rows < 13:
            yield str(rows) + SEATS[current_number % 4]
        else:
            yield str(rows + 1) + SEATS[current_number % 4]


def assign_seats(passengers: list[str]) -> dict:
    """Assign seats to passengers.

    Parameters:
        A list of strings containing names of passengers.

    Returns:
        With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    number = len(passengers)
    passenger_seats = {}
    seats = generate_seats(number)
    for current_number in range(number):
        passenger_seats[passengers[current_number]] = next(seats)
    return passenger_seats


def generate_codes(seat_numbers: list[str], flight_id: str) -> Iterator[str]:
    """ Generate codes for a ticket.

    Parameters:
        seat_numbers: A list of seat numbers.
        flight_id: A string containing the flight identifier.

    Returns:
        A generator that yields 12-character-long ticket codes.

    """

    for seat_number in seat_numbers:
        amount_of_zero = CODE_LENGTH - len(seat_number) - len(flight_id)
        yield seat_number + flight_id + "0" * amount_of_zero
