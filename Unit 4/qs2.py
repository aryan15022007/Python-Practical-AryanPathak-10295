


import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

# Create CSV file

records = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Ravi", "IT", 72, "Pass"],
    [3, "Neha", "CSE", 90, "Pass"],
    [4, "Priya", "ECE", 65, "Pass"],
    [5, "Rahul", "IT", 45, "Fail"],
    [6, "Ankit", "CSE", 78, "Pass"],
    [7, "Pooja", "ECE", 88, "Pass"],
    [8, "Karan", "IT", 55, "Fail"],
    [9, "Simran", "CSE", 95, "Pass"],
    [10, "Mohit", "ECE", 80, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(records)


# Read CSV file

data = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        data.append(row)


# Summary statistics

scores = [row["Score"] for row in data]

print("Total Records:", len(data))
print("Mean:", mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

print("\nBranch-wise Count:")

groups = {}

for row in data:
    branch = row["Branch"]
    groups[branch] = groups.get(branch, 0) + 1

print(groups)


# Filter records

filtered = [
    row for row in data
    if row["Score"] >= 60
]


# Export JSON

with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)


# Export XML

root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        child = ET.SubElement(student, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)


# Export HTML

with open("students.html", "w") as file:
    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    table {
        border-collapse: collapse;
        width: 70%;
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
    <h2>Student Report</h2>
    <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th>
    <th>Score</th><th>Status</th></tr>
    """)

    for row in filtered:
        file.write(
            f"<tr><td>{row['ID']}</td>"
            f"<td>{row['Name']}</td>"
            f"<td>{row['Branch']}</td>"
            f"<td>{row['Score']}</td>"
            f"<td>{row['Status']}</td></tr>"
        )

    file.write("</table></body></html>")


print("\nETL Pipeline Completed.")
print("Files generated: students.json, students.xml, students.html")
