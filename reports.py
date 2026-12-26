
from connection import get_connection
import pandas as pd
import matplotlib.pyplot as plt


def execute_query(query):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(rows, columns=columns)
    cursor.close()
    conn.close()
    return df


def show_all_books():
    df = execute_query("SELECT * FROM Books")

    if df.empty:
        print("No books found.")
    else:
        print("\n--- ALL BOOKS ---")
        print(df.to_string(index=False))


def books_by_genre():
    query = """
    SELECT category, COUNT(*) AS book_count
    FROM Books
    GROUP BY category
    ORDER BY book_count DESC
    """
    df = execute_query(query)

    if df.empty:
        print("No book data available.")
        return

    plt.bar(df["category"], df["book_count"])
    plt.title("Books by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Number of Books")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def most_issued_books():
    query = """
    SELECT b.title, COUNT(t.transaction_id) AS times_issued
    FROM Transactions t
    JOIN Books b ON t.book_id = b.book_id
    GROUP BY b.book_id, b.title
    ORDER BY times_issued DESC
    """
    df = execute_query(query)

    if df.empty:
        print("No transaction data available.")
        return

    print("\n--- MOST ISSUED BOOKS ---")
    print(df.to_string(index=False))

    plt.bar(df["title"], df["times_issued"])
    plt.title("Most Issued Books")
    plt.xlabel("Book")
    plt.ylabel("Times Issued")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def members_with_most_books():
    query = """
    SELECT m.name, COUNT(t.transaction_id) AS books_borrowed
    FROM Members m
    JOIN Transactions t ON m.member_id = t.member_id
    GROUP BY m.member_id, m.name
    ORDER BY books_borrowed DESC
    """
    df = execute_query(query)

    if df.empty:
        print("No transaction data available.")
    else:
        print("\n--- MEMBERS WITH MOST BOOKS ---")
        print(df.to_string(index=False))


def member_distribution():
    query = """
    SELECT member_type, COUNT(*) AS member_count
    FROM Members
    GROUP BY member_type
    """
    df = execute_query(query)

    if df.empty:
        print("No member data available.")
        return

    plt.pie(df["member_count"], labels=df["member_type"], autopct="%1.1f%%")
    plt.title("Member Distribution")
    plt.tight_layout()
    plt.show()


def fine_distribution():
    query = """
    SELECT m.member_type, SUM(t.fine) AS total_fine
    FROM Transactions t
    JOIN Members m ON t.member_id = m.member_id
    GROUP BY m.member_type
    """
    df = execute_query(query)

    if df.empty:
        print("No fine data available.")
        return

    df["total_fine"] = pd.to_numeric(df["total_fine"]).fillna(0)

    plt.bar(df["member_type"], df["total_fine"])
    plt.title("Fine Collected by Member Type")
    plt.xlabel("Member Type")
    plt.ylabel("Fine Amount (Rs.)")
    plt.tight_layout()
    plt.show()


def fine_amount_histogram():
    query = "SELECT fine FROM Transactions WHERE fine > 0"
    df = execute_query(query)

    if df.empty:
        print("No fine data available.")
        return

    plt.hist(df["fine"], bins=8, edgecolor="black")
    plt.title("Fine Amount Distribution")
    plt.xlabel("Fine Amount (Rs.)")
    plt.ylabel("Number of Transactions")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    while True:
        print("\n--- LIBRARY REPORTS ---")
        print("1. Show All Books")
        print("2. Books by Genre")
        print("3. Most Issued Books")
        print("4. Members with Most Books")
        print("5. Member Distribution")
        print("6. Fine Distribution")
        print("7. Fine Amount Histogram")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_all_books()
        elif choice == "2":
            books_by_genre()
        elif choice == "3":
            most_issued_books()
        elif choice == "4":
            members_with_most_books()
        elif choice == "5":
            member_distribution()
        elif choice == "6":
            fine_distribution()
        elif choice == "7":
            fine_amount_histogram()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")
