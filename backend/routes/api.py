from flask import Blueprint, request, jsonify, current_app
import os
import uuid
import json
from backend.database import get_db

api_bp = Blueprint('api', __name__)

# Load Breed Data
BREED_DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/breeds.json')
breeds_cache = {}

def load_breed_data():
    global breeds_cache
    if not breeds_cache:
        try:
            with open(BREED_DATA_PATH, 'r') as f:
                data = json.load(f)
                breeds_cache = {b['id']: b for b in data}
        except Exception as e:
            print(f"Error loading breed data: {e}")

@api_bp.route('/predict', methods=['POST'])
def predict_breed():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    # Save file temporarily
    ext = os.path.splitext(file.filename)[1]
    filename = str(uuid.uuid4()) + ext
    upload_folder = os.path.join(current_app.root_path, '../uploads')
    os.makedirs(upload_folder, exist_ok=True)
    filepath = os.path.join(upload_folder, filename)
    file.save(filepath)

    # Predict
    result = current_app.predictor.predict(filepath)
    
    if result.get('invalid'):
        return jsonify(result), 200 # Return 200 but with error message as requested for the UI to handle
    
    # Enrich with breed info
    load_breed_data()
    breed_id = result.get('breed')
    if breed_id:
        # Try exact match, then replace spaces with underscores
        breed_info = breeds_cache.get(breed_id)
        if not breed_info:
            normalized_id = breed_id.replace(' ', '_')
            breed_info = breeds_cache.get(normalized_id, {})
        
        result['info'] = breed_info

    result['image_url'] = f"/uploads/{filename}"
    
    return jsonify(result)

@api_bp.route('/breeds', methods=['GET'])
def get_breeds():
    load_breed_data()
    return jsonify(list(breeds_cache.values()))

@api_bp.route('/breeds/<breed_id>', methods=['GET'])
def get_breed_detail(breed_id):
    load_breed_data()
    breed = breeds_cache.get(breed_id)
    if breed:
        return jsonify(breed)
    return jsonify({"error": "Breed not found"}), 404

@api_bp.route('/estimate-value', methods=['POST'])
def estimate_value():
    data = request.json
    breed = data.get('breed')
    age = data.get('age', 5)
    milk_yield = data.get('milk_yield', 10) # Liters per day
    
    # Simple logic for estimation
    base_price = 30000
    if breed in ['Gir', 'Sahiwal']:
        base_price = 50000
    elif breed == 'Murrah':
        base_price = 60000
        
    estimated_price = base_price + (milk_yield * 2000) - (age * 1000)
    
    return jsonify({
        "estimated_price": max(10000, estimated_price),
        "currency": "INR"
    })

@api_bp.route('/records', methods=['POST'])
def add_record():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO cattle_records (farmer_id, breed, confidence, age, health_status, image_path) VALUES (?, ?, ?, ?, ?, ?)",
        (data.get('farmer_id', 1), data.get('breed'), data.get('confidence'), data.get('age'), data.get('health_status'), data.get('image_path'))
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Record saved successfully"})

@api_bp.route('/records', methods=['GET'])
def get_records():
    conn = get_db()
    records = conn.execute("SELECT * FROM cattle_records ORDER BY created_at DESC").fetchall()
    conn.close()
    return jsonify([dict(row) for row in records])
