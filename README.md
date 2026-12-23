# Python Automation Testing – Selenium & Pytest

## 📌 Project Overview

This repository contains Python-based automation testing programs using Selenium WebDriver, Pytest, and Excel for data-driven testing.

The project focuses on automating web application testing, validating login functionality, performing end-to-end e-commerce workflows, and exploring basic API testing using Python Requests.

## 🎯 Objectives

- Automate web application testing using Selenium WebDriver.
- Perform data-driven testing using Excel.
- Implement test cases using Pytest.
- Validate login functionality with multiple credentials.
- Automate the complete e-commerce checkout process.
- Understand basic REST API testing using Python Requests.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium | Web automation |
| Pytest | Test execution framework |
| OpenPyXL | Reading Excel test data |
| Requests | API testing |
| Chrome WebDriver | Browser automation |
| Excel | Test data management |

## 📂 Project Structure

```text
Python-Automation-Testing/
│
├── app.py
│   └── Selenium automation and Pytest test cases
│
├── BasicMethods.py
│   └── Basic API testing examples
│
├── Book1.xlsx
│   ├── Login - Login credentials
│   └── Sheet2 - Customer information
│
├── README.md
│
└── requirements.txt
```

## 🚀 Features

### 1. Selenium Web Automation

Automates the SauceDemo e-commerce website.

Website: https://www.saucedemo.com/

The automation covers:

- Opening the website.
- Entering login credentials.
- Validating successful and unsuccessful login attempts.
- Adding products to the shopping cart.
- Opening the cart.
- Continuing shopping.
- Proceeding to checkout.
- Entering customer details.
- Completing the order.
- Returning to the home page.
- Logging out successfully.

### 2. Data-Driven Testing Using Excel

Uses the OpenPyXL library to retrieve test data from an Excel workbook.

**Login Sheet**

Contains:
- Username
- Password

**Sheet2**

Contains:
- First Name
- Last Name
- Postal Code

Multiple test data combinations are used to execute test cases.

### 3. Pytest Framework

Uses Pytest to execute automated test cases.

Implemented concepts:
- Test functions.
- Parameterization using `pytest.mark.parametrize`.
- Assertions.
- Test execution and validation.

### 4. Basic API Testing

The `BasicMethods.py` file contains introductory API testing examples using Python Requests.

Implemented examples:
- GET request.
- POST request.
- Response status code validation.
- Response time measurement.
- JSON response extraction.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd Python-Automation-Testing
```

### Step 3: Install Required Libraries

```bash
pip install selenium pytest openpyxl requests
```

### Step 4: Configure Excel File Path

Update the Excel workbook path in `app.py` according to your system.

```
