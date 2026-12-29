
# Network Security Assessment Scanner

## Project Description
This project is a Python-based Network Security Assessment tool.
It scans a target system, identifies open and filtered ports,
detects running services, analyzes risk levels and checks for
known vulnerabilities using Nmap.

## Features
- Network port scanning using Nmap
- Service and version detection
- CVE detection using Nmap Vulners script
- Risk classification (High, Medium, Low)
- Vulnerability analysis
- Web-based security dashboard
- PDF security assessment report

## Technologies Used
- Python
- Flask
- Nmap
- Python-Nmap
- ReportLab
- HTML and CSS

## Installation

1. Install Python.
2. Install Nmap and ensure it is available in PATH.
3. Open the project folder in Command Prompt.
4. Install dependencies:

   pip install -r requirements.txt

## Run the Project

Run the following command:

   python app.py

Open your browser and visit:

   http://127.0.0.1:5000

## Target
Default target: 127.0.0.1 (Localhost)

## Disclaimer
This tool is intended for educational purposes and
authorized security testing only.
