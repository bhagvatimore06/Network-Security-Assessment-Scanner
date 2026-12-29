# Network Security Assessment Scanner

## About the Project
Network Security Assessment Scanner is a Python-based web application designed to perform basic network security assessments. It scans network ports, identifies running services, analyzes risk levels, and generates PDF security reports.

## Features
- Network port scanning using Nmap
- Open and filtered port detection
- Service and version detection
- Risk level classification
- CVE information checking using Nmap Vulners
- Web-based security dashboard
- PDF report generation

## Technologies Used
- Python
- Flask
- Nmap
- Python-Nmap
- ReportLab
- HTML
- CSS

## Project Modules
1. `app.py` – Main Flask application and dashboard.
2. `scanner.py` – Performs network scanning.
3. `risk_analyzer.py` – Analyzes security risk levels.
4. `vulnerability_analyzer.py` – Checks service-related vulnerabilities.
5. `report_generator.py` – Generates PDF security reports.

## Installation

1. Install Python and Nmap.
2. Clone this repository.
3. Open the project folder.
4. Install required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python app.py
```

Open the browser and visit:

`http://127.0.0.1:5000`

## Default Target
`127.0.0.1` (Localhost)

## Disclaimer
This project is developed for educational purposes and authorized security testing only. Scan only systems for which you have permission.

## Developed By
Bhagvati More

