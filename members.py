from connection import get_connection

def add_member():
    conn = get_connection()
    cursor = conn.cursor()
    member_id = int(input("Enter member ID: "))
    name = input("Enter member name: ")
    member_type = input("Enter member type (Student/Teacher): ")
    member_class = input("Enter class (e.g. XI-C): ")
    phone = input("Enter phone number: ")

    query = """
    INSERT INTO Members (member_id, name, member_type, `class`, phone)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (member_id, name, member_type, member_class, phone))
    conn.commit()
    print("Member registered successfully!")
    cursor.close()
    conn.close()


def view_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Members")
    members = cursor.fetchall()

    if not members:
        print("No members found.")
    else:
        for member in members:
            print(member)

    cursor.close()
    conn.close()


def search_member():
    conn = get_connection()
    cursor = conn.cursor()
    print("1. Search by ID")
    print("2. Search by Name")
    choice = input("Enter choice: ")

    if choice == "1":
        member_id = int(input("Enter member ID: "))
        cursor.execute("SELECT * FROM Members WHERE member_id = %s", (member_id,))
    elif choice == "2":
        name = input("Enter member name: ")
        cursor.execute("SELECT * FROM Members WHERE name LIKE %s", (f"%{name}%",))
    else:
        print("Invalid choice.")
        cursor.close()
        conn.close()
        return

    members = cursor.fetchall()
    if not members:
        print("No members found.")
    else:
        for member in members:
            print(member)

    cursor.close()
    conn.close()


def update_member():
    conn = get_connection()
    cursor = conn.cursor()
    member_id = int(input("Enter member ID to update: "))
    cursor.execute("SELECT * FROM Members WHERE member_id = %s", (member_id,))
    member = cursor.fetchone()

    if not member:
        print("Member not found.")
        cursor.close()
        conn.close()
        return

    name = input("Enter new name: ")
    member_type = input("Enter new member type (Student/Teacher): ")
    member_class = input("Enter new class: ")
    phone = input("Enter new phone number: ")

    query = """
    UPDATE Members
    SET name=%s, member_type=%s, `class`=%s, phone=%s
    WHERE member_id=%s
    """
    cursor.execute(query, (name, member_type, member_class, phone, member_id))
    conn.commit()
    print("Member updated successfully!")
    cursor.close()
    conn.close()


def delete_member():
    conn = get_connection()
    cursor = conn.cursor()
    member_id = int(input("Enter member ID to delete: "))
    cursor.execute("SELECT * FROM Members WHERE member_id = %s", (member_id,))
    member = cursor.fetchone()

    if not member:
        print("Member not found.")
        cursor.close()
        conn.close()
        return

    cursor.execute("SELECT COUNT(*) FROM Transactions WHERE member_id = %s", (member_id,))
    if cursor.fetchone()[0] > 0:
        print("Cannot delete member because transaction history exists.")
        cursor.close()
        conn.close()
        return

    cursor.execute("DELETE FROM Members WHERE member_id = %s", (member_id,))
    conn.commit()
    print("Member deleted successfully!")
    cursor.close()
    conn.close()


if __name__ == "__main__":
    view_members()
