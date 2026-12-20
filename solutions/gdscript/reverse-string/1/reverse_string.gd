func reverse(str):
	var new_text: Array = str.split("")
	new_text.reverse()
	return "".join(new_text)
	