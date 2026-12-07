# Loads our database file so we can test its functions
import database_manager as dbHandler

# Tries to add a fake test user without crashing if something goes wrong
try:
    # Adds a test email and name into the database
    dbHandler.insertContact("test@example.com", "Test User")
    # Prints a message if it worked
    print("✅ Contact inserted successfully!")
# Catches any error if adding the test user failed
except Exception as e:
    # Prints what went wrong
    print(f"❌ Error: {e}")

# Loads SQLite to double-check the database directly
import sqlite3
# Opens the database file
con = sqlite3.connect("data_source.db")
# Sets up a tool to run database commands
cur = con.cursor()
# Looks for the test email we just added
cur.execute("SELECT * FROM contact_list WHERE email = 'test@example.com'")
# Grabs that test row from the table
result = cur.fetchone()
# Prints the row so we can see it was really saved
print(f"Retrieved: {result}")
# Closes the database file
con.close()

# Deletes the fake test user so the database stays clean
dbHandler.deleteContact("test@example.com")  # You'll need to add this function