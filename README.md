# Python UI Automation Testing
Project ini dibuat untuk mempelajari dan mengimplementasikan UI Automation Testing menggunakan Python, Pytest, dan Playwright.

Project menggunakan pendekatan Page Object Model (POM) untuk memisahkan test script, locator, dan interaksi dengan halaman. Selain itu, project menerapkan reusable fixtures dan test data management agar test lebih terstruktur, mudah dibaca, dan mudah dikembangkan.

## Tech Stack

| Technology    | Purpose                   |
| ------------- | ------------------------- |
| Python        | Programming language      |
| Playwright    | Browser automation        |
| Pytest        | Test framework            |
| Allure        | Test reporting            |
| python-dotenv | Environment configuration |

## Setup Guide

### 1. Create Project

Buat folder project baru:

```bash
mkdir python-playwright
cd python-playwright
```

### 2. Create Virtual Environment

Buat virtual environment untuk mengisolasi dependency project.

```bash
python -m venv env
```

```cmd
env\Scripts\activate
```

Jika berhasil, akan muncul `(env)` pada terminal.

### 3. Create Project Structure

Buat struktur folder dan file berikut:

```text
python-playwright/
│
├── config/
├── constants/
├── data/
├── fixtures/
├── pages/
├── tests/
├── utils/
│
├── env/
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

### 4. Setup Dependencies

Buat file `requirements.txt` pada root project.

Isi dengan dependency berikut:

```text
pytest
playwright
pytest-playwright
requests
allure-pytest
python-dotenv
```

Install seluruh dependency:

```bash
pip install -r requirements.txt
```

### 5. Install Playwright Browsers

Install browser yang digunakan Playwright:

```bash
playwright install
```

Jika hanya ingin menggunakan Chromium:

```bash
playwright install chromium
```

Verifikasi instalasi:

```bash
playwright --version
```

### 6. Create Environment Configuration

Buat file `.env`:

```env
BASE_URL=https://nusacodes.com
ENVIRONMENT=
HEADLESS=
SLOWMO=
EMAIL=
PASSWORD=
```

File `.env` digunakan untuk menyimpan konfigurasi environment project.

### 7. Create Pytest Configuration

Buat file `pytest.ini`:

```ini
[pytest]

testpaths = tests

python_files = test_*.py

python_functions = test_*

addopts = -v
```

File ini digunakan untuk mengatur konfigurasi dasar Pytest.

### 8. Create Git Ignore

Buat file `.gitignore`:

```gitignore
# Virtual Environment
env/
venv/
.venv/

# Python Cache
__pycache__/
*.py[cod]

# Pytest
.pytest_cache/

# Playwright
test-results/
playwright-report/
playwright/.auth/

# Allure
allure-results/
allure-report/

# Environment Variables
.env

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

node_modules/
```

### 9. Install Allure Commandline using NPM

Allure membutuhkan dua komponen:

- `allure-pytest`: Plugin Python untuk menghasilkan hasil pengujian dalam format Allure.
- `allure-commandline`: Tool untuk menampilkan hasil pengujian menjadi report.

Pastikan Node.js dan NPM sudah terinstal.

Verifikasi:

```bash
node --version
npm --version
```

Install Allure Commandline sebagai development dependency:

```bash
npm install --save-dev allure-commandline
```

Verifikasi instalasi:

```bash
npx allure-commandline --version
```

Jika versi Allure muncul, instalasi berhasil.

### 10. Run Pytest with Allure

Jalankan test dan simpan hasil pengujian ke folder `allure-results`:

```bash
pytest --alluredir=allure-results
```

Folder `allure-results` akan dibuat otomatis ketika test dijalankan.

Folder tersebut berisi data hasil pengujian yang akan digunakan untuk membuat Allure Report.

### 11. Generate and Open Allure Report

Gunakan perintah berikut:

```bash
npx allure-commandline serve allure-results
```

Perintah tersebut akan:
1. Membaca hasil pengujian dari `allure-results`.
2. Menghasilkan Allure Report.
3. Membuka report melalui browser secara otomatis.

Report menampilkan informasi seperti:
- Total test cases.
- Passed test cases.
- Failed test cases.
- Broken test cases.
- Skipped test cases.
- Detail hasil setiap test.
