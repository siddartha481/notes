import sqlite3

# Connect to SQLite database file
# (This will create the file if it doesn't exist)
database_config = sqlite3.connect("notes_management.db")


# Cursor object creation
cursor = database_config.cursor()