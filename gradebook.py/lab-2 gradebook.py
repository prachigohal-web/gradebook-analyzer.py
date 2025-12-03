# ---------------------------------------------
# Author: Prachi Gohal
# Date: 24-11-2025
# Title: Gradebook Analyzer
# Description: This program allows the user to
#              analyze student grades either by
#              entering them manually or by
#              loading a CSV file.
# ---------------------------------------------

def show_menu():
    print("\nWelcome to Gradebook Analyzer!")
    print("Please choose an option:")
    print("1. Enter grades manually")
    print("2. Load grades from CSV file")
    print("3. Exit")


# Main program loop
while True:
    show_menu()
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        print("\nYou selected: Manual Grade Entry\n")
        # Manual grade entry will be written later
        break

    elif choice == "2":
        print("\nYou selected: Load CSV File\n")
        # CSV loading feature will be added later
        break

    elif choice == "3":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid input! Please choose 1, 2, or 3")
              
#------------------------------
# Student Marks Dictionary
# -----------------------------
marks=int(input("enter the no"))
marks_dict = {
    "alice":78,"bob":92}

def calculate_average(marks_dict):
    values = list(marks_dict.values())
    return sum(values) / len(values)

def calculate_median(marks_dict):
    values = sorted(marks_dict.values())
    n = len(values)
    if n % 2 == 1:
        return values[n // 2]
    else:
        return (values[n//2 - 1] + values[n//2]) / 2

def find_max_score(marks_dict):
    max_name = max(marks_dict, key=marks_dict.get)
    return max_name, marks_dict[max_name]

def find_min_score(marks_dict):
    min_name = min(marks_dict, key=marks_dict.get)
    return min_name, marks_dict[min_name]
# Function to assign letter grades
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Create dictionary for grade + pass/fail
results = {}
for name, score in marks.items():
    grade = get_grade(score)
    status = "Pass" if score >= 40 else "Fail"
    results[name] = {"Marks": score, "Grade": grade, "Status": status}

# Count pass and fail students
pass_count = 0
fail_count = 0

for info in results.values():
    if info["Status"] == "Pass":
        pass_count += 1
    else:
        fail_count += 1

# Output results
print("Student Report:")
for name, info in results.items():
    print(f"{name}: Marks = {info['Marks']}, Grade = {info['Grade']}, Status = {info['Status']}")

print("\nSummary:")
print(f"Total Pass Students: {pass_count}")
print(f"Total Fail Students: {fail_count}")

# ------------------------------
# Statistical Analysis
# ------------------------------

avg = calculate_average(marks_dict)
median = calculate_median(marks_dict)
max_name, max_val = find_max_score(marks_dict)
min_name, min_val = find_min_score(marks_dict)

print("\n----- MARKS ANALYSIS -----")
print("Average Score:", avg)
print("Median Score:", median)
print(f"Highest Score: {max_name} - {max_val}")
print(f"Lowest Score: {min_name} - {min_val}")
