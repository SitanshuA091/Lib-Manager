from books import add_book, view_books, search_book, update_book, delete_book
from members import add_member, view_members, search_member, update_member, delete_member
from transactions import issue_book, return_book, view_transactions, view_issued_books
from reports import show_all_books, books_by_genre, most_issued_books, members_with_most_books, member_distribution, fine_distribution
from reports import show_all_books, books_by_genre, most_issued_books, members_with_most_books, member_distribution, fine_distribution, fine_amount_histogram

def reports_menu():
    while True:
        print("\n--- REPORTS ---\n1. Show All Books\n2. Books by Genre\n3. Most Issued Books\n4. Members with Most Books\n5. Member Distribution\n6. Fine Distribution\n7. Back")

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
            break
        else:
            print("Invalid choice.")


def main():
    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---\n1. Book Management\n2. Member Management\n3. Issue Book\n4. Return Book\n5. View Transactions\n6. View Issued Books\n7. Reports\n8. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            while True:
                print("\n--- BOOK MANAGEMENT ---\n1. Add Book\n2. View Books\n3. Search Book\n4. Update Book\n5. Delete Book\n6. Back")
                book_choice = input("Enter choice: ")

                if book_choice == "1":
                    add_book()
                elif book_choice == "2":
                    view_books()
                elif book_choice == "3":
                    search_book()
                elif book_choice == "4":
                    update_book()
                elif book_choice == "5":
                    delete_book()
                elif book_choice == "6":
                    break
                else:
                    print("Invalid choice.")

        elif choice == "2":
            while True:
                print("\n--- MEMBER MANAGEMENT ---\n1. Register Member\n2. View Members\n3. Search Member\n4. Update Member\n5. Delete Member\n6. Back")
                member_choice = input("Enter choice: ")

                if member_choice == "1":
                    add_member()
                elif member_choice == "2":
                    view_members()
                elif member_choice == "3":
                    search_member()
                elif member_choice == "4":
                    update_member()
                elif member_choice == "5":
                    delete_member()
                elif member_choice == "6":
                    break
                else:
                    print("Invalid choice.")

        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            view_transactions()
        elif choice == "6":
            view_issued_books()
        elif choice == "7":
            reports_menu()
        elif choice == "8":
            print("Thank you for using Library Management System!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()