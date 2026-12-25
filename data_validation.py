
import csv
from database import connect_db

# Connect to MySQL
connection = connect_db()
cursor = connection.cursor()

# Fetch cleaned customer records
cursor.execute("SELECT * FROM cleaned_customers")
records = cursor.fetchall()

print("DATA VALIDATION REPORT")
print("----------------------")
print("Total Records to Validate:", len(records))

# CSV report location
report_path = "sample_data/validation_report.csv"

valid_count = 0
invalid_count = 0
report_data = []

# Validate each customer record
for row in records:

    customer_id, name, email, phone, city = row

    issues = []

    if not customer_id:
        issues.append("Missing Customer ID")

    if not name or name == "Unknown":
        issues.append("Missing Customer Name")

    if not email or email == "Unknown":
        issues.append("Missing Email")
    elif email == "Invalid":
        issues.append("Invalid Email")

    if not phone or phone == "Unknown":
        issues.append("Missing Phone")
    elif not phone.isdigit() or len(phone) != 10:
        issues.append("Invalid Phone")

    if not city or city == "Unknown":
        issues.append("Missing City")

    if issues:
        invalid_count += 1
        status = "INVALID"

        print(f"\nCustomer ID {customer_id}: INVALID")

        for issue in issues:
            print("-", issue)

    else:
        valid_count += 1
        status = "VALID"

        print(f"\nCustomer ID {customer_id}: VALID")

    # Store validation result
    report_data.append([
        customer_id,
        name,
        status,
        ", ".join(issues) if issues else "No Issues"
    ])

# Export results to CSV
with open(report_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Customer_ID",
        "Customer_Name",
        "Validation_Status",
        "Issues_Found"
    ])

    writer.writerows(report_data)

# Display summary
print("\nVALIDATION SUMMARY")
print("------------------")
print("Valid Records:", valid_count)
print("Invalid Records:", invalid_count)

print("\nCSV Report Generated Successfully!")
print("File Location:", report_path)

cursor.close()
connection.close()
