import csv
from pathlib import Path
from attendance import InvalidRollNumberError

CSV_FILE = Path(__file__).with_name("smart_attendance_sample.csv")
FIELDS = ["Student_ID", "Student_Name", "Subject", "Date", "Status"]


def load_attendance(tracker, filename=CSV_FILE):
    filename = Path(filename)
    if not filename.exists():
        print(f"CSV file not found: {filename}")
        return

    with filename.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            student_id = row["Student_ID"].strip()
            name = row["Student_Name"].strip()
            subject = row["Subject"].strip()

            if student_id not in tracker.students:
                tracker.add_student(student_id, name)
            tracker.add_course(subject)

            try:
                tracker.add_record(
                    student_id,
                    subject,
                    row["Date"].strip(),
                    row["Status"].strip()
                )
            except (InvalidRollNumberError, ValueError) as error:
                print("Skipped invalid CSV row:", error)


def save_attendance(tracker, filename=CSV_FILE):
    filename = Path(filename)
    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tracker.get_all_records())
