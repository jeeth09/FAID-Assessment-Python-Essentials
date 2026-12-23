# Python Essentials — Files, APIs & JSON

## 1. Aim

To develop a Python program that reads student records from a CSV file, calculates individual totals, averages and grades using functions, lists and dictionaries, fetches supplementary information from a public REST API, processes JSON data, and saves the combined results into a new JSON file.

## 2. Technologies Used

- Python 3
- CSV File Handling
- JSON
- Requests Library
- REST API

## 3. Project Structure

```text
Python_Essentials_Files_APIs_JSON/
│
├── data/
│   ├── students.csv
│   └── supplementary.json
│
├── output/
│   └── student_results.json
│
├── main.py
├── requirements.txt
└── README.md
```

## 4. Input Files

**students.csv:** Contains student IDs, names and marks in Python, Mathematics and English.

**supplementary.json:** Contains supplementary student information such as department and academic year. It is used as a fallback if the API is unavailable.

## 5. Python Concepts Used

- Functions
- Lists and Dictionaries
- Conditional Statements
- Loops
- CSV File Reading
- JSON Parsing and Writing
- Exception Handling
- REST API Requests

## 6. API Details

**API:** JSONPlaceholder

**Endpoint:** https://jsonplaceholder.typicode.com/users

The program fetches supplementary user information, including email addresses and city names, and matches the records using student IDs.

If the API request fails, the program reads supplementary information from the local JSON file.

## 7. Installation and Execution

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the program

```bash
python main.py
```

## 8. Output

The program calculates:

- Total marks for each student.
- Average marks.
- Grades based on average marks.
- Supplementary student information.

The combined results are saved in:

```text
output/student_results.json
```

## 9. Grade Criteria

| Average Marks | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

## 10. Conclusion

Successfully implemented a Python application using CSV file handling, functions, lists, dictionaries, REST API requests and JSON processing. The program calculates student results, retrieves supplementary information and stores the combined data in a JSON output file.