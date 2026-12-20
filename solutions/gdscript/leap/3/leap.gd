func leap(year: int) -> bool:
	return not year % 4 and (year % 100 or not year % 400)
