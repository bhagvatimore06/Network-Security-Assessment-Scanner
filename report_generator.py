
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit
from datetime import datetime


def generate_report(results):
    file_name = "security_report.pdf"

    pdf = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    # Report heading
    pdf.setTitle("Network Security Assessment Report")

    pdf.setFillColor(colors.darkblue)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, height - 50, "Network Security Assessment Report")

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, height - 80, "Target: 127.0.0.1")
    pdf.drawString(
        50, height - 100,
        f"Scan Date & Time: {datetime.now().strftime('%d-%m-%Y %I:%M:%S %p')}"
    )

    # Risk summary
    total_open = sum(1 for x in results if x["state"] == "open")
    high = sum(1 for x in results if x["risk"] == "High")
    medium = sum(1 for x in results if x["risk"] == "Medium")
    low = sum(1 for x in results if x["risk"] == "Low")

    y = height - 140

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Security Summary")
    y -= 25

    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, y, f"Total Open Ports: {total_open}")
    pdf.drawString(220, y, f"High Risk: {high}")
    pdf.drawString(340, y, f"Medium Risk: {medium}")
    y -= 20
    pdf.drawString(50, y, f"Low Risk: {low}")

    y -= 35

    # Port details
    for item in results:
        if y < 130:
            pdf.showPage()
            y = height - 50

        pdf.setStrokeColor(colors.lightgrey)
        pdf.line(50, y, width - 50, y)
        y -= 20

        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(50, y, f"Port: {item['port']}")

        y -= 18
        pdf.setFont("Helvetica", 10)

        fields = [
            f"State: {item['state']}",
            f"Service: {item['service']}",
            f"Version: {item.get('software_version', 'Unknown')}",
            f"Risk: {item['risk']}",
            f"Vulnerability: {item['vulnerability']}",
            f"CVE: {item.get('cve', 'No CVE information available')}"
        ]

        for field in fields:
            lines = simpleSplit(field, "Helvetica", 9, width - 100)

            for line in lines:
                if y < 60:
                    pdf.showPage()
                    y = height - 50

                pdf.drawString(55, y, line)
                y -= 14

        y -= 15

    pdf.save()
    print("PDF Report Generated:", file_name)
