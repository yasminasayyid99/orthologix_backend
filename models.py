from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# User model for surgeons/admins
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50))  # 'surgeon' or 'admin'
    surgeries = db.relationship('Surgery', backref='user', lazy=True)

# Surgery model
class Surgery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.String(50))
    procedure_type = db.Column(db.String(100))
    date = db.Column(db.String(50))
    outcome_score = db.Column(db.Float)  # KOOS/HOOS
    complication = db.Column(db.String(200))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
