from flask import Flask, render_template, request
import pandas as pd
import joblib
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

# Load trained model pipeline
model = joblib.load(BASE_DIR / "model.joblib")

# Load dataset
df = pd.read_csv(BASE_DIR / "Steel_industry_data.csv")

# Get required input features
features = model.feature_names_in_.tolist()

# Identify categorical options
categories = {}

for feature in features:
    if feature in df.columns:
        if not pd.api.types.is_numeric_dtype(df[feature]):
            categories[feature] = sorted(
                df[feature].dropna().unique().tolist()
            )

# Day of week options
categories["Day_of_Week"] = list(range(7))

# Weekend options
categories["Is_Weekend"] = [0, 1]


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Dashboard page
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# Prediction page
@app.route("/predict", methods=["GET", "POST"])
def predict():

    prediction = None
    error = None

    if request.method == "POST":
        try:
            input_data = {}

            for feature in features:

                value = request.form[feature]

                if feature in categories:
                    if feature in ["Day_of_Week", "Is_Weekend"]:
                        input_data[feature] = int(value)
                    else:
                        input_data[feature] = value
                else:
                    input_data[feature] = float(value)

            input_df = pd.DataFrame(
                [input_data],
                columns=features
            )

            result = model.predict(input_df)[0]

            prediction = round(float(result), 2)

        except Exception as e:
            error = str(e)

    return render_template(
        "predict.html",
        features=features,
        categories=categories,
        prediction=prediction,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)