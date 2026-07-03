# Energy Consumption Prediction

An interactive Machine Learning web application that predicts household electricity bills based on energy usage patterns. The application provides consumption analysis, trend visualization, and energy-saving insights through a user-friendly Streamlit interface.

---

## Overview

This project uses a Machine Learning model to estimate monthly household electricity bills based on:

* Monthly electricity units consumed
* Number of family members
* Average daily AC usage
* Number of electrical appliances

The application also includes a dashboard for data visualization and an insights page with energy-saving recommendations.

---

## Features

* Predict monthly electricity bills using Machine Learning
* Interactive dashboard for energy consumption analysis
* Visualize electricity usage trends
* Energy-saving recommendations
* Simple and responsive Streamlit interface

---

## Tech Stack

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Joblib

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/EnergyConsumptionPrediction.git
```

### Navigate to the project folder

```bash
cd EnergyConsumptionPrediction
```

### Install the required packages

```bash
pip install -r requirements.txt
```

### Train the Machine Learning model

```bash
python train_model.py
```

### Run the application

```bash
streamlit run app.py
```

The application will open automatically in your default web browser.

---

## Dataset

The dataset contains the following features:

| Feature    | Description                                |
| ---------- | ------------------------------------------ |
| Units      | Monthly electricity units consumed         |
| Members    | Number of family members                   |
| AC_Hours   | Average daily AC usage                     |
| Appliances | Number of electrical appliances            |
| Bill       | Monthly electricity bill (Target Variable) |

---

## Machine Learning Workflow

1. Load the dataset
2. Preprocess the data
3. Scale the input features
4. Train a Linear Regression model
5. Save the trained model using Joblib
6. Predict electricity bills from user inputs

---

## Application Pages

### Home

* Project overview
* Navigation menu

### Dashboard

* Dataset preview
* Electricity consumption trends
* Line chart visualization

### Prediction

* Enter household details
* Predict monthly electricity bill
* Display consumption category

### Insights

* Energy-saving recommendations
* Tips to reduce electricity consumption

---

## Future Enhancements

* Train and compare multiple Machine Learning models
* Support user-uploaded datasets
* Forecast future electricity consumption
* Generate downloadable PDF reports
* Interactive visualizations using Plotly
* User authentication
* Cloud deployment
* Real-time electricity tariff integration

---

## Learning Outcomes

This project demonstrates:

* Data preprocessing using Pandas
* Feature scaling with Scikit-learn
* Machine Learning model development
* Model serialization using Joblib
* Interactive web application development with Streamlit
* Data visualization using Matplotlib
* End-to-end Machine Learning workflow

---

## Author

**Jahnavi Logani**

B.Tech – Computer Science & Engineering (Data Science & AI/ML)

---

## License

This project is intended for educational purposes. You are free to use, modify, and extend it for learning and academic projects.
