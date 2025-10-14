print("=== Student Enrollment System ===")
name = input("Enter student name: ")
address = input("Enter address: ")
age = int(input("Enter age: "))

courses = {
    "1": "BSIT",
    "2": "BSCS",
    "3": "BSECE"
}
print("\nAvailable Courses:")
for key, val in courses.items():
    print(f"{key}. {val}")

course_choice = input("Select course number: ")
course = courses.get(course_choice, "Unknown")

subjects = {
    "1": ("ADT", 3),
    "2": ("IAS", 4),
    "3": ("NAC", 3),
    "4": ("SAM", 3)
}

print("\nAvailable Subjects:")
for key, (sub, unit) in subjects.items():
    print(f"{key}. {sub} ({unit} units)")

selected = input("Enter subject numbers (comma-separated): ").split(",")
rate_per_unit = 500
total_units = sum(subjects[s.strip()][1] for s in selected if s.strip() in subjects)
total_payment = total_units * rate_per_unit

print("\n=== Enrollment Summary ===")
print(f"Name: {name}")
print(f"Address: {address}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Enrolled Subjects:")
for s in selected:
    s = s.strip()
    if s in subjects:
        print(f" - {subjects[s][0]} ({subjects[s][1]} units)")
print(f"Total Units: {total_units}")
print(f"Total Payment: ₱{total_payment}")

print("THANK YOU FOR ENROLLING!")
