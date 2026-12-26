from connection import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Books (
        book_id INT PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        author VARCHAR(100) NOT NULL,
        publisher VARCHAR(100),
        category VARCHAR(50),
        total_copies INT NOT NULL,
        available_copies INT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Members (
        member_id INT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        member_type VARCHAR(20) NOT NULL,
        `class` VARCHAR(20),
        phone VARCHAR(15)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Transactions (
        transaction_id INT PRIMARY KEY,
        member_id INT NOT NULL,
        book_id INT NOT NULL,
        issue_date DATETIME,
        return_date DATETIME,
        fine DECIMAL(10,2) DEFAULT 0,
        status VARCHAR(20),
        FOREIGN KEY (member_id) REFERENCES Members(member_id),
        FOREIGN KEY (book_id) REFERENCES Books(book_id)
    )
    """)

    conn.commit()
    print("All tables created successfully!")
    cursor.close()
    conn.close()

if __name__ == "__main__":
    create_tables()
