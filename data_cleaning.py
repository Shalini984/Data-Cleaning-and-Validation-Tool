
from database import connect_db

connection = connect_db()
cursor = connection.cursor()

# Prevent duplicate insertion on repeated runs
cursor.execute("SELECT COUNT(*) FROM cleaned_customers")
existing_count = cursor.fetchone()[0]

if existing_count > 0:
    print("Cleaned data already exists. Skipping cleaning.")
else:
    cursor.execute("SELECT * FROM raw_customers")
    records = cursor.fetchall()

    seen_ids = set()
    cleaned_count = 0
    duplicate_count = 0

    def log_issue(customer_id, issue_type, original_value, updated_value, action):
        query = """
        INSERT INTO cleaning_logs
        (Customer_ID, Issue_Type, Original_Value, Updated_Value, Action_Taken)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            customer_id,
            issue_type,
            str(original_value),
            str(updated_value),
            action
        ))

    for row in records:

        customer_id, name, email, phone, city = row

        # Remove duplicate Customer IDs
        if customer_id in seen_ids:
            duplicate_count += 1
            log_issue(customer_id, "Duplicate Customer ID",
                      customer_id, "Removed", "Skipped duplicate record")
            continue

        seen_ids.add(customer_id)

        # Handle missing name
        if not name:
            log_issue(customer_id, "Missing Name", name,
                      "Unknown", "Replaced missing name")
            name = "Unknown"

        # Handle missing email
        if not email:
            log_issue(customer_id, "Missing Email", email,
                      "Unknown", "Replaced missing email")
            email = "Unknown"

        # Handle missing phone
        if not phone:
            log_issue(customer_id, "Missing Phone", phone,
                      "Unknown", "Replaced missing phone")
            phone = "Unknown"

        # Handle missing city
        if not city:
            log_issue(customer_id, "Missing City", city,
                      "Unknown", "Replaced missing city")
            city = "Unknown"

        # Flag invalid email
        if email != "Unknown":
            if "@" not in email or "." not in email:
                log_issue(customer_id, "Invalid Email", email,
                          "Invalid", "Flagged invalid email")
                email = "Invalid"

        # Insert cleaned record
        query = """
        INSERT INTO cleaned_customers
        (Customer_ID, Customer_Name, Email, Phone, City)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (customer_id, name, email, phone, city))

        cleaned_count += 1

    connection.commit()

    print("Cleaning logs saved successfully!")
    print("DATA CLEANING COMPLETED")
    print("-----------------------")
    print("Cleaned Records:", cleaned_count)
    print("Duplicate Records Removed:", duplicate_count)

cursor.close()
connection.close()
