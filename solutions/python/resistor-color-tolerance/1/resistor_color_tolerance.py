"""Resistor Colour Decoder"""

COLOUR_CODE = {
    "black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9,
}

COLOUR_CODE_RESISTANCE = {
    "grey": 0.05,
    "violet": 0.1,
    "blue": 0.25,
    "green": 0.5,
    "brown": 1,
    "red": 2,
    "gold": 5,
    "silver": 10,
}

def label_decoder(colours: list) -> str | None:
    """ Returns the number of ohms and the tolerance
    
    Parameters:
    colours: The colour code of the resistor
 
    Returns:
    The number of ohms with the tolerance
    """
    ohms = 0
    tolerance = 0
    bands = len(colours)
    if bands == 1:
        return "0 ohms"
    if bands == 4:
        ohms = ((COLOUR_CODE.get(colours[0]) * 10) + COLOUR_CODE.get(colours[1])) * (10 ** COLOUR_CODE.get(colours[2]))
        tolerance = COLOUR_CODE_RESISTANCE.get(colours[3])
        return final_string(ohms,tolerance)
    if bands == 5:
        ohms = ((COLOUR_CODE.get(colours[0]) * 100) + (COLOUR_CODE.get(colours[1]) * 10) + COLOUR_CODE.get(colours[2])) * (10 ** COLOUR_CODE.get(colours[3]))
        tolerance = COLOUR_CODE_RESISTANCE.get(colours[4])
        return final_string(ohms,tolerance)
        
def final_string(ohms,tolerance): 
    if ohms/1e9 >= 1:
        if (ohms/1e9).is_integer():
            return str(int(ohms/1e9)) + " gigaohms ±" + str(tolerance) + "%"
        return str(ohms/1e9) + " gigaohms ±" + str(tolerance) + "%"
    if ohms/1e6 >= 1:
        if (ohms/1e6).is_integer():
            return str(int(ohms/1e6)) + " megaohms ±" + str(tolerance) + "%"
        return str(ohms/1e6) + " megaohms ±" + str(tolerance) + "%"
    if ohms/1e3 >= 1:
        if (ohms/1e3).is_integer():
            return str(int(ohms/1e3)) + " kiloohms ±" + str(tolerance) + "%"
        return str(ohms/1e3) + " kiloohms ±" + str(tolerance) + "%"
    return str(ohms) + " ohms ±" + str(tolerance) + "%"
