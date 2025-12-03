

import csv
import statistics

print("=======================================")
print("        Welcome to GradeBook Analyzer  ")
print("=======================================\n")
print("1. Manual Entry of Student Marks")
print("2. Load Marks from CSV File")
print()

choice = input("Enter your choice (1 or 2): ")

marks = {} 

if choice == "1":
    n = int(input("\nEnter number of students: "))

    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        score = float(input(f"Enter marks of {name}: "))
        marks[name] = score

elif choice == "2":
    filename = input("\nEnter CSV filename (example: marks.csv): ")

    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                name = row[0]
                score = float(row[1])
                marks[name] = score
        print("CSV File Loaded Successfully!\n")

    except FileNotFoundError:
        print("File not found!")
        exit()

else:
    print("Invalid Choice!")
    exit()

def calculate_average(data):
    return sum(data.values()) / len(data)

def calculate_median(data):
    return statistics.median(data.values())

def find_max_score(data):
    return max(data.values())

def find_min_score(data):
    return min(data.values())


average = calculate_average(marks)
median = calculate_median(marks)
maximum = find_max_score(marks)
minimum = find_min_score(marks)

grades = {}

for name, score in marks.items():
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    grades[name] = grade


grade_count = {"A":0, "B":0, "C":0, "D":0, "F":0}

for g in grades.values():
    grade_count[g] += 1


passed_students = [name for name, score in marks.items() if score >= 40]
failed_students = [name for name, score in marks.items() if score < 40]

print("\n================ Student Result Table ================\n")
print("Name\t\tMarks\t\tGrade")
print("------------------------------------------------------")

for name in marks:
    print(f"{name}\t\t{marks[name]}\t\t{grades[name]}")

print("------------------------------------------------------")

print("\n================ Statistical Summary ================\n")
print(f"Average Marks: {average:.2f}")
print(f"Median Marks: {median}")
print(f"Maximum Marks: {maximum}")
print(f"Minimum Marks: {minimum}")

print("\n================ Grade Distribution ================\n")
for grade, count in grade_count.items():
    print(f"{grade} : {count} students")

print("\n================ Pass / Fail Report ================\n")
print(f"Passed Students ({len(passed_students)}): {passed_students}")
print(f"Failed Students ({len(failed_students)}): {failed_students}")
save = input("\nDo you want to save final result to CSV? (yes/no): ").lower()

if save == "yes":
    with open("final_grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])
        for name in marks:
            writer.writerow([name, marks[name], grades[name]])

    print("Final grade table saved as final_grades.csv")
repeat = input("\nDo you want to run the analyzer again? (yes/no): ")

if repeat.lower() == "yes":
    print("\nPlease run the program again.")
else:
    print("\nThank you for using GradeBook Analyzer!")
