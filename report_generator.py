from pathlib import Path


class ReportGenerator:
    def __init__(self, probability, risk_level):
        self.probability = probability
        self.risk_level = risk_level
        self.recommendation = None
        self.report = None

    def generate_recommendation(self):
        if 0.00 <= self.probability <= 0.30:
            self.risk_level = "LOW RISK"
            self.recommendation = "APPROVED"

        elif 0.3 <= self.probability <= 0.70:
            self.risk_level = "MEDIUM RISK"
            self.recommendation = "MANUAL REVIEW"

        elif 0.70 <= self.probability <= 1.00:
            self.risk_level = "HIGH RISK"
            self.recommendation = "REJECTED"

        return self.recommendation

    def generate_report(self):
        if self.recommendation is None:
            self.generate_recommendation()
        print("Corporate Risk Assessment Report\n---------------------")
        self.report = self.report = (
            f"Bankruptcy Probability:\n"
            f"{self.probability:.2%}\n"
            f"Risk Level:\n{self.risk_level}\n"
            f"Recommendation:\n{self.recommendation}"
        )
        return self.report

    def save_report(self):
        if self.report is None:
            self.generate_report()

        folder_path = Path('reports')
        report_path = folder_path / "corporate_risk_report.txt"

        folder_path.mkdir(parents=True, exist_ok=True)
        with open(report_path, 'w') as file:
            file.write(self.report)

        return "Report successfully saved to reports/corporate_risk_report.txt"
