import sqlite3


# Create the database and students table if they do not already exist
def create_database():
    # Connect to the SQLite database (creates it if it doesn't exist)
    connection = sqlite3.connect("students.db")

    # Create a cursor to execute SQL commands
    cursor = connection.cursor()

    # Create the students table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL
    )
    """)

    # Save changes to the database
    connection.commit()

    # Close the database connection
    connection.close()


# Display the main menu and handle the user's choices
def main():
    while True:
        print("\n========== Student Management System ==========")
        print("1. Add New Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        # Get the user's menu choice
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number between 1 and 6.")
            continue

        # Call the appropriate function
        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_student()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            print("Thank you for using the Student Management System!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Add a new student to the database
def add_student():
    # Get student information from the user
    name = input("Enter student's name: ")
    age = int(input("Enter student's age: "))

    # Connect to the database
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # Insert the student's details into the database
    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (name, age)
    )

    # Save changes
    connection.commit()

    # Close the connection
    connection.close()

    # Notify the user
    print("Student added successfully!")


# Display all students in the database
def view_students():
    # Connect to the database
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # Retrieve all student records
    cursor.execute("SELECT * FROM students")

    # Store the results
    students = cursor.fetchall()

    # Check if the table is empty
    if not students:
        print("No students found.")
    else:
        # Display each student
        for student in students:
            print(f"ID: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Age: {student[2]}")
            print("-" * 30)

    # Close the connection
    connection.close()


# Search for a student by name
def search_student():
    # Connect to the database
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # Ask the user for a student's name
    name = input("Enter student's name: ")

    # Search the database
    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

    # Retrieve the matching student
    student = cursor.fetchone()

    # Display the result
    if student:
        print(f"\nID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Age: {student[2]}")
    else:
        print("Student not found.")

    # Close the connection
    connection.close()


# Update an existing student's information
def update_student():
    # Connect to the database
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # Get the updated student information
    student_id = int(input("Enter student ID: "))
    new_name = input("Enter new name: ")
    new_age = int(input("Enter new age: "))

    # Update the student's record
    cursor.execute(
        """
        UPDATE students
        SET name = ?, age = ?
        WHERE id = ?
        """,
        (new_name, new_age, student_id)
    )

    # Save changes
    connection.commit()

    # Check if a record was updated
    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")

    # Close the connection
    connection.close()


# Delete a student from the database
def delete_student():
    # Connect to the database
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # Ask the user which student to delete
    student_id = int(input("Enter student ID: "))

    # Delete the student
    cursor.execute(
        """
        DELETE FROM students
        WHERE id = ?
        """,
        (student_id,)
    )

    # Save changes
    connection.commit()

    # Check if a student was deleted
    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

    # Close the connection
    connection.close()


# Start the application
create_database()
main()