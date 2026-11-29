# ✈️ Airport Gap API Automation
![Playwright](https://img.shields.io/badge/Playwright-API_Testing-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pytest](https://img.shields.io/badge/Pytest-9.x-yellow)
![Allure](https://img.shields.io/badge/Allure-2.x-red)

API Automation Testing project using **Python**, **Playwright**, and **Pytest**.

This project focuses on automating API test scenarios across all available endpoints, covering positive and negative test cases to validate API functionality, response status codes, and response data.

---

## 🌐 Application Under Test (AUT)

🔗 **[Airport Gap](https://airportgap.com/)**

---

## 📌 Project Scope
Testing covers the following API features:

### ✈️ 1. Airports
- Retrieve the list of airports.
- Retrieve airport details by ID.
- Calculate the distance between airports.

### 🔐 2. Authentication
- Authenticate using valid credentials.
- Validate authentication with invalid credentials.

### ⭐ 3. Favorites
- Add an airport to favorites.
- Retrieve the list of favorite airports.
- Retrieve favorite details.
- Update favorite details.
- Remove an airport from favorites.
- Clear all favorite airports.

---

## 🛠 Tech Stack
- 🎭 Playwright
- 🐍 Python
- 🧪 Pytest
- 📊 Allure
- 🔑 python-dotenv

---

## 🏗️ Project Structure
```text
airport-gap/
│
├── clients/
├── config/
├── constants/
├── data/
├── env/
├── fixtures/
├── tests/
├── utils/
│
├── node_modules/
│
├── .env
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
├── package.json
├── package-lock.json
└── README.md
```

---

## 🚀 Getting Started

### 1. Create Project
```bash
mkdir <your-project>
cd <your-project>
```

### 2. Create Virtual Environment
Create a virtual environment to isolate project dependencies.
```bash
python -m venv env
```

Activate the virtual environment:
```bash
env\Scripts\activate
```
If successful, `(env)` will appear in your terminal.

### 3. Setup Dependencies
Install all required Python dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt
```
Required packages (requirements.txt):
```text
pytest
playwright
pytest-playwright
requests
allure-pytest
python-dotenv
```

### 4. Install Playwright
Install Playwright:
```bash
playwright install
```

Or install Chromium only:
```bash
playwright install chromium
```

### 5. Configure Environment Variables
Create a `.env` file in the project root:
```env
BASE_URL=https://airportgap.com/api
ENVIRONMENT=
```
The `.env` file is used to store project environment configurations.

### 6. Configure Pytest
The project uses `pytest.ini` to configure test execution.

Example configuration:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = -v
```

### 7. Install Allure Commandline
Allure requires two components:
- `allure-pytest`: Python plugin to generate test results in Allure format.
- `allure-commandline`: Tool to generate and display Allure reports.

Make sure Node.js and NPM are installed.
Verify the installation:
```bash
node --version
npm --version
```

Install Allure Commandline:
```bash
npm install --save-dev allure-commandline
```

Verify the installation:
```bash
npx allure-commandline --version
```

### 8. Run Automated Tests
Execute all test cases using Pytest:
```bash
pytest
```

To generate test results in Allure format:
```bash
pytest --alluredir=allure-results
```

### 9. Generate and Open Allure Report
Generate and open the Allure Report:
```bash
npx allure-commandline serve allure-results
```

The report provides an overview of:
- Total test cases.
- Passed test cases.
- Failed test cases.
- Broken test cases.
- Skipped test cases.
- Detailed test execution results.

---

## 📷 Allure Report
The following screenshot shows the test execution results generated using Allure Report.

### 📊 Report Overview
<img src="docs/img/Report%202026-11-29%20150409%201.png" width="900" alt="Allure Report Overview">

### 🧪 Test Suite Details
<img src="docs/img/Report%202026-11-29%20150409%202.png" width="900" alt="Allure Report Test Suite">

---

## 📝 Notes
- This project is created for learning and QA Automation portfolio purposes.
- All available API endpoints in the project have been automated.
- Test scenarios include both positive and negative testing.
- Allure Report is used to visualize and analyze test execution results.

---

## 👩‍💻 Author
Tsania Warda