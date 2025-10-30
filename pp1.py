fruits=['apple','banana','Cherry']
print("Iterating through list of fruits: ")
for fruit in fruits:
	print(f"- {fruit}")

print("\nIterating through a range from 0 to 4: ")
for i in range(5):
	print(f" - count: {i}")

count=0
print("\nCounting up to 5: ")
while count<5:
	print(f" - count is {count}")
	count += 1

print("\nExample for 'break' : ")
for num in range (10):
	if num==5:
		print(" - Found5. Breaking the loop.")
		break
	print(f" -Processing number: {num}")

print("\nExample for 'continue' : ")
for num in range (5):
	if num==2:
		print(" -Skipping number 2.")
		continue
	print(f" -Processing number: {num}")
