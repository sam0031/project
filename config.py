import os

FLASK_HOST = "0.0.0.0"
FLASK_PORT = 8000

# Static credentials
STATIC_USERNAME = "admin"
STATIC_PASSWORD = "admin123"

ML_MODEL_PATH = os.path.join(os.getcwd(), "artifacts", "linear_reg_med_ins.pkl")
INPUT_COLUMN_DATA = os.path.join(os.getcwd(), "artifacts", "med_ins_column_data.json")
