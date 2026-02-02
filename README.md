# Repository_15
🧪 Zen Portal Automation Testing
Python | Behave (BDD) | Selenium | Allure | Page Object Model

📌 Project Overview
This project automates the Zen Portal Login and Logout functionality using Python Behave BDD framework, Selenium WebDriver, Page Object Model (POM) design pattern, and Allure for HTML report generation.
The framework is designed following industry best practices with clear separation of concerns, reusable components, and readable BDD feature files.


🛠️ Tech Stack Used
Programming Language: Python
Automation Tool: Selenium WebDriver
BDD Framework: Behave
Design Pattern: Page Object Model (POM)
Reporting Tool: Allure Reports
IDE: PyCharm


📂 Project Structure

Repository_15/

│

├── features/

│   ├── login.feature

│   ├── environment.py

│   ├── __init__.py

│   └── steps/

│       ├── login_steps.py

│       └── __init__.py

│

├── Pages/

│   ├── login_page.py

│   └── __init__.py

│

├── utils/

│   ├── driver_factory.py

│   ├── config.py

│   └── __init__.py

│

├── allure-results/

├── allure-report/


└── README.md



✅ Test Scenarios Covered
The following scenarios are automated as per the requirement:
Successful Login
Unsuccessful Login (Invalid credentials)
Validation of Username and Password input fields
Validation of Submit/Login button
Validation of Logout functionality

All scenarios are written in Gherkin language using Behave feature files.

🧩 Framework Design
Page Object Model (POM)
All web elements and actions are maintained in login_page.py
Step definition files contain only business logic
Improves reusability and maintainability

🔹 Driver Factory
Centralized browser initialization
Supports scalability and clean driver management

🔹 Exception Handling
Selenium exceptions like NoSuchElementException are handled gracefully
Prevents test crashes and improves stability


📊 Allure Report Generation
🔧 Prerequisites
Ensure the following are installed:

pip install selenium
pip install behave
pip install allure-behave
pip install webdriver-manager

Ensure Allure CLI is installed and added to PATH:
allure --version


📌 Configuration
All environment-specific values such as:

Application URL
Valid & Invalid credentials


🧠 Key Highlights
✔ BDD implementation using Behave
✔ Page Object Model design
✔ Explicit waits for synchronization
✔ Selenium exception handling
✔ Clean and readable feature files
✔ Allure HTML report generation
✔ Scalable and maintainable framework


🧾 Conclusion
This project fulfills all the requirements mentioned in the task by implementing a robust automation framework using Python, Behave BDD, Selenium, POM, and Allure reporting.
It is designed to be easy to understand, extend, and maintain, following real-world automation standards.



