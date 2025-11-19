import sqlite3

# Create connection to database.db
connection = sqlite3.connect('database.db')

# Read and execute schema.sql
with open('schema.sql') as f:
    connection.executescript(f.read())

# Create a cursor
cur = connection.cursor()

# Insert sample posts
cur.execute("INSERT INTO posts (title, content) VALUES (?, ?)",
            ('First Post', 'Content for the first post'))

cur.execute("INSERT INTO posts (title, content) VALUES (?, ?)",
            ('Second Post', 'Content for the second post'))

# Commit changes and close connection
connection.commit()
connection.close()

print("Database initialized successfully!")