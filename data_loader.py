import pandas as pd
from sklearn.model_selection import train_test_split


class BankruptcyDatasetLoader:
    def __init__(self):
        self.data_frame = None
        self.X = None
        self.y = None
        self.X_train = None
        self.y_train = None
        self.y_test = None
        self.X_test = None

    def load_dataset(self):
        self.data_frame = pd.read_csv("bankruptcy_dataset.csv")
        return self.data_frame

    def split_features_target(self):
        self.X = self.data_frame.iloc[:, 1:]
        self.y = self.data_frame.iloc[:, 0]
        return self.X, self.y

    def train_test_split_data(self):
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X,  self.y,  test_size=0.3,  random_state=42, stratify=self.y)

        return self.X_train, self.X_test, self.y_train, self.y_test


class DatasetScreener:
    def __init__(self, data_frame):
        self.data_frame = data_frame

    def get_dataset_shape(self):
        rows = self.data_frame.shape[0]
        columns = self.data_frame.shape[1]
        return rows, columns

    def check_missing_values(self):
        total_missing_values = self.data_frame.isnull().sum().sum()
        return total_missing_values

    def check_duplicates(self):
        number_of_duplicates = self.data_frame.duplicated().sum()
        return number_of_duplicates

    def target_distribution(self):
        safe = 0
        risk = 0
        for row in self.data_frame['Bankrupt?']:
            if row == 0:
                safe += 1
            elif row == 1:
                risk += 1
        return f"Bankrupt companies: {risk}.   -  Non-Bankrupt companies: {safe}"

    def generate_summary(self):
        return f"Shape: {self.get_dataset_shape()}, missing values : {self.check_missing_values()} ,duplicates: {self.check_duplicates()},distribution: {self.target_distribution()}"
