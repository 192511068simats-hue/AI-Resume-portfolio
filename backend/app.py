import os
import uuid
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from config import get_db
from werkzeug.utils import secure_filename
from utils.resume_parser import parse_resume
import tempfile

load_dotenv()

app = Flask(__name__)
# Allow CORS for all domains during development
CORS(app)

db = get_db()
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

# Endpoint to handle resume upload
@app.route('/api/upload-resume', methods=['POST'])
def upload_resume():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file and file.filename.endswith('.pdf'):
        filename = secure_filename(file.filename)
        file_id = str(uuid.uuid4())
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{file_id}_{filename}")
        file.save(save_path)
        
        # Parse PDF
        parsed_data = parse_resume(save_path)
        
        if parsed_data:
            # Save to Database
            portfolio_doc = {
                "file_id": file_id,
                "original_filename": filename,
                "parsed_data": parsed_data,
                "status": "generated"
            }
            db.portfolios.insert_one(portfolio_doc)
            
            # Clean up file
            try:
                os.remove(save_path)
            except Exception as e:
                print("Could not remove temp file:", e)
            
            # Remove MongoDB _id for JSON serialization
            portfolio_doc.pop('_id', None)
            
            return jsonify({"message": "Portfolio generated successfully", "data": portfolio_doc}), 200
        else:
            return jsonify({"error": "Failed to parse resume"}), 500
            
    return jsonify({"error": "Invalid file type. Only PDF is supported."}), 400

# Endpoint to fetch portfolio data for user
@app.route('/api/portfolio-data/<file_id>', methods=['GET'])
def get_portfolio_data(file_id):
    portfolio = db.portfolios.find_one({"file_id": file_id}, {'_id': 0})
    if portfolio:
        return jsonify(portfolio), 200
    return jsonify({"error": "Portfolio not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
