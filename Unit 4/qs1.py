


from datetime import datetime
from collections import Counter



messages = [
    "Server started successfully",
    "User logged in",
    "Database connection established",
    "WARNING High memory usage",
    "ERROR Database connection failed",
    "INFO Server running",
    "User logged out",
    "WARNING Low disk space",
    "ERROR File not found",
    "INFO Request received",
    "INFO Request completed",
    "WARNING Slow response",
    "ERROR Connection timeout",
    "INFO Backup started",
    "INFO Backup completed",
    "WARNING CPU usage high",
    "ERROR Service unavailable",
    "INFO User registered",
    "INFO Data saved",
    "ERROR Access denied"
]

with open("server.log", "w") as file:
    for i, message in enumerate(messages):
        if "ERROR" in message:
            level = "ERROR"
        elif "WARNING" in message:
            level = "WARNING"
        else:
            level = "INFO"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} {level} {message}\n")


# Read and analyze log file

with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_chars = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

words = []

for line in lines:
    total_words += len(line.split())
    total_chars += len(line)

    for level in severity:
        if level in line:
            severity[level] += 1
            break

    words.extend(line.split())

word_count = Counter(
    word.lower().strip(".,:;!?")
    for word in words
)

top_words = word_count.most_common(5)


# Generate report

with open("report.txt", "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("==========================\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_chars}\n")

    file.write("\nSeverity Count:\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(f"{word}: {count}\n")


# Append audit log

with open("audit.txt", "a") as file:
    file.write(
        "Execution Time: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

print("Log analysis completed.")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_chars)
print("Severity:", severity)
print("Top 5 Words:", top_words)
print("Report saved in report.txt")
