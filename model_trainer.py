from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


class ModelTrainer:
    def __init__(self, X_train, y_train, X_test, y_test):
        self.model = None
        self.X_train = X_train
        self.y_train = y_train
        self.X_test = X_test
        self.y_test = y_test
        self.predictions = None
        self.predictions_probability = None
        self.accuracy = None
        self.classification_report_result = None

    def create_model(self):
        self.model = LogisticRegression(max_iter=1000)
        return self.model

    def train_model(self):
        self.model.fit(self.X_train, self.y_train)
        return self.model

    def predict(self):
        self.predictions = self.model.predict(self.X_test)
        self.predictions_probability = self.model.predict_proba(self.X_test)
        return f"Output prediction : {self.predictions} - prediction probability : {self.predictions_probability}"

    def evaluate_model(self):
        self.accuracy = accuracy_score(
            y_true=self.y_test, y_pred=self.predictions)

        self.classification_report_result = classification_report(
            y_true=self.y_test, y_pred=self.predictions)
        return f"classification_report_result : {self.classification_report_result}.    - Model Accuracy : {self.accuracy}"

    def generate_model_summary(self):
        return f" Model:{self.model}   - Accuracy:{self.accuracy}  - classification report : {self.classification_report_result}"
