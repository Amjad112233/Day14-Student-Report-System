import csv

students =  []

print("\nStudent Report System")


while True:
    try:
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        if marks < 0 or marks > 100:
            print("Invalid marks! Must be between 0 to 100.")
            continue
## Grade logic
        if marks >= 85:
            grade = "A"
        elif marks >= 70:
            grade = "B"
        elif marks >= 60:
            grade = "C"
        elif marks >= 40:
            grade = "D"
        else:
            grade = "Fail"
        
        students.append([name, marks, grade])

        choice = input("Add another student? (yes/no)")
        if choice.lower() != "yes":
            break
    except ValueError:
        print("Invalid input! Please enter correct data.")
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
        break

## Save to CSV
with open("student_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Marks", "Grade"])
    writer.writerows(students)

print ("Report saved successfully!")