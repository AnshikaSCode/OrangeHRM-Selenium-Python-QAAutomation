# OrangeHRM Login Automation Framework

A Selenium Automation Framework built using **Python**, **Selenium WebDriver**, and **Pytest** to automate the Login module of the OrangeHRM Demo application.

The framework follows the **Page Object Model (POM)** design pattern and demonstrates reusable test automation practices, including data-driven testing, logging, and HTML report generation.

---

## 🚀 Tech Stack

- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- Page Object Model (POM)

---

## ✨ Features

- Valid Login Automation
- Invalid Login Automation
- Logout Automation
- Data-Driven Testing using Excel
- Reusable Driver Factory
- HTML Test Reports
- Logging Support

---

## 📂 Project Structure

```
OrangeHRM-QA-Automation/
│
├── pages/
│   ├── dashboard_page.py
│   ├── forgot_password_page.py
│   └── login_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_invalid_login.py
│   ├── test_logout.py
│   └── test_forgot_password.py
│
├── test_data/
│   └── login_data.xlsx
│
├── utils/
│   ├── driver_factory.py
│   ├── excel_reader.py
│   └── logger.py
│
├── reports/
├── logs/
├── images/
├── conftest.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📋 Automated Test Scenarios

- Valid Login
- Invalid Login
- Logout
- Data-Driven Login using Excel
- Forgot Password *(Skipped due to OrangeHRM demo site limitations)*

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/AnshikaSCode/OrangeHRM-QA-Automation.git
```

Navigate to the project directory:

```bash
cd OrangeHRM-QA-Automation
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Tests

Run all test cases:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Generate an HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## 📸 Test Execution

### Pytest Execution

> *(Add your terminal screenshot as `images/pytest_execution.png`)*

![Pytest Execution](images/pytest_execution.png)

---

### HTML Report

> *(Add a screenshot of the generated HTML report as `images/html_report.png`)*

![HTML Report](images/html_report.png)

---

## 🏗️ Framework Design

This framework follows the **Page Object Model (POM)** design pattern to improve:

- Code reusability
- Maintainability
- Scalability
- Separation of test logic and page elements

---

## 🔮 Future Enhancements

- Add Employee Automation
- Employee Search
- Employee Deletion
- Cross-Browser Testing
- Headless Execution
- CI/CD with GitHub Actions

---

## 👩‍💻 Author

**Anshika Srivastava**

B.Tech Computer Science Engineering

Aspiring QA Automation Engineer

- GitHub: https://github.com/AnshikaSCode
- LinkedIn: https://www.linkedin.com/in/anshika-srivastava-253512281/

---

⭐ If you found this project useful, consider giving it a star!