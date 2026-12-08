from datetime import date
from attendance import AttendanceTracker, InvalidRollNumberError
from storage import load_attendance, save_attendance
from analysis import (
    student_attendance_summary,
    get_defaulters,
    show_charts
)


def display_students(tracker):
    print("\n--- Student List ---")
    for student in tracker.students.values():
        print(student)


def display_summary(tracker):
    print("\n--- Attendance Percentage per Student ---")
    summary = student_attendance_summary(tracker)
    for student_id, data in summary.items():
        print(
            f"{student_id} | {data['name']} | "
            f"{data['present']}/{data['total']} classes | "
            f"{data['percentage']:.2f}%"
        )


def display_defaulters(tracker):
    print("\n--- Defaulters (Below 75%) ---")
    defaulters = get_defaulters(tracker)
    if not defaulters:
        print("No defaulters found.")
        return

    for student_id, data in defaulters.items():
        print(
            f"{student_id} | {data['name']} | "
            f"{data['percentage']:.2f}%"
        )


def mark_attendance(tracker):
    print("\n--- Mark Attendance ---")
    student_id = input("Enter Student ID: ").strip()
    subject = input("Enter subject: ").strip()
    class_date = input(
        f"Enter date (YYYY-MM-DD) or press Enter for {date.today()}: "
    ).strip()
    if not class_date:
        class_date = date.today().isoformat()

    status = input("Enter status (Present/Absent): ").strip()

    try:
        tracker.add_record(student_id, subject, class_date, status)
        tracker.add_course(subject)
        save_attendance(tracker)
        print("Attendance saved successfully.")
    except InvalidRollNumberError as error:
        print(error)
    except ValueError as error:
        print(error)


def main():
    tracker = AttendanceTracker()
    load_attendance(tracker)

    print("================================")
    print("     SMART ATTENDANCE TRACKER")
    print("================================")

    while True:
        print("\n1. View students")
        print("2. Mark/update attendance")
        print("3. View attendance percentage")
        print("4. View defaulter list (below 75%)")
        print("5. Display attendance charts")
        print("6. Save and exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            display_students(tracker)
        elif choice == "2":
            mark_attendance(tracker)
        elif choice == "3":
            display_summary(tracker)
        elif choice == "4":
            display_defaulters(tracker)
        elif choice == "5":
            show_charts(tracker)
        elif choice == "6":
            save_attendance(tracker)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
