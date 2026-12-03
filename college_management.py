"""College Management System - AIMS COLLEGE DURGAPUR.

Menu-driven Python application backed by MySQL 8.0 (`college` database).
"""

import os
import sys
import mysql.connector
from mysql.connector import Error


DB_CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "localhost"),
    "port": int(os.environ.get("MYSQL_PORT", "3306")),
    "user": os.environ.get("MYSQL_USER", "arko"),
    "password": os.environ.get("MYSQL_PASSWORD", "password"),
}
DB_NAME = os.environ.get("MYSQL_DATABASE", "college")

CANTEEN_MENU = [
    ("Monday", "Aloo paratha with curd"),
    ("Tuesday", "Idli Sambhar and Dosa"),
    ("Wednesday", "Chole Bhature with kheer"),
    ("Thursday", "Mix dal, rice with aloo ki sabji"),
    ("Friday", "Kadhi khichi and undhiyun puri"),
    ("Saturday", "Daal baati with Churma ladoo"),
    ("Sunday", "Sandwich, pizza, burger and cold coffee"),
]


def get_int_input(prompt):
    """Prompt the user until a valid integer is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def print_table(headers, rows):
    """Print query results in a MySQL-shell-style ASCII table."""
    if not rows:
        print("Empty set (0 rows)")
        return
    str_rows = [[str(cell) for cell in row] for row in rows]
    widths = [
        max(len(str(headers[i])), *(len(r[i]) for r in str_rows))
        for i in range(len(headers))
    ]
    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    header_line = "| " + " | ".join(
        str(headers[i]).ljust(widths[i]) for i in range(len(headers))
    ) + " |"
    print(border)
    print(header_line)
    print(border)
    for r in str_rows:
        print("| " + " | ".join(r[i].ljust(widths[i]) for i in range(len(headers))) + " |")
    print(border)
    print(f"{len(str_rows)} row{'s' if len(str_rows) != 1 else ''} in set")


def connect_server():
    """Connect to the MySQL server without selecting a database."""
    return mysql.connector.connect(**DB_CONFIG)


def connect_db():
    """Connect to the `college` MySQL database."""
    return mysql.connector.connect(database=DB_NAME, **DB_CONFIG)


def initialize_database():
    """Create the `college` database, tables, and sample data if not present."""
    conn = connect_server()
    try:
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
        cursor.execute(f"USE `{DB_NAME}`")

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS student (
                Roll_no INT NOT NULL PRIMARY KEY,
                Name VARCHAR(50),
                Course VARCHAR(30),
                Address VARCHAR(100),
                Phone BIGINT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS teacher (
                TCode INT NOT NULL PRIMARY KEY,
                Name VARCHAR(50),
                Salary INT,
                Address VARCHAR(100),
                phone BIGINT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS courses (
                C_Id INT NOT NULL PRIMARY KEY,
                C_Name VARCHAR(30),
                C_duration VARCHAR(20),
                C_Fees INT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS fees (
                Roll_no INT NOT NULL PRIMARY KEY,
                Annual_fees INT,
                Transportation_fee INT,
                Canteen_fee INT,
                Total_fee INT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS library (
                Book_id INT NOT NULL PRIMARY KEY,
                Book_name VARCHAR(100),
                Author_name VARCHAR(50),
                publisher VARCHAR(50)
            )
            """
        )

        conn.commit()
    finally:
        conn.close()


def student_menu(conn):
    """Handle Student details sub-menu."""
    cursor = conn.cursor()
    while True:
        print("*" * 71)
        print("1.Add Student")
        print("2.Delete Student")
        print("3.Display 1 student record")
        print("4.Display all students record")
        print("5.Return to main menu")
        choice = get_int_input("Enter your choice: ")

        if choice == 1:
            roll_no = get_int_input("Enter roll no of student: ")
            name = input("Enter Student's name: ").strip()
            course = input("Enter course of student: ").strip()
            address = input("Enter Address of student: ").strip()
            phone = get_int_input("Enter phone number of student: ")
            try:
                cursor.execute(
                    "INSERT INTO student (Roll_no, Name, Course, Address, Phone) VALUES (%s, %s, %s, %s, %s)",
                    (roll_no, name, course, address, phone),
                )
                conn.commit()
                print("Data entered successfully")
            except Error as err:
                print(f"Database error: {err}")

        elif choice == 2:
            roll_no = get_int_input("Enter Roll no whose record you want to delete: ")
            cursor.execute("DELETE FROM student WHERE Roll_no = %s", (roll_no,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data updated")
            else:
                print("No student found with that Roll No.")

        elif choice == 3:
            roll_no = get_int_input("Enter roll no of student whose record you want to know: ")
            cursor.execute(
                "SELECT Roll_no, Name, Course, Address, Phone FROM student WHERE Roll_no = %s",
                (roll_no,),
            )
            row = cursor.fetchone()
            if row:
                print_table(["Roll_no", "Name", "Course", "Address", "Phone"], [row])
            else:
                print("No student found with that Roll No.")

        elif choice == 4:
            cursor.execute("SELECT Roll_no, Name, Course, Address, Phone FROM student")
            rows = cursor.fetchall()
            print("The records of all students are:")
            print_table(["Roll_no", "Name", "Course", "Address", "Phone"], rows)

        elif choice == 5:
            break
        else:
            print("Invalid choice. Please try again.")


def teacher_menu(conn):
    """Handle Teacher details sub-menu."""
    cursor = conn.cursor()
    while True:
        print("*" * 71)
        print("1.Add teacher")
        print("2.Delete Teacher")
        print("3.Display 1 teacher record")
        print("4.Display all teachers record")
        print("5.Update teacher salary")
        print("6.Return to main menu")
        choice = get_int_input("Enter your choice: ")

        if choice == 1:
            tcode = get_int_input("Enter Teacher's code: ")
            name = input("Enter Teacher's name: ").strip()
            salary = get_int_input("Enter salary: ")
            address = input("Enter Address: ").strip()
            phone = get_int_input("Enter phone no of teacher: ")
            try:
                cursor.execute(
                    "INSERT INTO teacher (TCode, Name, Salary, Address, phone) VALUES (%s, %s, %s, %s, %s)",
                    (tcode, name, salary, address, phone),
                )
                conn.commit()
                print("Entered data successfully")
            except Error as err:
                print(f"Database error: {err}")

        elif choice == 2:
            tcode = get_int_input("Enter teacher's code whose data you want to delete: ")
            cursor.execute("DELETE FROM teacher WHERE TCode = %s", (tcode,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data updated")
            else:
                print("No teacher found with that code.")

        elif choice == 3:
            tcode = get_int_input("Enter id of teacher whose record you want to know: ")
            cursor.execute(
                "SELECT TCode, Name, Salary, Address, phone FROM teacher WHERE TCode = %s",
                (tcode,),
            )
            row = cursor.fetchone()
            if row:
                print_table(["TCode", "Name", "Salary", "Address", "phone"], [row])
            else:
                print("No teacher found with that code.")

        elif choice == 4:
            cursor.execute("SELECT TCode, Name, Salary, Address, phone FROM teacher")
            rows = cursor.fetchall()
            print("The records of all teachers are:")
            print_table(["TCode", "Name", "Salary", "Address", "phone"], rows)

        elif choice == 5:
            tcode = get_int_input("Enter teacher's code whose salary you want to update: ")
            salary = get_int_input("Enter new salary: ")
            cursor.execute("UPDATE teacher SET Salary = %s WHERE TCode = %s", (salary, tcode))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data updated")
            else:
                print("No teacher found with that code.")

        elif choice == 6:
            break
        else:
            print("Invalid choice. Please try again.")


def course_menu(conn):
    """Handle Course details sub-menu."""
    cursor = conn.cursor()
    while True:
        print("*" * 71)
        print("1.Show all courses")
        print("2.Details of a particular course")
        print("3.Return to main menu")
        choice = get_int_input("Enter your choice: ")

        if choice == 1:
            cursor.execute("SELECT C_Id, C_Name, C_duration, C_Fees FROM courses")
            print_table(["C_Id", "C_Name", "C_duration", "C_Fees"], cursor.fetchall())

        elif choice == 2:
            cid = get_int_input("Course Id whose details you want to know: ")
            cursor.execute(
                "SELECT C_Id, C_Name, C_duration, C_Fees FROM courses WHERE C_Id = %s",
                (cid,),
            )
            row = cursor.fetchone()
            if row:
                print_table(["C_Id", "C_Name", "C_duration", "C_Fees"], [row])
            else:
                print("No course found with that Id.")

        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")


def fees_menu(conn):
    """Handle Fee structure sub-menu."""
    cursor = conn.cursor()
    while True:
        print("*" * 71)
        print("1.Add fees record")
        print("2.Display all fees records")
        print("3.Update fees records")
        print("4.Return to main menu")
        choice = get_int_input("Enter your choice: ")

        if choice == 1:
            roll_no = get_int_input("Enter roll no of student whose fees you want to enter: ")
            annual = get_int_input("Enter yearly fees: ")
            transport = get_int_input("Enter transportation fee: ")
            canteen = get_int_input("Enter canteen fee: ")
            total = get_int_input("Enter total fees: ")
            try:
                cursor.execute(
                    "INSERT INTO fees (Roll_no, Annual_fees, Transportation_fee, Canteen_fee, Total_fee) "
                    "VALUES (%s, %s, %s, %s, %s)",
                    (roll_no, annual, transport, canteen, total),
                )
                conn.commit()
                print("Data entered successfully")
            except Error as err:
                print(f"Database error: {err}")

        elif choice == 2:
            cursor.execute(
                "SELECT Roll_no, Annual_fees, Transportation_fee, Canteen_fee, Total_fee FROM fees"
            )
            rows = cursor.fetchall()
            print_table(
                ["Roll_no", "Annual_fees", "Transportation_fee", "Canteen_fee", "Total_fee"],
                rows,
            )

        elif choice == 3:
            roll_no = get_int_input("Enter roll no of student whose fees you want to update: ")
            annual = get_int_input("Enter yearly fees: ")
            transport = get_int_input("Enter transportation fee: ")
            canteen = get_int_input("Enter canteen fee: ")
            total = get_int_input("Enter total fees: ")
            cursor.execute(
                "UPDATE fees SET Annual_fees = %s, Transportation_fee = %s, Canteen_fee = %s, Total_fee = %s "
                "WHERE Roll_no = %s",
                (annual, transport, canteen, total, roll_no),
            )
            conn.commit()
            if cursor.rowcount > 0:
                print("Data updated")
            else:
                print("No fees record found for that Roll No.")

        elif choice == 4:
            break
        else:
            print("Invalid choice. Please try again.")


def library_menu(conn):
    """Handle Library sub-menu."""
    cursor = conn.cursor()
    while True:
        print("*" * 71)
        print("1.Add Book")
        print("2.Remove book")
        print("3.Display books")
        print("4.Return to main menu")
        choice = get_int_input("Enter your choice: ")

        if choice == 1:
            book_id = get_int_input("Enter book Id: ")
            book_name = input("Enter book name: ").strip()
            author_name = input("Enter author name: ").strip()
            publisher = input("Enter publisher name: ").strip()
            try:
                cursor.execute(
                    "INSERT INTO library (Book_id, Book_name, Author_name, publisher) VALUES (%s, %s, %s, %s)",
                    (book_id, book_name, author_name, publisher),
                )
                conn.commit()
                print("Entered data successfully")
            except Error as err:
                print(f"Database error: {err}")

        elif choice == 2:
            book_id = get_int_input("Enter book id whose record you want to delete: ")
            cursor.execute("DELETE FROM library WHERE Book_id = %s", (book_id,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data updated")
            else:
                print("No book found with that Id.")

        elif choice == 3:
            cursor.execute("SELECT Book_id, Book_name, Author_name, publisher FROM library")
            rows = cursor.fetchall()
            print_table(["Book_id", "Book_name", "Author_name", "publisher"], rows)

        elif choice == 4:
            break
        else:
            print("Invalid choice. Please try again.")


def display_canteen_menu():
    """Display the weekly Canteen menu."""
    for day, items in CANTEEN_MENU:
        print(f"{day:<9} --> {items}")


def main():
    """Run the College Management System CLI."""
    try:
        initialize_database()
        conn = connect_db()
    except Error as err:
        print(f"Failed to connect to MySQL: {err}")
        print(
            "Tip: Make sure MySQL is running and set MYSQL_HOST, MYSQL_USER, "
            "MYSQL_PASSWORD if your credentials differ from root with empty password."
        )
        sys.exit(1)

    try:
        while True:
            print("*" * 24 + " AIMS COLLEGE DURGAPUR " + "*" * 24)
            print("*" * 71)
            print("1.Student details")
            print("2.Teacher details")
            print("3.Course details")
            print("4.Fee structure")
            print("5.Library")
            print("6.Display Canteen menu")
            print("7.Exit")
            choice = get_int_input("Enter your choice: ")

            if choice == 1:
                student_menu(conn)
            elif choice == 2:
                teacher_menu(conn)
            elif choice == 3:
                course_menu(conn)
            elif choice == 4:
                fees_menu(conn)
            elif choice == 5:
                library_menu(conn)
            elif choice == 6:
                display_canteen_menu()
            elif choice == 7:
                print("THANK YOU!!")
                print("*" * 71)
                break
            else:
                print("Invalid choice. Please try again.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
