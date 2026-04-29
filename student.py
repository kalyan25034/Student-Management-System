import json

# Load existing data from file
try:
    with open("students.json", "r") as f:
        students = json.load(f)
except:
    students = []

def save_data():
    with open("students.json", "w") as f:
        json.dump(students, f)

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    # ➕ Add Student
    if choice == "1":
        name = input("Enter name: ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")

        # check duplicate roll
        exists = False
        for s in students:
            if s["roll"] == roll:
                exists = True
                break

        if exists:
            print("Roll number already exists!")
        else:
            student = {
                "name": name,
                "roll": roll,
                "marks": marks
            }
            students.append(student)
            save_data()
            print("Student added successfully!")

    # 📋 View Students
    elif choice == "2":
        if not students:
            print("No students found")
        else:
            print("\nRoll | Name | Marks")
            for s in students:
                print(s["roll"], "|", s["name"], "|", s["marks"])

    # ✏️ Update Student
    elif choice == "3":
        roll = input("Enter roll to update: ")

        found = False
        for s in students:
            if s["roll"] == roll:
                s["name"] = input("Enter new name: ")
                s["marks"] = input("Enter new marks: ")
                save_data()
                print("Updated successfully!")
                found = True
                break

        if not found:
            print("Student not found")

    # ❌ Delete Student
    elif choice == "4":
        roll = input("Enter roll to delete: ")

        found = False
        for s in students:
            if s["roll"] == roll:
                students.remove(s)
                save_data()
                print("Deleted successfully!")
                found = True
                break

        if not found:
            print("Student not found")

    # 🔍 Search Student
    elif choice == "5":
        name = input("Enter name to search: ")
        found = False

        for s in students:
            if name.lower() in s["name"].lower():
                print(s["roll"], s["name"], s["marks"])
                found = True

        if not found:
            print("No matching student found")

    # 🚪 Exit
    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice")