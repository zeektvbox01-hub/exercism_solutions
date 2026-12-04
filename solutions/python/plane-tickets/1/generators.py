"""Functions to automate Conda airlines ticketing system."""

SEATS = ["A","B","C","D"]

def generate_seat_letters(number):
    """Generate a series of letters for airline seats.

    Parameters:
        number (int): Total number of seat letters to be generated.

    Returns:
        generator: A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D the sequence starts again with A.
        For example: A, B, C, D, A, B

    """

    amount = 1
    while amount <= number:
        yield SEATS[(amount % 4) - 1]
        amount += 1


def generate_seats(number):
    """Generate a series of identifiers for airline seats.

    Parameters:
        number (int): The total number of seats to be generated.

    Returns:
        generator: A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """

    amount = 1
    while amount <= number:
        rows = int(((amount - 1)//4) + 1)
        if rows < 13:
            yield str(rows) + SEATS[(amount % 4) - 1]
        else:
            yield str(rows + 1) + SEATS[(amount % 4) - 1]
        amount += 1


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    number = len(passengers)
    passenger_seats = {}
    amount = 1
    while amount <= number:
        rows = int(((amount - 1)//4) + 1)
        if rows < 13:
            passenger_seats[passengers[amount - 1]] = str(rows) + SEATS[(amount % 4) - 1]
        else:
            passenger_seats[passengers[amount - 1]] = str(rows + 1) + SEATS[(amount % 4) - 1]
        amount += 1
    return passenger_seats


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat_number in seat_numbers:
        seat_number_code_length = len(seat_number)
        flight_id_length = len(flight_id)
        amount_of_zero = 12 - seat_number_code_length - flight_id_length
        yield seat_number + flight_id + "0" * amount_of_zero
