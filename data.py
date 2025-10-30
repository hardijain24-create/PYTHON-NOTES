import sqlite3

def run_database_operations():
	
	conn = none 
	try:
		conn = sqlite3.connect('example.db')
		print("Connected to the database successfully.")

		cursor = conn.cursor()
	

	#---2. Create a table ---
		cursor.execute('''
		Create a table if not exists User(
			id integer primary key
			name Text not null
			email Text not null Unique
	)
    ''')

	#---3. Insert Data ---
		users_to_insert = [
		('Alice', 'alice@example.com'),
		('Bob', 'bob@example.com'),
		('Charlie', 'charlie@example.com'),
	]
		cursor.executemany("INSERT INTO users (name, email) VALUES (?, ?)", users_to_insert)
		print("Insert new records into the table.")
		conn.commit()
	
	#---4. Read Data ---
		print("\n--- Reading all records ---")
		cursor.execute("Select id, name, email FROM users")
		rows = cursor.fetchall()
		for row in rows:
			print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}")

	#---5. Update Data ---
		print("\n---Updating a record---")
		cursor.execute("UPDATE users SET email = ? WHERE name = ?", ('robert@example.com','Bob'))
		print("Updated Bob's email.")
		conn.commit()

	#---6. Deleting a data ---
		print("\n---Deleting a record---")
		cursor.execute("Delete FROM users WHERE name = ?", ('charlie',))
		print("Deleted Charlie's Record")
		conn.commit()

	#---7. Read data again to confirm changes ---
		print("\n---Reading records after update and delete---")
		cursor.execute("SELECT id, name, email FROM user")
		rows = cursor.fetchall()
		for row in rows:
			print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}")

	except sqlite3.IntegerityError as e:
		print("\nAn error occurred: {e}")
	finally:
		if conn:
			conn.close()
			print("\nDatabase connection closed.")

	def__name__ == 	"__main__"
	run_database_operations()