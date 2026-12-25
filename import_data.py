
import csv
from database import connect_db

connection = connect_db()
cursor = connection.cursor()

# Check whether raw data already exists
cursor.execute("SELECT COUNT(*) FROM raw_customers")
existing_count = cursor.fetchone()[0]

if existing_count > 0:

    print("Raw customer data already exists.")
    print("Import skipped to prevent duplicate records.")

else:

    file_path = "sample_data/customers.csv"

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            customer_id = int(row["Customer_ID"])
            customer_name = row["Customer_Name"] or None
            email = row["Email"] or None
            phone = row["Phone"] or None
            city = row["City"] or None

            query = """
            INSERT INTO raw_customers
            (Customer_ID, Customer_Name, Email, Phone, City)
            VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(query, (
                customer_id,
                customer_name,
                email,
                phone,
                city
            ))

    connection.commit()

    print("Customer data imported successfully!")

cursor.close()
connection.close()
