func is_armstrong_number(number: int) -> bool:
	var str_number = str(number)
	var power = len(str_number)
    var total_sum = 0
	for string_digit in str_number:
        total_sum += int(string_digit) ** power
    return total_sum == number