from app.extensions import db
from datetime import datetime

class Demographic(db.Model):
    __tablename__ = 'demographics'
    
    id = db.Column(db.Integer, primary_key=True)
    zip_code = db.Column(db.String(10), unique=True, nullable=False)
    city = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(2), nullable=False)
    population = db.Column(db.Integer, nullable=True)
    median_income = db.Column(db.Integer, nullable=True)
    median_age = db.Column(db.Float, nullable=True)
    median_home_value = db.Column(db.Integer, nullable=True)
    households = db.Column(db.Integer, nullable=True)
    latitude = db.Column(db.Float, nullable=True)  # ADDED!
    longitude = db.Column(db.Float, nullable=True)  # ADDED!
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Demographic {self.zip_code} - {self.city}, {self.state}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'zip_code': self.zip_code,
            'city': self.city,
            'state': self.state,
            'population': self.population,
            'median_income': self.median_income,
            'median_age': self.median_age,
            'median_home_value': self.median_home_value,
            'households': self.households,
            'latitude': self.latitude,
            'longitude': self.longitude
        }
