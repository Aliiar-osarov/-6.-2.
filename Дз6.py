# Задание 1.
# import sqlite3
# conn = sqlite3.connect("students.db")
# cursor = conn.cursor()


# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS students(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         full_name TEXT NOT NULL,
#         age INTEGER,
#         course INTEGER
#     )
# """)
# cursor.execute("""
#     INSERT INTO students(full_name, age, course)
#     VALUES(?, ?, ?)
# """, ("Aliiar", 20, 2 ))
# cursor.execute("""
#     INSERT INTO students(full_name, age, course)
#     VALUES(?, ?, ?)
# """, ("Maxim", 21, 2))
# cursor.execute("""
#     INSERT INTO students(full_name, age, course)
#     VALUES(?, ?, ?)
# """, ("Islam", 17, 1))
# cursor.execute ("SELECT * FROM students")
# students = cursor.fetchall()

# for student in students:
#     print(students)

# cursor.execute("SELECT * FROM students WHERE course = 2")
# second_course_students = cursor.fetchall()

# for student in second_course_students:
#     print(student)

# conn.commit()
# conn.close()


# Задание 2. 
# import sqlite3
# conn = sqlite3.connect("shop.db")
# cursor = conn.cursor()

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS products(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         title TEXT NOT NULL,
#         price INTEGER,
#         quantity INTEGER
#     )
# """)
# cursor.execute("""
#     INSERT INTO products(title, price, quantity)
#     VALUES(?, ?, ?)
# """, ("Smartphone", 59000, 8))
# cursor.execute("""
#     INSERT INTO products(title, price, quantity)
#     VALUES(?, ?, ?)
# """, ("Laptop", 120000, 5))
# cursor.execute("""
#     INSERT INTO products(title, price, quantity)
#     VALUES(?, ?, ?)
# """, ("Headphones", 3500, 30))
# cursor.execute("""
#     INSERT INTO products(title, price, quantity)
#     VALUES(?, ?, ?)
# """, ("Keyboard", 2500, 20))
# cursor.execute(" SELECT * FROM products")
# products = cursor.fetchall()

# cursor.execute("""
#     UPDATE products
#     SET price = ?
#     WHERE title = ?
# """, (115000, "Laptop"))

# cursor.execute("DELETE FROM products WHERE id = ?",(1,))

# conn.commit()

# cursor.execute("SELECT * FROM products")
# for product in products:
#     print(product)

# conn.close()


# Задание 3.
import sqlite3


conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        is_available INTEGER DEFAULT 1
    )
""")

books_data = [
    ("Преступление и наказание", "Федор Достоевский", 1866, 1),
    ("Маленький принц", "Антуан де Сент-Экзюпери", 1943, 1),
    ("Ведьмак: Последнее желание", "Анджей Сапковский", 1993, 1)
]

cursor.executemany("""
    INSERT INTO books (title, author, year, is_available) 
    VALUES (?, ?, ?, ?)
""", books_data)
conn.commit()

cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)

cursor.execute("UPDATE books SET is_available = 0 WHERE id = ?", (2,))

cursor.execute("DELETE FROM books WHERE id = ?", (3,))
conn.commit()

cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)

conn.close()
           
