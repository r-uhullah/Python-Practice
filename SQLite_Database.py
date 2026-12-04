# import os
# import sqlite3

# conn = sqlite3.connect("database.db")
# cursor = conn.cursor()

# cursor.execute(
#     """
# 	CREATE TABLE IF NOT EXISTS courses(
# 			id INTEGER PRIMARY KEY AUTOINCREMENT,
# 			url TEXT UNIQUE,
# 			name TEXT,
# 			cost INTEGER
# 		)
# 	"""
# )

# sample_data = [
#     ("abc.com", "Python Beginner Course", 2000),
#     ("abc1.com", "C++ Course For Beginners", 1500),
#     ("xyz.com", "Sigma WebDevolupment Couse from scratch", 3000),
#     ("xyz1.com", "React Curse for Beginners", 2000),
#     ("xyz2.com", "Python Crash Course", 2000),
# ]

# cursor.executemany(
#     "INSERT OR IGNORE INTO courses (url, name, cost) VALUES (?, ?, ?)",
#     sample_data,
# )
# conn.commit()

# print("--- All Courses ---")
# cursor.execute("SELECT id, url, name FROM courses")
# for row in cursor.fetchall():
#     print(row)

# print("\n--- Courses with python in them --")
# cursor.execute("SELECT url, name FROM courses WHERE name LIKE ?", ("%python%",))
# print(cursor.fetchall())
# conn.close()


# print(os.path.abspath("database.db"))


import sqlite3

connection = sqlite3.connect("books_data.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute(
    """
	CREATE TABLE IF NOT EXISTS books(
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		title TEXT UNIQUE NOT NULL,
		author TEXT
		)
	"""
)

cursor.execute(
    """
	CREATE TABLE IF NOT EXISTS keywords(
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		word TEXT,
		book_id INTEGER,
		frequency INTEGER,
		FOREIGN KEY (book_id) REFERENCES books(id)
		)
	"""
)

data = [
    ("Hamlet", "William Shakespeare"),
    ("1984", "George Orwell"),
    ("Pride and Prejudice", "Jane Austen"),
    ("The Great Gatsby", "F. Scott Fitzgerald"),
    ("To Kill a Mockingbird", "Harper Lee"),
    ("One Hundred Years of Solitude", "Gabriel García Márquez"),
    ("The Catcher in the Rye", "J.D. Salinger"),
    ("Crime and Punishment", "Fyodor Dostoevsky"),
    ("The Alchemist", "Paulo Coelho"),
    ("The God of Small Things", "Arundhati Roy"),
]

keywords_data = [
    # 1: Hamlet
    ("revenge", 1, 45),
    ("ghost", 1, 32),
    ("madness", 1, 28),
    # 2: 1984
    ("surveillance", 2, 64),
    ("totalitarianism", 2, 51),
    ("truth", 2, 39),
    # 3: Pride and Prejudice
    ("marriage", 3, 72),
    ("class", 3, 48),
    ("pride", 3, 35),
    # 4: The Great Gatsby
    ("wealth", 4, 58),
    ("dream", 4, 44),
    ("past", 4, 30),
    # 5: To Kill a Mockingbird
    ("justice", 5, 61),
    ("prejudice", 5, 49),
    ("innocence", 5, 37),
    # 6: One Hundred Years of Solitude
    ("solitude", 6, 83),
    ("family", 6, 67),
    ("time", 6, 54),
    # 7: The Catcher in the Rye
    ("alienation", 7, 41),
    ("phonies", 7, 36),
    ("youth", 7, 29),
    # 8: Crime and Punishment
    ("guilt", 8, 77),
    ("redemption", 8, 43),
    ("morality", 8, 52),
    # 9: The Alchemist
    ("destiny", 9, 65),
    ("journey", 9, 50),
    ("treasure", 9, 38),
    # 10: The God of Small Things
    ("caste", 10, 46),
    ("forbidden", 10, 34),
    ("memory", 10, 59),
]

cursor.executemany("INSERT OR IGNORE INTO books (title, author) VALUES (?, ?)", data)
cursor.executemany(
    "INSERT OR IGNORE INTO keywords (word, book_id, frequency) VALUES (?, ?, ?)",
    keywords_data,
)

connection.commit()

cursor.execute("SELECT * FROM books")
items = cursor.fetchall()

for item in items:
    print(item)

connection.close()
