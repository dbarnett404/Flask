import sqlite3

connection = sqlite3.connect("movies.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        year INTEGER,
        rating REAL
    )
""")

connection.execute("""
    INSERT OR IGNORE INTO movies (id, title, year, rating)
    VALUES
        (1, 'Inception', 2010, 8.8),
        (2, 'The Matrix', 1999, 8.7),
        (3, 'Interstellar', 2014, 8.6)
""")

connection.commit()
connection.close()

print("Database created!")
