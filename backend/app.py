from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

# Add root directory to path to import ml module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ml.inference import CattlePredictor
from backend.routes.api import api_bp
from backend.database import init_db

app = Flask(__name__)
CORS(app) # Enable CORS for all routes

# Initialize Database
init_db()

# Initialize Predictor
# We initialize it here so it loads once
app.predictor = CattlePredictor()

# Register Blueprints
app.register_blueprint(api_bp, url_prefix='/api')

@app.route('/')
def home():
    return jsonify({"message": "Cattle Breed Recognition API Running"})

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(os.path.join(app.root_path, '../uploads'), filename)

if __name__ == '__main__':
    # Ensure upload directory exists
    os.makedirs(os.path.join(os.path.dirname(__file__), '../uploads'), exist_ok=True)
    app.run(debug=True, port=5000)
