from scanner import scan_network
from risk_analyzer import analyze_risk
from report_generator import generate_report
from vulnerability_analyzer import analyze_vulnerabilities

target = "127.0.0.1"

results = scan_network(target)
results = analyze_risk(results)
results = analyze_vulnerabilities(results)

print("\n--- Security Assessment Results ---")

for item in results:
    print("Vulnerability:", item["vulnerability"])
    print(item)

generate_report(results)

print("\nAssessment Completed!")