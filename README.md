# 🏦 ABC Bank Automation System (Python/Tkinter)
This is a desktop application developed using Python and Tkinter for basic bank account automation. It provides separate secure interfaces for Admin staff (for account management) and Customers (for transactions and details management), leveraging SQLite for local storage and email for credential delivery.

# 🧑‍💼 Admin Panel
- Open Account: Create new customer accounts by collecting necessary details (Name, ACN, Adhar, PAN, Email, Mobile, Address, DOB).

- Automated Credentials: New ACNs are generated automatically, and temporary passwords are created and sent to the customer's email.

- Close Account: Securely close existing accounts after OTP verification sent to the customer's email (requires zero balance).

- View Account: Look up and view detailed information for any customer account.

# 👤 Customer Panel
- View Details: See personal and account information (Balance, ACN, Open Date, etc.).

- Edit Details: Update personal information and change account password.

- Deposit Funds: Add funds to the account.

- Withdraw Funds: Remove funds from the account (with insufficient balance check).

- Transfer Funds: Send money to another bank ACN (with checks for existence and sufficient balance).

- View History: Access a full list of all debit and credit transactions.

# 🛠️ Prerequisites and Setup
To run this application, you must have Python installed along with several necessary libraries.

1. Libraries
Install the required Python packages using pip:

pip install Pillow tkcalendar

Note: The application also relies on local modules like generator.py (for ACN, password, OTP, and captcha generation) and mailing.py (for email functionality). Ensure these files are present alongside the main application script.

2. Database
The application uses an SQLite database (bank.sqlite). This database is initialized automatically via the generator.generate_tables() call at the start of the script.

3. Running the Application
Execute the main Python script:

python your_main_script_name.py 
# Assuming your main file is bank_app.py or similar

# 🔑 Application Workflow (Admin & Customer)
The application follows a standard security and onboarding process:

## Step 1: Admin Login (Initial Setup)
To access the administrative functions and create the first customer, use the dedicated Admin credentials:

### User Type -> Admin

### Account No (ACN) -> -1

### Password -> Admin

## Step 2: Create a Customer Account (Admin Task)
After logging in as Admin, select the "Open Account" option.

Fill in all required customer details, ensuring a valid email address is provided.

Click "Create Account".

The system automatically generates a unique ACN and a temporary password and sends these credentials to the customer's provided email.

## Step 3: Customer Login
Log out of the Admin panel and return to the main login screen.

The customer logs in using the credentials they received via email:

User Type: Customer

Account No (ACN): (Received in email)

Password: (Received in email)

The customer will then have full access to their personal banking functions, including the ability to edit their details and change their temporary password
