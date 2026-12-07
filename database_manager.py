# Loads Python's SQLite tool so we can talk to the database
import sqlite3 as sql

# Function to get all NRL teams from the database
def listTeam():
  # Opens the database file
  con = sql.connect("data_source.db")
  # Sets up a tool (cursor) to run database commands
  cur = con.cursor()
  # Grabs every row from the 'team' table
  data = cur.execute('SELECT * FROM team').fetchall()
  # Prints the team list in the terminal to check it worked
  print(data)
  # Closes the database file
  con.close()
  # Sends the team list back to the website
  return data


# Function to save a new subscriber's email and name
def insertContact(email, name):
    """
    Insert a new contact into the contact_list table.

    Args:
        email (str): Contact's email address
        name (str): Contact's name

    Returns:
        None

    Raises:
        sqlite3.IntegrityError: If email already exists (UNIQUE constraint)
    """
    # Opens the database file
    con = sql.connect("data_source.db")
    # Sets up a tool to run database commands
    cur = con.cursor()
    # Adds the new email and name into the table safely (the '?' stops hacking/SQL injection)
    cur.execute("INSERT INTO contact_list (email, name) VALUES (?, ?)", (email, name))
    # Saves the changes to the database
    con.commit()
    # Closes the database file
    con.close()


# Function to get NRL teams from only one state (like NSW or QLD)
def listTeamBystate(state):
    # Opens the database safely and closes it automatically when done
    with sql.connect("data_source.db") as con:
        # Sets up a tool to run database commands
        cur = con.cursor()
        # Finds only the teams that match the chosen state
        data = cur.execute("SELECT * FROM team WHERE state = ?", (state,)).fetchall()
    # Sends the matching teams back to the website
    return data