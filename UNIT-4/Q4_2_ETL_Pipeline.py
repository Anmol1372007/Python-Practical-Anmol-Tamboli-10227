
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 4
# Question No: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Student records
students = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 72, "Pass"],
    [3, "Rahul", "CSE", 45, "Fail"],
    [4, "Priya", "ECE", 90, "Pass"],
    [5, "Neha", "IT", 65, "Pass"],
    [6, "Rohit", "ECE", 55, "Fail"],
    [7, "Simran", "CSE", 78, "Pass"],
    [8, "Karan", "IT", 88, "Pass"],
    [9, "Meena", "ECE", 69, "Pass"],
    [10, "Arjun", "CSE", 95, "Pass"]
]

# Create CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Group records branch-wise
groups = {}

for student in records:
    branch = student["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(student["Score"])

# Calculate summary statistics
summary = {}

for branch, scores in groups.items():
    summary[branch] = {
        "mean": round(mean(scores), 2),
        "minimum": min(scores),
        "maximum": max(scores),
        "count": len(scores)
    }

# Filter students with score >= 60
qualified = []

for student in records:
    if student["Score"] >= 60:
        qualified.append(student)

# Export data to JSON
data = {
    "summary": summary,
    "qualified_students": qualified
}

with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

# Export data to XML
root = ET.Element("Students")

for student in qualified:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Create HTML report
html = """
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    background-color: #f2f2f2;
}
h2 {
    text-align: center;
    color: darkblue;
}
table {
    border-collapse: collapse;
    width: 80%;
    margin: auto;
    background-color: white;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Qualified Student Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in qualified:
    html += "<tr>"
    for value in student.values():
        html += f"<td>{value}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

# Display output
print("BRANCH-WISE SUMMARY")

for branch, stats in summary.items():
    print(branch, stats)

print("\nQualified Students:")

for student in qualified:
    print(student["Name"], student["Score"])

print("\nCSV, JSON, XML and HTML files created successfully!")
