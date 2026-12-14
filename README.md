# E-commerce Website Automation Testing

Beginner-friendly UI automation project for the SauceDemo practice website.

## Tools
- Python 3.10+
- Selenium 4
- Pytest
- Google Chrome
- VS Code

## Test coverage
1. Valid login
2. Invalid login
3. Inventory page and product listing
4. Add product to cart
5. Remove product from cart
6. Checkout and order confirmation

## Project structure
```text
Ecommerce-Automation-Testing-Project/
├── tests/
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_cart_checkout.py
├── screenshots/
├── reports/
├── requirements.txt
├── pytest.ini
└── README.md
```

## Setup (Windows PowerShell)
Open this folder in VS Code, then run:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Run tests
Run all tests:
```powershell
pytest -v
```

Run one file:
```powershell
pytest -v tests/test_login.py
```

Run with an HTML report:
```powershell
pytest -v --html=reports/report.html --self-contained-html
```

Selenium Manager normally obtains the suitable Chrome driver automatically. Make sure Google Chrome is installed and internet is available on the first run.

## Practice website credentials
Website: https://www.saucedemo.com/
- Valid username: `standard_user`
- Password: `secret_sauce`
- Invalid-login test uses a deliberately incorrect password.

## Important
This is a practice project. The test scripts are provided as starter automation code. Run them on your computer, inspect the results, and save your own screenshots/reports. Do not claim tests passed until you have executed them successfully. The website or its selectors may change, so update the tests if required.
