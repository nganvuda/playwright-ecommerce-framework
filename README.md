# 🛒 E-Commerce Test Automation Framework | Playwright & Python

A robust, highly scalable test automation framework built to validate end-to-end user journeys for an e-commerce platform. Engineered using **Python, Playwright, and Pytest**, this project demonstrates modern QA practices focused on execution speed, maintainability, and clear stakeholder visibility.

---

## 🎯 Business Value & ROI
This framework is designed to reduce manual regression efforts and accelerate release cycles by providing:
* **High-Speed Execution:** Utilizes headless and parallel test execution across multiple browsers.
* **Hybrid Testing Strategy:** Combines backend API calls for test data setup with frontend UI validation, drastically reducing UI test flakiness and execution time.
* **Clear Stakeholder Visibility:** Failsafe reporting mechanisms automatically generate rich HTML reports with attached screenshots and video recordings of test failures.

---

## 🏗️ Architecture & Technical Highlights

* **Behavior-Driven Development (BDD):** Tests are written in human-readable Gherkin syntax (`pytest-bdd`), bridging the gap between business requirements and technical implementation (e.g., end-to-end order transaction flows).
* **Page Object Model (POM):** UI interactions are abstracted into dedicated page classes (`login.py`, `dashboard.py`, `orderDetails.py`), ensuring code reusability and minimizing maintenance overhead when the UI changes.
* **Network Interception:** Leverages Playwright's network routing capabilities to intercept, mock, and validate API responses, ensuring frontend resilience without relying purely on backend stability.
* **Cross-Browser Compatibility:** Out-of-the-box configuration to run suites against Chromium, Firefox, and WebKit.

---

## 🛠️ Technology Stack

* **Language:** Python 3
* **Automation Engine:** Playwright
* **Test Runner:** Pytest
* **BDD Framework:** Pytest-BDD
* **Reporting:** Pytest-HTML

---

## ⚙️ Local Setup & Installation

**1. Clone the repository:**
```
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd PyTest
````
**2. Activate virtual environment:**
```
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate
```
**3. Install dependencies and browsers:**
```
pip install -r requirements.txt
playwright install
```
