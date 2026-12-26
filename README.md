# LIBRARY MANAGEMENT SYSTEM
This is a simple library management system built for local mysql db, It allows for basic CRUD operations across three tables `Members`, `Books`, and `Transactions`
## Database Tables
### Books Table
* **Book_id** - `INT`, Primary Key, Auto Incremented. Unique identifier for each book.
* **Title** - `VARCHAR(100)`, Name/title of the book.
* **Author** - `VARCHAR(100)`, Name of the book's author.
* **Publisher** - `VARCHAR(100)`, Name of the publisher.
* **Category** - `VARCHAR(50)`, Category or genre of the book.
* **Total_copies** - `INT`, Total number of copies of the book owned by the library.
* **Available_copies** - `INT`, Number of copies currently available for issue.

### Members Table
* **Member_id** - `INT`, Primary Key, Auto Incremented. Unique identifier for each library member.
* **Name** - `VARCHAR(100)`, Name of the member.
* **Member_type** - `VARCHAR(20)`, Type of member, either Student or Teacher.
* **Class** - `VARCHAR(20)`, Class or section of the member, such as XI-C.
* **Phone** - `VARCHAR(15)`, Contact phone number of the member.

### Transactions Table
* **Transaction_id** - `INT`, Primary Key, Auto Incremented. Unique identifier for each book issue/return transaction.
* **Member_id** - `INT`, Foreign Key referencing `Members(Member_id)`. Identifies the member involved in the transaction.
* **Book_id** - `INT`, Foreign Key referencing `Books(Book_id)`. Identifies the book involved in the transaction.
* **Issue_date** - `DATE`, Date on which the book was issued to the member.
* **Return_date** - `DATE`, Date on which the book was returned. Remains `NULL` while the book is still issued.
* **Fine** - `DECIMAL(10,2)`, Fine amount charged for late return of the book.
* **Status** - `VARCHAR(20)`, Current status of the transaction, such as `Issued` or `Returned`.

<em> **Note - This was prepared as a simple practical file task for class XII IP for basic operations on database tables for mysql** </em>