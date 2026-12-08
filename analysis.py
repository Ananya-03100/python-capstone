from collections import defaultdict


def student_attendance_summary(tracker):
    summary = {}
    for student_id, records in tracker.attendance.items():
        total = len(records)
        present = sum(1 for row in records if row["Status"] == "Present")
        percentage = (present / total * 100) if total else 0
        name = tracker.students[student_id].name
        summary[student_id] = {
            "name": name,
            "present": present,
            "total": total,
            "percentage": percentage
        }
    return summary


def get_defaulters(tracker, limit=75):
    summary = student_attendance_summary(tracker)
    return {
        student_id: data
        for student_id, data in summary.items()
        if data["total"] > 0 and data["percentage"] < limit
    }


def subject_attendance_summary(tracker):
    totals = defaultdict(lambda: {"present": 0, "total": 0})
    for record in tracker.get_all_records():
        subject = record["Subject"]
        totals[subject]["total"] += 1
        if record["Status"] == "Present":
            totals[subject]["present"] += 1

    result = {}
    for subject, data in totals.items():
        result[subject] = (
            data["present"] / data["total"] * 100 if data["total"] else 0
        )
    return result


def daily_attendance_summary(tracker):
    totals = defaultdict(lambda: {"present": 0, "total": 0})
    for record in tracker.get_all_records():
        day = record["Date"]
        totals[day]["total"] += 1
        if record["Status"] == "Present":
            totals[day]["present"] += 1

    dates = sorted(totals)
    percentages = [
        totals[day]["present"] / totals[day]["total"] * 100
        for day in dates
    ]
    return dates, percentages


def show_charts(tracker):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Charts need Matplotlib. Install it using: py -m pip install matplotlib")
        return

    subject_data = subject_attendance_summary(tracker)
    if subject_data:
        plt.figure(figsize=(9, 5))
        plt.bar(subject_data.keys(), subject_data.values())
        plt.title("Attendance Percentage by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Attendance (%)")
        plt.xticks(rotation=25, ha="right")
        plt.ylim(0, 100)
        plt.tight_layout()

    dates, percentages = daily_attendance_summary(tracker)
    if dates:
        plt.figure(figsize=(9, 5))
        plt.plot(dates, percentages, marker="o")
        plt.title("Day-wise Attendance Trend")
        plt.xlabel("Date")
        plt.ylabel("Attendance (%)")
        plt.xticks(rotation=30, ha="right")
        plt.ylim(0, 100)
        plt.tight_layout()

    if subject_data or dates:
        plt.show()
    else:
        print("No attendance data is available to plot.")
