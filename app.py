
from flask import Flask, render_template_string, send_file
from scanner import scan_network
from risk_analyzer import analyze_risk
from report_generator import generate_report
from vulnerability_analyzer import analyze_vulnerabilities
import os

app = Flask(__name__)

TARGET = "127.0.0.1"

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Network Security Scanner</title>

<style>
body {
    font-family: Arial;
    background: #f4f6f9;
    margin: 0;
    padding: 30px;
}

h1 {
    color: #172554;
    text-align: center;
}

.container {
    background: white;
    padding: 25px;
    border-radius: 12px;
    max-width: 1100px;
    margin: auto;
}

.summary {
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    gap: 12px;
    margin: 25px 0;
}

.card {
    background: #eef2ff;
    padding: 18px;
    border-radius: 10px;
    text-align: center;
    flex: 1;
    min-width: 130px;
}

.card h2 {
    margin: 5px;
    color: #172554;
}

button {
    background: #172554;
    color: white;
    border: none;
    padding: 12px 18px;
    border-radius: 6px;
    cursor: pointer;
    margin-right: 8px;
}

button:hover {
    background: #2563eb;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 20px;
}

th {
    background: #172554;
    color: white;
}

th, td {
    padding: 12px;
    border: 1px solid #ddd;
    text-align: center;
}

tr:nth-child(even) {
    background: #f1f5f9;
}

.risk-high {
    color: red;
    font-weight: bold;
}

.risk-medium {
    color: #d97706;
    font-weight: bold;
}

.risk-low {
    color: green;
    font-weight: bold;
}

@media(max-width: 700px) {
    body {
        padding: 10px;
    }

    table {
        font-size: 12px;
    }

    th, td {
        padding: 7px;
    }
}
</style>
</head>

<body>

<div class="container">

<h1>Network Security Assessment Dashboard</h1>

<p><b>Target:</b> {{ target }}</p>

<div class="summary">

<div class="card">
<h2>{{ total_open_ports }}</h2>
<p>Total Open Ports</p>
</div>

<div class="card">
<h2>{{ high_risk }}</h2>
<p>High Risk</p>
</div>

<div class="card">
<h2>{{ medium_risk }}</h2>
<p>Medium Risk</p>
</div>

<div class="card">
<h2>{{ low_risk }}</h2>
<p>Low Risk</p>
</div>

</div>

<form action="/scan" method="POST">
<button type="submit">Start Scan</button>
<a href="/download-report">
<button type="button">Download PDF Report</button>
</a>
</form>

<table>

<tr>
<th>Port</th>
<th>State</th>
<th>Service</th>
<th>Version</th>
<th>Risk Level</th>
<th>Vulnerability</th>
<th>CVE Details</th>
</tr>

{% for item in results %}

<tr>
<td>{{ item.port }}</td>
<td>{{ item.state }}</td>
<td>{{ item.service }}</td>
<td>{{ item.software_version }}</td>

<td class="
{% if item.risk == 'High' %}risk-high
{% elif item.risk == 'Medium' %}risk-medium
{% elif item.risk == 'Low' %}risk-low
{% endif %}
">
{{ item.risk }}
</td>

<td>{{ item.vulnerability }}</td>
<td>{{ item.cve }}</td>
</tr>

{% endfor %}

</table>

</div>
</body>
</html>
"""


def get_scan_results():
    results = scan_network(TARGET)
    results = analyze_risk(results)
    results = analyze_vulnerabilities(results)
    return results


def get_summary(results):
    return {
        "total_open_ports": sum(
            1 for item in results if item["state"] == "open"
        ),
        "high_risk": sum(
            1 for item in results if item["risk"] == "High"
        ),
        "medium_risk": sum(
            1 for item in results if item["risk"] == "Medium"
        ),
        "low_risk": sum(
            1 for item in results if item["risk"] == "Low"
        )
    }


@app.route("/")
def home():
    results = get_scan_results()
    summary = get_summary(results)

    return render_template_string(
        HTML,
        results=results,
        target=TARGET,
        **summary
    )


@app.route("/scan", methods=["POST"])
def start_scan():
    results = get_scan_results()
    summary = get_summary(results)

    return render_template_string(
        HTML,
        results=results,
        target=TARGET,
        **summary
    )


@app.route("/download-report")
def download_report():
    results = get_scan_results()
    generate_report(results)

    return send_file(
        os.path.abspath("security_report.pdf"),
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)
