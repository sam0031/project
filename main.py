from flask import Flask, jsonify, request, render_template, redirect, url_for
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
import config
from src.utils import MedicalInsurance
import datetime

medical_insurance_obj = MedicalInsurance()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "secret"
jwt = JWTManager(app)

@app.route("/")
def home():
    return redirect(url_for("login_page"))

@app.route("/login_page")
def login_page():
    return render_template("login.html")

@app.route("/prediction_page")
def prediction_page():
    token = request.args.get("token", "")
    return render_template("prediction.html", token=token)

@app.route("/login", methods=["POST"])
def login():
    user_data = request.form
    if user_data["user_name"] == config.STATIC_USERNAME and user_data["password"] == config.STATIC_PASSWORD:
        access_token = create_access_token(
            identity=user_data["user_name"],
            expires_delta=datetime.timedelta(minutes=30))
        return jsonify({"status": "success", "message": "Login Successful", "access_token": access_token})
    return jsonify({"status": "failure", "message": "Invalid Credentials"})

@app.route("/gender_options")
@jwt_required()
def gender_options():
    col_data = medical_insurance_obj.load_column_data()
    return jsonify(list(col_data["gender"].keys()))

@app.route("/smoker_options")
@jwt_required()
def smoker_options():
    col_data = medical_insurance_obj.load_column_data()
    return jsonify(list(col_data["smoker"].keys()))

@app.route("/region_options")
@jwt_required()
def region_options():
    col_data = medical_insurance_obj.load_column_data()
    region_values = [f.replace("region_", "") for f in col_data["colName"] if "region_" in f]
    return jsonify(region_values)

@app.route("/predict_charges", methods=["POST"])
@jwt_required()
def predict_charges():
    prediction = medical_insurance_obj.predict_charges(request.form)
    return jsonify({"Predicted Charges": prediction[0]})

if __name__ == "__main__":
    app.run(host=config.FLASK_HOST, port=config.FLASK_PORT, debug=True)
