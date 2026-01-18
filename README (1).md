# Dataset Management and Basic Analysis System

## Project Overview
This project is a Python-based application designed to demonstrate core programming concepts, including file handling, error handling, functions, loops, conditional statements, sets, and object-oriented programming (OOP). The system reads numerical and categorical data from files, performs basic statistical analysis, and saves the results to a report file.

The project is suitable for academic purposes, particularly for introductory Python programming courses.

---

## Features
- Reads numerical data from a text file
- Reads categorical data from a text file
- Handles file-not-found and empty-file errors
- Ignores invalid (non-numeric) values gracefully
- Computes total, average, minimum, and maximum values
- Evaluates performance based on a user-defined threshold
- Extracts unique categorical values using a set
- Saves analysis results to a report file
- Uses Object-Oriented Programming principles

---

## Project Structure
```
project_directory/
│
├── main.py
├── numerical.txt
├── categories.txt
├── report.txt
└── README.md
```

---

## Input Files

### Numerical Data File (`numerical.txt`)
- Contains numerical values
- One value per line
- Example:
```
45
60
78
90
55
```

### Categorical Data File (`categories.txt`)
- Contains categorical values
- One category per line
- Example:
```
Math
English
Science
Math
Biology
```

---

## How the Program Works
1. Loads numerical and categorical data from files
2. Validates file existence and content
3. Processes numerical values and calculates statistics
4. Determines performance based on the average and threshold
5. Extracts unique categories
6. Displays results in the terminal
7. Saves results to a report file

---

## Usage Instructions

1. Ensure Python 3 is installed on your system
2. Place numerical.txt and categories.txt in the project directory
3. Run the program using:
```
python dataset_management.py
```
4. View results in the terminal and in the generated report.txt file

---

## Output
The program outputs:
- Total of numerical values
- Average value
- Minimum and maximum values
- Performance evaluation
- Number of unique categories

The same information is saved in `report.txt`.

---

## Error Handling
- Displays an error message if a file does not exist
- Displays an error message if a file is empty
- Skips invalid numerical values without stopping execution

---

## Programming Concepts Demonstrated
- Variables and data types
- File handling (read/write)
- Exception handling
- Functions and loops
- Conditional statements
- Sets
- Object-Oriented Programming (classes and methods)

---

## Author
Rofiah mahmud

## Academic Use
This project is intended for educational and learning purposes.
