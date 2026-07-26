# Corporate Credit Risk Assessment Engine

> **An AI-powered desktop application that evaluates corporate bankruptcy risk using Machine Learning.**

---

<p align="center">
<img src="home_page.png" width="900">
</p>

---

## Overview

The **Corporate Credit Risk Assessment Engine** is a desktop application developed in Python that assists lenders in evaluating the financial risk of corporate loan applicants.

Using a trained **Logistic Regression** model, the system analyzes a company's financial indicators, estimates the probability of bankruptcy, classifies the applicant's credit risk, and automatically generates a professional risk assessment report.

The project demonstrates the complete Machine Learning lifecycle, from data preparation and model training to deployment through a graphical desktop application.

---

## ✨ Key Features

- Machine Learning bankruptcy prediction
- Logistic Regression classification model
- Corporate financial questionnaire
- Multi-page desktop interface
- Financial data validation
- Bankruptcy probability estimation
- Automatic risk classification
- Lending recommendation generation
- Automatic report generation
- Report export

---

# System Architecture

```text
                        User
                          │
                          ▼
            Corporate Financial Questionnaire
                          │
                          ▼
                  Input Validation
                          │
                          ▼
              Logistic Regression Model
                          │
                          ▼
             Bankruptcy Probability
                          │
                          ▼
                 Risk Classification
                          │
                          ▼
               Lending Recommendation
                          │
                          ▼
            Corporate Risk Assessment Report
```

---

# Machine Learning Pipeline

```text
Bankruptcy Dataset
        │
        ▼
Data Screening & Validation
        │
        ▼
Feature / Target Separation
        │
        ▼
Train-Test Split
        │
        ▼
Logistic Regression Training
        │
        ▼
Prediction
        │
        ▼
Risk Assessment
        │
        ▼
Report Generation
```

---

## 📸 Application Preview

### Home Screen

<p align="center">
<img src="screenshots/home_page.png" width="900">
</p>

---

## Financial Questionnaire

<p align="center">
<img src="screenshots/questionnaire.png" width="900">
</p>

---

## Submission Confirmation

<p align="center">
<img src="screenshots/submission.png" width="900">
</p>

---

## 📂 Repository Structure

```text
Corporate-Credit-Risk-Assessment-Engine/

app.py
main.py
data_loader.py
model_trainer.py
risk_assessor.py
report_generator.py

bankruptcy_dataset.csv

home_page.png
questionnaire.png
submission.png

requirements.txt
README.md
.gitignore
```

---

## 🛠️ Tech Stack

- Python
- Scikit-learn
- Pandas
- NumPy
- CustomTkinter

---

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/Laurien03/Corporate-Credit-Risk-Assessment-Engine.git
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

---

# Project Highlights

This project demonstrates:

- End-to-end Machine Learning development
- Data preprocessing and validation
- Logistic Regression model training
- Desktop application development with CustomTkinter
- Software architecture and modular design
- Risk assessment and decision logic
- Automated report generation

---

## 👨‍💻 Author

**Laurien Michel Muhire**

Bachelor of Science (Major in Statistics)

University of Ottawa

GitHub: https://github.com/Laurien03
