from connection import get_connection


def main():
    try:
        conn = get_connection()

        if conn.is_connected():
            print("Connected to MySQL successfully!")

        conn.close()
        print("Connection closed.")

    except Exception as e:
        print(f"Connection failed: {e}")


if __name__ == "__main__":
    main()