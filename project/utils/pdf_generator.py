from fpdf import FPDF
import os
from datetime import datetime

class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Smart Cloud Cost Optimization Report", ln=True, align="C")
        self.ln(10)

    def add_table(self, results):
        self.set_font("Arial", size=10)
        self.set_fill_color(200, 220, 255)

        # Table headers
        headers = ["Provider", "Region", "Instance", "Plan", "Hours", "Cost ($)"]
        widths = [30, 30, 35, 25, 25, 30]

        for i, header in enumerate(headers):
            self.cell(widths[i], 10, header, 1, 0, 'C', 1)
        self.ln()

        total_cost = 0.0
        # Table data
        for res in results:
            self.cell(widths[0], 10, str(res.get("cloud_provider", "-")), 1)
            self.cell(widths[1], 10, str(res.get("region", "-")), 1)
            self.cell(widths[2], 10, str(res.get("instance_type", "-")), 1)
            self.cell(widths[3], 10, str(res.get("pricing_plan", "-")), 1)
            self.cell(widths[4], 10, str(res.get("hours_used", "-")), 1)
            cost = res.get("estimated_cost", 0.0)
            self.cell(widths[5], 10, f"${cost:.2f}", 1)
            self.ln()
            total_cost += cost if cost else 0.0

            self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, "Generated on: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"), 0, 0, "C")

def generate_pdf_report(data):
    results = data["results"]

    pdf = PDFReport()
    pdf.add_page()
    pdf.add_table(results)

    os.makedirs("reports", exist_ok=True)
    report_path = os.path.join("reports", "cloud_cost_report.pdf")
    pdf.output(report_path)
    return report_path
