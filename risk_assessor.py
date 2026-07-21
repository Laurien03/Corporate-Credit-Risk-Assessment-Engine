

class RiskAssessor:
    def __init__(self, company_features, model):
        self.company_features = company_features
        self.model = model
        self.bankruptcy_probability = None
        self.risk_level = None

    def predict_probability(self):
        probabilities = self.model.predict_proba(self.company_features)

        self.bankruptcy_probability = probabilities[0][1]

        return self.bankruptcy_probability

    def assess_risk_level(self):

        if self.bankruptcy_probability is None:
            self.predict_probability()

        if 0.00 <= self.bankruptcy_probability <= 0.30:
            self.risk_level = "LOW RISK"

        elif 0.3 <= self.bankruptcy_probability <= 0.70:
            self.risk_level = "MEDIUM RISK"

        elif 0.70 <= self.bankruptcy_probability <= 1.00:
            self.risk_level = "HIGH RISK"

        return self.risk_level

    def generate_risk_report(self):
        print("Company Risk Assessment\n-----------------------")
        risk_report = {" Probability": self.bankruptcy_probability,
                       "Risk Level": self.risk_level}
        return risk_report
