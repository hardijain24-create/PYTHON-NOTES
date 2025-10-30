def password_complexity(password):
	print(f"Checking password: {password}")
	special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/~"

	if len(password)>=8:
		if any(char.isdigit() for char in password):
			if any(char in special_characters for char in password):
				print("Password is long and complex enough")
			else:
				print("Password is long as well as contain digit but not complex enough")
		else:
			print("Password is long but not complex enough")
	else:
		print("Password is too weak and must contain at least 8 characters")

	check_password_complexity("my_nnnnn")