# ✈️ Flight Fare Prediction Using Machine Learning

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-orange)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-red)
![Pandas](https://img.shields.io/badge/Library-Pandas-purple)
![NumPy](https://img.shields.io/badge/Library-NumPy-blue)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 Project Title

# Flight Fare Prediction Using Machine Learning

---

## 📖 Project Overview

Flight ticket prices are influenced by several factors such as airline, journey date, source, destination, number of stops, additional services, and other flight-related characteristics. Because of these factors, predicting the exact price of a flight manually can be difficult.

The **Flight Fare Prediction** project is a Machine Learning-based application designed to predict the estimated price of an airline ticket based on flight-related information provided by the user.

The project follows a complete Machine Learning workflow, starting from data cleaning and exploratory data analysis to feature engineering, model development, model evaluation, model serialization, and web application deployment.

A **Flask-based web application** has been developed to provide an interactive interface where users can enter flight details and receive an estimated flight ticket price.

This project demonstrates the practical implementation of:

- Python Programming
- Data Cleaning
- Exploratory Data Analysis
- Data Visualization
- Feature Engineering
- Categorical Encoding
- Regression
- Machine Learning
- Model Serialization
- Flask Web Development
- Machine Learning Deployment

---

# 🎯 Project Objectives

The main objectives of this project are:

1. To understand the factors affecting airline ticket prices.
2. To collect and analyze historical flight fare data.
3. To clean and preprocess the flight dataset.
4. To perform Exploratory Data Analysis (EDA).
5. To identify important patterns and relationships in the dataset.
6. To visualize flight fare distributions and trends.
7. To perform feature engineering.
8. To convert categorical variables into numerical variables.
9. To develop a Machine Learning regression model.
10. To train the model using historical flight data.
11. To evaluate the performance of the trained model.
12. To save the trained Machine Learning model.
13. To integrate the trained model with Flask.
14. To develop a user-friendly web application.
15. To predict flight prices based on user-provided information.
16. To demonstrate the complete Machine Learning project lifecycle.

---

# 💡 Problem Statement

Flight ticket prices vary depending on multiple factors. The price of a ticket can change based on the airline, journey date, source, destination, number of stops, duration, and additional services.

Passengers may find it difficult to determine whether a particular flight price is reasonable.

Therefore, the objective of this project is to develop a Machine Learning system that learns patterns from historical flight data and predicts the approximate ticket price based on user-provided flight information.

### Input

The system accepts information such as:

- Airline
- Journey Day
- Journey Month
- Source
- Destination
- Number of Stops
- Additional Information

### Output

The system provides:

**Predicted Flight Ticket Price**

---

# 🚀 Proposed Solution

The proposed solution uses a Machine Learning regression approach to estimate flight fares.

The complete workflow is:

```text
                    ┌──────────────────────┐
                    │    Flight Dataset    │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │    Data Cleaning     │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │ Exploratory Data     │
                    │      Analysis        │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │ Feature Engineering  │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │ Categorical Encoding │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │   Model Training     │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │  Model Evaluation    │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │   final_model.pkl    │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │    Flask Web App     │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │ User Flight Details  │
                    └───────────┬──────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │  Predicted Fare      │
                    └──────────────────────┘
