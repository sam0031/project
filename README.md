# Medical Insurance Price Prediction

A Flask web application that predicts medical insurance charges using a Linear Regression model.

## Features

- User registration, login, and password reset (JWT-based auth)
- Medical insurance charge prediction based on age, gender, BMI, children, smoker status, and region
- Prediction results saved to MongoDB

## Tech Stack

- **Backend:** Flask, Flask-JWT-Extended
- **ML Model:** Linear Regression (scikit-learn, stored as `.pkl`)
- **Database:** MongoDB
- **Frontend:** HTML templates (Jinja2)

## Project Structure

```
medical_charges_prediction/
├── artifacts/          # Trained model and column metadata
├── data/               # Raw dataset (medical_insurance.csv)
├── src/
│   ├── notebooks/      # EDA and model training notebook
│   ├── utils.py        # MedicalInsurance class (prediction logic)
│   └── database.py     # MongoDB connection helper
├── templates/          # HTML pages (login, register, prediction, etc.)
├── static/             # Static assets (images)
├── config.py           # App configuration (DB, paths, host/port)
├── main.py             # Flask app entry point
└── requirements.txt
```

## Setup & Run

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure MongoDB is running at `mongodb://localhost:27017`.

3. Run the app:
   ```bash
   python main.py
   ```

4. Open `http://localhost:8000` in your browser.

## Input Features

| Feature  | Description                        |
|----------|------------------------------------|
| age      | Age of the individual              |
| gender   | male / female                      |
| bmi      | Body Mass Index                    |
| children | Number of dependents               |
| smoker   | yes / no                           |
| region   | northeast / northwest / southeast / southwest |
