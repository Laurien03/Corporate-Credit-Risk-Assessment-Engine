from data_loader import BankruptcyDatasetLoader, DatasetScreener
from model_trainer import ModelTrainer
from risk_assessor import RiskAssessor
from report_generator import ReportGenerator


def main(company_features):

    loader = BankruptcyDatasetLoader()
    loader.load_dataset()
    loader.split_features_target()
    loader.train_test_split_data()

    screener = DatasetScreener(loader.data_frame)
    print(screener.generate_summary())

    trainer = ModelTrainer(loader.X_train,
                           loader.y_train,
                           loader.X_test,
                           loader.y_test)

    trainer.create_model()
    trainer.train_model()
    trainer.predict()
    trainer.evaluate_model()
    print(trainer.generate_model_summary())

    assessor = RiskAssessor(company_features, trainer.model)
    assessor.predict_probability()
    assessor.assess_risk_level()
    print(assessor.generate_risk_report())

    report_generator = ReportGenerator(assessor.bankruptcy_probability,
                                       assessor.risk_level
                                       )
    report_generator.generate_recommendation()
    report_generator.generate_report()
    print(report_generator.save_report())
