def check_exam_eligibility(attendance_list):
    total_classes = len(attendance_list)
    present_days = 0

    # Loop to count present days
    for day in attendance_list:
        if day == 1:
            present_days += 1

    # Calculate attendance percentage
    attendance_percentage = (present_days / total_classes) * 100

    # Check eligibility
    if attendance_percentage >= 75:
        status = "Eligible"
    else:
        status = "Not Eligible"

    print(f"Attendance Percentage: {attendance_percentage}")
    print(f"Exam Eligibility: {status}")


# Example usage
attendance_record = [1, 1, 0, 1, 1, 1, 1, 0, 1, 1]
check_exam_eligibility(attendance_record)