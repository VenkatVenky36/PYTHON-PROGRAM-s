import json
import os
from datetime import datetime

def register_student():
    """Register a new student with their details"""
    print("\n" + "="*60)
    print("           REGISTER NEW STUDENT")
    print("="*60)
    
    # Get student details
    roll_number = input("\nEnter Roll Number: ").strip()
    
    # Check if roll number already exists
    if os.path.exists("students.txt"):
        with open("students.txt", "r") as f:
            for line in f:
                student = json.loads(line.strip())
                if student["rollno"] == roll_number:
                    print(f"\n❌ Error: Roll Number '{roll_number}' already exists!")
                    print(f"   Student Name: {student['name']}")
                    print("   Please use a different roll number or update the existing student.")
                    return
    
    name = input("Enter Name: ").strip()
    course = input("Enter Course: ").strip()
    year = input("Enter Year: ").strip()
    section = input("Enter Section: ").strip()
    
    # Get and validate date of birth
    while True:
        dob = input("Enter Date of Birth (dd-mm-yyyy): ").strip()
        try:
            # Validate date format
            datetime.strptime(dob, "%d-%m-%Y")
            break
        except ValueError:
            print("❌ Invalid date format! Please use dd-mm-yyyy format (e.g., 23-09-2002)")
    
    promise_distribution = input("Enter Promise Distribution: ").strip()
    
    # Create student dictionary
    student = {
        "rollno": roll_number,
        "name": name,
        "course": course,
        "year": year,
        "section": section,
        "dob": dob,
        "promise": promise_distribution
    }
    
    # Save to students.txt file using json.dumps()
    try:
        with open("students.txt", "a") as f:
            f.write(json.dumps(student) + "\n")
        print("\n✅ Student registered successfully!")
        print(f"   Record saved for: {name} (Roll No: {roll_number})")
    except Exception as e:
        print(f"\n❌ Error saving student record: {e}")


def update_student():
    """Update an existing student's details"""
    print("\n" + "="*60)
    print("           UPDATE STUDENT DETAILS")
    print("="*60)
    
    # Check if students.txt exists
    if not os.path.exists("students.txt"):
        print("\n❌ No student records found!")
        print("   Please register students first.")
        return
    
    # Get roll number to update
    roll_number = input("\nEnter Roll Number to update: ").strip()
    
    # Read all students
    students = []
    student_found = False
    student_index = -1
    
    try:
        with open("students.txt", "r") as f:
            for line in f:
                student = json.loads(line.strip())
                students.append(student)
                if student["rollno"] == roll_number:
                    student_found = True
                    student_index = len(students) - 1
    except Exception as e:
        print(f"\n❌ Error reading student records: {e}")
        return
    
    # Check if student exists
    if not student_found:
        print(f"\n❌ Student with Roll Number '{roll_number}' not found!")
        return
    
    # Display current details
    old_student = students[student_index]
    print("\n📋 Current Student Details:")
    print("="*60)
    print(f"   Roll Number        : {old_student['rollno']}")
    print(f"   Name               : {old_student['name']}")
    print(f"   Course             : {old_student['course']}")
    print(f"   Year               : {old_student['year']}")
    print(f"   Section            : {old_student['section']}")
    print(f"   Date of Birth      : {old_student['dob']}")
    print(f"   Promise            : {old_student['promise']}")
    print("="*60)
    
    # Ask what to update
    print("\n🔄 What would you like to update?")
    print("   1. Name")
    print("   2. Course")
    print("   3. Year")
    print("   4. Section")
    print("   5. Date of Birth")
    print("   6. Promise Distribution")
    print("   7. Update All Fields")
    print("   8. Cancel (Go Back)")
    
    choice = input("\nEnter your choice (1-8): ").strip()
    
    # Update based on choice
    updated_student = old_student.copy()
    
    if choice == "1":
        updated_student["name"] = input("Enter New Name: ").strip()
    elif choice == "2":
        updated_student["course"] = input("Enter New Course: ").strip()
    elif choice == "3":
        updated_student["year"] = input("Enter New Year: ").strip()
    elif choice == "4":
        updated_student["section"] = input("Enter New Section: ").strip()
    elif choice == "5":
        while True:
            dob = input("Enter New Date of Birth (dd-mm-yyyy): ").strip()
            try:
                datetime.strptime(dob, "%d-%m-%Y")
                updated_student["dob"] = dob
                break
            except ValueError:
                print("❌ Invalid date format! Please use dd-mm-yyyy format")
    elif choice == "6":
        updated_student["promise"] = input("Enter New Promise Distribution: ").strip()
    elif choice == "7":
        print("\n📝 Enter new details for all fields:")
        updated_student["name"] = input("Enter Name: ").strip()
        updated_student["course"] = input("Enter Course: ").strip()
        updated_student["year"] = input("Enter Year: ").strip()
        updated_student["section"] = input("Enter Section: ").strip()
        while True:
            dob = input("Enter Date of Birth (dd-mm-yyyy): ").strip()
            try:
                datetime.strptime(dob, "%d-%m-%Y")
                updated_student["dob"] = dob
                break
            except ValueError:
                print("❌ Invalid date format! Please use dd-mm-yyyy format")
        updated_student["promise"] = input("Enter Promise Distribution: ").strip()
    elif choice == "8":
        print("\n🔙 Update cancelled. No changes made.")
        return
    else:
        print("\n❌ Invalid choice! No changes made.")
        return
    
    # Update the student in the list
    students[student_index] = updated_student
    
    # Write all students back to file
    try:
        with open("students.txt", "w") as f:
            for student in students:
                f.write(json.dumps(student) + "\n")
        
        print("\n✅ Student details updated successfully!")
        print("\n📋 Updated Student Details:")
        print("="*60)
        print(f"   Roll Number        : {updated_student['rollno']}")
        print(f"   Name               : {updated_student['name']}")
        print(f"   Course             : {updated_student['course']}")
        print(f"   Year               : {updated_student['year']}")
        print(f"   Section            : {updated_student['section']}")
        print(f"   Date of Birth      : {updated_student['dob']}")
        print(f"   Promise            : {updated_student['promise']}")
        print("="*60)
    except Exception as e:
        print(f"\n❌ Error updating student record: {e}")


def delete_student():
    """Delete an existing student's record"""
    print("\n" + "="*60)
    print("           DELETE STUDENT RECORD")
    print("="*60)
    
    # Check if students.txt exists
    if not os.path.exists("students.txt"):
        print("\n❌ No student records found!")
        print("   Please register students first.")
        return
    
    # Get roll number to delete
    roll_number = input("\nEnter Roll Number to delete: ").strip()
    
    # Read all students
    students = []
    student_found = False
    student_to_delete = None
    
    try:
        with open("students.txt", "r") as f:
            for line in f:
                student = json.loads(line.strip())
                if student["rollno"] == roll_number:
                    student_found = True
                    student_to_delete = student
                else:
                    students.append(student)
    except Exception as e:
        print(f"\n❌ Error reading student records: {e}")
        return
    
    # Check if student exists
    if not student_found:
        print(f"\n❌ Student with Roll Number '{roll_number}' not found!")
        return
    
    # Display student details before deletion
    print("\n⚠️  WARNING: You are about to delete the following student:")
    print("="*60)
    print(f"   Roll Number        : {student_to_delete['rollno']}")
    print(f"   Name               : {student_to_delete['name']}")
    print(f"   Course             : {student_to_delete['course']}")
    print(f"   Year               : {student_to_delete['year']}")
    print(f"   Section            : {student_to_delete['section']}")
    print(f"   Date of Birth      : {student_to_delete['dob']}")
    print(f"   Promise            : {student_to_delete['promise']}")
    print("="*60)
    
    # Confirmation
    print("\n⚠️  This action CANNOT be undone!")
    confirm = input("Are you sure you want to delete this student? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        try:
            # Write all students except the deleted one back to file
            with open("students.txt", "w") as f:
                for student in students:
                    f.write(json.dumps(student) + "\n")
            
            print("\n✅ Student record deleted successfully!")
            print(f"   Deleted: {student_to_delete['name']} (Roll No: {roll_number})")
            print(f"   Remaining students: {len(students)}")
        except Exception as e:
            print(f"\n❌ Error deleting student record: {e}")
    else:
        print("\n🔙 Deletion cancelled. No changes made.")


def check_todays_birthdays():
    """Check and display students whose birthday is today"""
    print("\n" + "="*60)
    print("           CHECK TODAY'S BIRTHDAYS")
    print("="*60)
    
    # Check if students.txt exists
    if not os.path.exists("students.txt"):
        print("\n❌ No student records found!")
        print("   Please register students first.")
        return
    
    # Get today's date
    today = datetime.now()
    today_day_month = today.strftime("%d-%m")  # Format: "23-09"
    today_full = today.strftime("%d-%m-%Y")     # Format: "23-09-2025"
    
    birthday_students = []
    
    # Read all student records from students.txt
    try:
        with open("students.txt", "r") as f:
            for line in f:
                # Convert string back to dictionary using json.loads()
                student = json.loads(line.strip())
                
                # Extract day and month from DOB (dob[5] gives "23-09" from "23-09-2002")
                dob = student["dob"]
                dob_day_month = dob[:5]  # Gets "23-09" from "23-09-2002"
                
                # Compare with today's date (day and month only)
                if dob_day_month == today_day_month:
                    birthday_students.append(student)
    except Exception as e:
        print(f"\n❌ Error reading student records: {e}")
        return
    
    # Display results
    if birthday_students:
        print(f"\n🎉 BIRTHDAY STUDENTS TODAY ({today_full}):\n")
        print("="*60)
        
        for i, student in enumerate(birthday_students, 1):
            print(f"\n🎂 Student #{i}")
            print(f"   Roll Number        : {student['rollno']}")
            print(f"   Name               : {student['name']}")
            print(f"   Course             : {student['course']}")
            print(f"   Year               : {student['year']}")
            print(f"   Section            : {student['section']}")
            print(f"   Date of Birth      : {student['dob']}")
            print(f"   Promise            : {student['promise']}")
            print("-" * 60)
        
        # Save birthday students to a new file named as today's date
        birthday_filename = today_full + ".txt"
        try:
            with open(birthday_filename, "w") as f:
                for student in birthday_students:
                    f.write(json.dumps(student) + "\n")
            print(f"\n✅ Birthday records saved to: {birthday_filename}")
            print(f"   Total students with birthday today: {len(birthday_students)}")
        except Exception as e:
            print(f"\n❌ Error saving birthday file: {e}")
    else:
        print(f"\n📅 No Birthdays Today ({today_full})")
        print("   No students have their birthday today.")


def display_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("       STUDENT BIRTHDAY MANAGEMENT SYSTEM")
    print("="*60)
    print("\n   MENU OPTIONS:")
    print("   1. Register New Student")
    print("   2. Update Student Details")
    print("   3. Delete Student Record")
    print("   4. Check Today's Birthdays")
    print("   5. Exit the Program")
    print("\n" + "="*60)


def main():
    """Main program loop"""
    print("\n" + "🎓"*30)
    print("   WELCOME TO STUDENT BIRTHDAY MANAGEMENT SYSTEM")
    print("🎓"*30)
    
    while True:
        display_menu()
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            register_student()
        elif choice == "2":
            update_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            check_todays_birthdays()
        elif choice == "5":
            print("\n" + "="*60)
            print("   👋 Thank you for using the system!")
            print("   💾 All records are safely stored in students.txt")
            print("   🎉 Have a great day!")
            print("="*60 + "\n")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1, 2, 3, 4, or 5.")
        
        input("\n⏸️  Press Enter to continue...")


if __name__ == "__main__":
    main()