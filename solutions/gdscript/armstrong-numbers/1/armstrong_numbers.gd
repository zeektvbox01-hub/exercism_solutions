func is_armstrong_number(number):
	var power = len(str(number))
    var total_sum = 0
	for string_digit in str(number):
        total_sum += int(string_digit) ** power
    return total_sum == number