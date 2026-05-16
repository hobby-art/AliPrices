# TUI monitoring tool for product prices on AliExpress

This monitoring tool doesn't have any anti-anti-bot features. It's designed for personal usage to simplify prices monitoring. Based on playwright.

---

## Features

* **Two options for scanning:** Windowless - where browser works without opening windows and with windows, where you can see visited pages (useful if Ali asks for captchas).
* **Adding/removing products:** Can be done manually in the products.csv (scheme: product_name,product_link) or with the commands 'add'/'remove'.
* **History:** Scan results are saved in history.json.

---

## Prerequisites

* **Python:** 3.12 or higher
* **Operating Systems:** Linux (Development) / Windows 11 (Deployment)

---

## Installation

Windows:

1. Download the repository.
2. Press start.bat
3. Wait until dependencies are downloaded and installed.
4. Afterwards it is ready for use. The prompt for a command will appear.
5. Type 'help' to see available commands.

Linux:

The script works on Linux but there is no start.sh to automate dependencies download and creation of virtual environment for python. Basically, you need to create .venv (or other virtual environemnt) and install there playwright and playwright browser.