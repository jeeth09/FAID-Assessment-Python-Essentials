
import csv
import json
import requests
import os


# 1. Calculate total, average and grade
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    return total, round(average, 2), grade


# 2. Read student records from CSV
def read_students(filename):

    students = []

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            student = {
                "student_id": int(row["student_id"]),
                "name": row["name"],
                "marks": [
                    int(row["python"]),
                    int(row["maths"]),
                    int(row["english"])
                ]
            }

            students.append(student)

    return students


# 3. Fetch supplementary information using API
def fetch_supplementary_data():

    url = "https://jsonplaceholder.typicode.com/users"

    try:

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        supplementary = {}

        for user in data:

            supplementary[str(user["id"])] = {
                "email": user["email"],
                "city": user["address"]["city"]
            }

        print("Supplementary data fetched from API.")

        return supplementary

    except requests.RequestException:

        print("API unavailable. Using local JSON file.")

        with open("data/supplementary.json", "r") as file:
            return json.load(file)


# 4. Combine student and supplementary information
def process_students(students, supplementary):

    results = []

    for student in students:

        total, average, grade = calculate_result(
            student["marks"]
        )

        student_id = str(student["student_id"])

        result = {
            "student_id": student["student_id"],
            "name": student["name"],
            "marks": student["marks"],
            "total": total,
            "average": average,
            "grade": grade,
            "supplementary_info": supplementary.get(
                student_id, {}
            )
        }

        results.append(result)

    return results


# 5. Save combined results into JSON
def save_results(results, filename):

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, "w") as file:

        json.dump(results, file, indent=4)

    print("\nResults successfully saved to", filename)


# 6. Main function
def main():

    students = read_students("data/students.csv")

    supplementary = fetch_supplementary_data()

    results = process_students(students, supplementary)

    print("\nSTUDENT RESULTS")
    print("-" * 65)

    for student in results:

        print(
            f"ID: {student['student_id']} | "
            f"Name: {student['name']} | "
            f"Total: {student['total']} | "
            f"Average: {student['average']} | "
            f"Grade: {student['grade']}"
        )

    save_results(
        results,
        "output/student_results.json"
    )


# 7. Program execution
if __name__ == "__main__":
    main()
