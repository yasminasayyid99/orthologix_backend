from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from models import db, User, Surgery

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///orthologix.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Home route
@app.route('/')
def home():
    return "Welcome to OrthoLogix — Surgical Outcomes Tracker"

# Register route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return "This is the registration route. Use POST with JSON to register a user."

    data = request.get_json()

    if not all(k in data for k in ('username', 'password', 'role')):
        return jsonify({'error': 'Missing fields'}), 400

    hashed_password = generate_password_hash(data['password'])
    new_user = User(username=data['username'], password=hashed_password, role=data['role'])

    with app.app_context():
        db.session.add(new_user)
        db.session.commit()

    return jsonify({'message': 'User registered successfully'})

# Login route
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    if not all(k in data for k in ('username', 'password')):
        return jsonify({'error': 'Missing username or password'}), 400

    user = User.query.filter_by(username=data['username']).first()

    if user and check_password_hash(user.password, data['password']):
        return jsonify({
            'message': 'Login successful',
            'user_id': user.id,
            'role': user.role
        })
    else:
        return jsonify({'error': 'Invalid username or password'}), 401

# Log surgery route
@app.route('/log-surgery', methods=['POST'])
def log_surgery():
    data = request.get_json()

    if not all(k in data for k in ('patient_id', 'procedure_type', 'date', 'outcome_score', 'complication', 'user_id')):
        return jsonify({'error': 'Missing surgery fields'}), 400

    new_surgery = Surgery(
        patient_id=data['patient_id'],
        procedure_type=data['procedure_type'],
        date=data['date'],
        outcome_score=data['outcome_score'],
        complication=data['complication'],
        user_id=data['user_id']
    )

    with app.app_context():
        db.session.add(new_surgery)
        db.session.commit()

    return jsonify({'message': 'Surgery logged successfully'})

# Create tables when the app starts
with app.app_context():
    db.create_all()

# Run the app
if __name__ == '__main__':
    app.run(debug=True)





