
# Data Cleaning and Validation Tool

## Project Overview
The Data Cleaning and Validation Tool is a Python-based application designed to clean, validate, and manage customer data using Python and MySQL.

The application identifies duplicate records, handles missing values, detects invalid email addresses, validates customer information, and generates validation reports.

## Technologies Used
- Python
- MySQL
- Tkinter
- Pandas (if used)
- Matplotlib
- CSV

## Project Features
1. Import customer data from CSV files.
2. Store raw customer data in MySQL.
3. Remove duplicate customer records.
4. Handle missing values by replacing them with "Unknown".
5. Identify invalid email addresses.
6. Maintain a cleaning activity log.
7. Validate customer records.
8. Generate validation reports in CSV format.
9. Export and open reports in Excel.
10. Display cleaned customer records.
11. Visualize data quality through an interactive dashboard.

## Database Structure

### 1. raw_customers
Stores original customer records imported from CSV.

### 2. cleaned_customers
Stores cleaned customer records after data processing.

### 3. cleaning_logs
Stores details of detected data issues and cleaning actions.

## Dashboard KPIs
- Total Customers: 9
- Valid Records: 4
- Invalid Records: 5
- Duplicate Records Removed: 1

## Dashboard Visualizations
- Valid vs Invalid Records – Pie Chart
- Data Cleaning Issues Analysis – Bar Chart

## Project Folder Structure

Data_Cleaning_Validation_Tool/
- sample_data/
  - customers.csv
  - validation_report.csv
- main.py
- database.py
- import_data.py
- data_cleaning.py
- data_validation.py
- user_interface.py
- dashboard.py
- view_data.py
- README.md

## How to Run the Project

1. Install Python.
2. Install MySQL Server.
3. Install required Python libraries:

```bash
pip install mysql-connector-python matplotlib
```

4. Create the MySQL database and required tables.
5. Configure database credentials in database.py.
6. Open the project folder in VS Code.
7. Run the application:

```bash
python user_interface.py
```

## Project Outcome

Successfully developed a Python and MySQL-based data cleaning and validation application with a graphical user interface, automated validation reports, and a data quality dashboard.

## Author
Python and SQL Project
