from connection import get_connection

def add_book():
    conn = get_connection()
    cursor = conn.cursor() 

    book_id = int(input("Enter book ID: ")) 
    title = input("Enter book title: ")
    author = input("Enter author: ")
    publisher = input("Enter publisher: ")
    category = input("Enter category: ")
    total_copies = int(input("Enter total copies: "))

    query = """
    INSERT INTO Books
    (book_id, title, author, publisher, category, total_copies, available_copies)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (book_id, title, author, publisher, category, total_copies, total_copies))

    conn.commit()
    print("Book added successfully!")

    cursor.close()
    conn.close()



def view_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Books")
    books = cursor.fetchall()

    if not books:
        print("No books found.")
    else:
        for book in books:
            print(book)

    cursor.close()
    conn.close()


def search_book():
    conn = get_connection()
    cursor = conn.cursor()
    print("1. Search by ID")
    print("2. Search by Title")
    print("3. Search by Author")
    choice = input("Enter choice: ")

    if choice == "1":
        book_id = int(input("Enter book ID: "))
        cursor.execute("SELECT * FROM Books WHERE book_id = %s", (book_id,))
    elif choice == "2":
        title = input("Enter title: ")
        cursor.execute("SELECT * FROM Books WHERE title LIKE %s", (f"%{title}%",))
    elif choice == "3":
        author = input("Enter author: ")
        cursor.execute("SELECT * FROM Books WHERE author LIKE %s", (f"%{author}%",))
    else:
        print("Invalid choice.")
        cursor.close()
        conn.close()
        return

    books = cursor.fetchall()
    if not books:
        print("No books found.")
    else:
        for book in books:
            print(book)

    cursor.close()
    conn.close()


def update_book():
    conn = get_connection()
    cursor = conn.cursor()
    book_id = int(input("Enter book ID to update: "))
    cursor.execute("SELECT * FROM Books WHERE book_id = %s", (book_id,))
    book = cursor.fetchone()

    if not book:
        print("Book not found.")
        cursor.close()
        conn.close()
        return

    title = input("Enter new title: ")
    author = input("Enter new author: ")
    publisher = input("Enter new publisher: ")
    category = input("Enter new category: ")
    total_copies = int(input("Enter new total copies: "))

    issued_copies = book[5] - book[6]
    available_copies = total_copies - issued_copies

    if available_copies < 0:
        print("Cannot reduce copies below currently issued copies.")
        cursor.close()
        conn.close()
        return

    query = """
    UPDATE Books
    SET title=%s, author=%s, publisher=%s, category=%s,
    total_copies=%s, available_copies=%s
    WHERE book_id=%s
    """
    cursor.execute(query, (title, author, publisher, category, total_copies, available_copies, book_id))
    conn.commit()
    print("Book updated successfully!")
    cursor.close()
    conn.close()


def delete_book():
    conn = get_connection()
    cursor = conn.cursor()
    book_id = int(input("Enter book ID to delete: "))
    cursor.execute("SELECT * FROM Books WHERE book_id = %s", (book_id,))
    book = cursor.fetchone()

    if not book:
        print("Book not found.")
        cursor.close()
        conn.close()
        return

    issued_copies = book[5] - book[6]
    if issued_copies > 0:
        print("Cannot delete book because copies are currently issued.")
        cursor.close()
        conn.close()
        return

    cursor.execute("SELECT COUNT(*) FROM Transactions WHERE book_id = %s", (book_id,))
    if cursor.fetchone()[0] > 0:
        print("Cannot delete book because transaction history exists.")
        cursor.close()
        conn.close()
        return

    cursor.execute("DELETE FROM Books WHERE book_id = %s", (book_id,))
    conn.commit()
    print("Book deleted successfully!")
    cursor.close()
    conn.close()

if __name__ == "__main__":
    view_books()
