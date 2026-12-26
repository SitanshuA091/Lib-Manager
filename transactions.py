from connection import get_connection
from datetime import datetime, timedelta
import math

BORROWING_HOURS = 1
FINE_PER_HOUR = 10

def issue_book():
    conn = get_connection()
    cursor = conn.cursor()

    transaction_id = int(input("Enter transaction ID: "))
    member_id = int(input("Enter member ID: "))
    book_id = int(input("Enter book ID: "))

    cursor.execute("SELECT * FROM Transactions WHERE transaction_id = %s", (transaction_id,))
    if cursor.fetchone():
        print("Transaction ID already exists.")
        cursor.close()
        conn.close()
        return

    cursor.execute("SELECT * FROM Members WHERE member_id = %s", (member_id,))
    if not cursor.fetchone():
        print("Member not found.")
        cursor.close()
        conn.close()
        return

    cursor.execute("SELECT * FROM Books WHERE book_id = %s", (book_id,))
    book = cursor.fetchone()

    if not book:
        print("Book not found.")
        cursor.close()
        conn.close()
        return

    if book[6] <= 0:
        print("Book is not available.")
        cursor.close()
        conn.close()
        return

    cursor.execute("SELECT * FROM Transactions WHERE member_id = %s AND book_id = %s AND status = 'Issued'", (member_id, book_id))
    if cursor.fetchone():
        print("This member already has this book issued.")
        cursor.close()
        conn.close()
        return

    issue_date = datetime.now()
    due_date = issue_date + timedelta(hours=BORROWING_HOURS)

    cursor.execute("""
    INSERT INTO Transactions
    (transaction_id, member_id, book_id, issue_date, return_date, fine, status)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (transaction_id, member_id, book_id, issue_date, None, 0, "Issued"))

    cursor.execute("UPDATE Books SET available_copies = available_copies - 1 WHERE book_id = %s", (book_id,))
    conn.commit()

    print("Book issued successfully!")
    print("Expected return time:", due_date)

    cursor.close()
    conn.close()


def return_book():
    conn = get_connection()
    cursor = conn.cursor()

    transaction_id = int(input("Enter transaction ID: "))

    cursor.execute("SELECT book_id, issue_date FROM Transactions WHERE transaction_id = %s AND status = 'Issued'", (transaction_id,))
    transaction = cursor.fetchone()

    if not transaction:
        print("Active transaction not found.")
        cursor.close()
        conn.close()
        return

    book_id = transaction[0]
    issue_date = transaction[1]
    return_date = datetime.now()

    due_date = issue_date + timedelta(hours=BORROWING_HOURS)
    late_seconds = (return_date - due_date).total_seconds()

    if late_seconds > 0:
        late_hours = math.ceil(late_seconds / 3600)
        fine = late_hours * FINE_PER_HOUR
    else:
        fine = 0

    cursor.execute("""
    UPDATE Transactions
    SET return_date = %s, fine = %s, status = 'Returned'
    WHERE transaction_id = %s
    """, (return_date, fine, transaction_id))

    cursor.execute("UPDATE Books SET available_copies = available_copies + 1 WHERE book_id = %s", (book_id,))
    conn.commit()

    print("Book returned successfully!")
    print("Return time:", return_date)
    print("Fine: Rs.", fine)

    cursor.close()
    conn.close()


def view_transactions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Transactions")
    transactions = cursor.fetchall()

    if not transactions:
        print("No transactions found.")
    else:
        for transaction in transactions:
            print(transaction)

    cursor.close()
    conn.close()


def view_issued_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Transactions WHERE status = 'Issued'")
    transactions = cursor.fetchall()

    if not transactions:
        print("No books are currently issued.")
    else:
        for transaction in transactions:
            print(transaction)

    cursor.close()
    conn.close()


if __name__ == "__main__":
    issue_book()
