# Facebook Account Deactivator

A Python application that automates the process of deactivating a Facebook account using Selenium.

## Features

- Automated login to Facebook
- Navigates through Facebook's deactivation process
- Handles different deactivation reasons
- Secure password handling
- Headless browser option for background operation
- User-friendly GUI interface

## Requirements

- Python 3.6+
- Chrome browser installed
- ChromeDriver (automatically managed by webdriver-manager)

## Installation

1. Clone this repository or download the files
2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

### GUI Application (Recommended)

Run the GUI application with:

```bash
python run_gui.py
```

The GUI provides:
- Easy input for email and password
- Selection of deactivation reason
- Option to run in headless mode
- Button to install requirements
- Button to start the deactivation process
- Console output to monitor progress

### Command-line Interface

Alternatively, run the script directly with:

```bash
python deactivate_facebook.py
```

#### Command-line options:

- `-e, --email`: Your Facebook email (if not provided, you'll be prompted)
- `--headless`: Run the browser in headless mode (no visible browser window)
- `-r, --reason`: Reason for deactivation (choose from predefined options)

#### Example:

```bash
python deactivate_facebook.py -e your.email@example.com --headless
```

## Important Notes

- This application temporarily deactivates your Facebook account, not permanently deletes it
- You can reactivate your account at any time by logging back into Facebook
- Facebook's interface may change over time, which could affect this application's functionality
- Use this application responsibly and at your own risk

## Disclaimer

This tool is for educational purposes only. The user assumes all responsibility for the use of this application and must comply with Facebook's Terms of Service."# fb-autodeact" 
