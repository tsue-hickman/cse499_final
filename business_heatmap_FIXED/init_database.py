#!/usr/bin/env python3
"""
Initialize the database with tables and sample data
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import importlib.util
spec = importlib.util.spec_from_file_location("root_app", "app.py")
root_app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(root_app)
create_app = root_app.create_app

from app.extensions import db
from app.models import User, Demographic

print("="*60)
print("INITIALIZING DATABASE - Business Heat Map")
print("="*60)

flask_app = create_app()

with flask_app.app_context():
    print("\n1. Dropping existing tables...")
    db.drop_all()
    print("   ✓ Done")
    
    print("\n2. Creating tables...")
    db.create_all()
    print("   ✓ Created: user, locations, demographics, search_history, saved_addresses")
    
    print("\n3. Creating demo users...")
    admin = User(username='admin', email='admin@example.com', is_admin=True)
    admin.set_password('admin123')
    db.session.add(admin)
    
    demo = User(username='demo', email='demo@example.com', is_admin=False)
    demo.set_password('demo123')
    db.session.add(demo)
    
    db.session.commit()
    print("   ✓ Created: admin (admin123) and demo (demo123)")
    
    print("\n4. Loading demographic data for 3 locations...")
    demographics = [
        # Leavenworth, KS area (4 ZIP codes)
        {'zip_code': '66048', 'city': 'Leavenworth', 'state': 'KS', 'population': 36628, 'median_income': 52000, 'median_age': 31.5, 'median_home_value': 145000, 'households': 13200, 'latitude': 39.3111, 'longitude': -94.9225},
        {'zip_code': '66027', 'city': 'Fort Leavenworth', 'state': 'KS', 'population': 8500, 'median_income': 48000, 'median_age': 33.2, 'median_home_value': 135000, 'households': 3200, 'latitude': 39.3533, 'longitude': -94.9197},
        {'zip_code': '66043', 'city': 'Lansing', 'state': 'KS', 'population': 11500, 'median_income': 72000, 'median_age': 35.8, 'median_home_value': 185000, 'households': 4100, 'latitude': 39.2486, 'longitude': -94.9002},
        {'zip_code': '66086', 'city': 'Tonganoxie', 'state': 'KS', 'population': 5900, 'median_income': 68000, 'median_age': 36.5, 'median_home_value': 175000, 'households': 2100, 'latitude': 39.1097, 'longitude': -95.0869},
        
        # North Kansas City, MO area (2 ZIP codes)
        {'zip_code': '64116', 'city': 'North Kansas City', 'state': 'MO', 'population': 16740, 'median_income': 45000, 'median_age': 35.8, 'median_home_value': 125000, 'households': 7200, 'latitude': 39.1403, 'longitude': -94.5708},
        {'zip_code': '64117', 'city': 'North Kansas City', 'state': 'MO', 'population': 15155, 'median_income': 42000, 'median_age': 34.5, 'median_home_value': 118000, 'households': 6500, 'latitude': 39.1347, 'longitude': -94.5580},
        
        # Saint Joseph, MO area (7 ZIP codes)
        {'zip_code': '64443', 'city': 'Easton', 'state': 'MO', 'population': 3200, 'median_income': 48000, 'median_age': 38.5, 'median_home_value': 130000, 'households': 1250, 'latitude': 39.7542, 'longitude': -94.6583},
        {'zip_code': '64501', 'city': 'Saint Joseph', 'state': 'MO', 'population': 18200, 'median_income': 42000, 'median_age': 36.5, 'median_home_value': 115000, 'households': 7800, 'latitude': 39.7686, 'longitude': -94.8467},
        {'zip_code': '64503', 'city': 'Saint Joseph', 'state': 'MO', 'population': 12500, 'median_income': 35000, 'median_age': 33.2, 'median_home_value': 95000, 'households': 5600, 'latitude': 39.7253, 'longitude': -94.8686},
        {'zip_code': '64504', 'city': 'Saint Joseph', 'state': 'MO', 'population': 9200, 'median_income': 52000, 'median_age': 38.9, 'median_home_value': 145000, 'households': 3800, 'latitude': 39.7889, 'longitude': -94.8000},
        {'zip_code': '64505', 'city': 'Saint Joseph', 'state': 'MO', 'population': 7500, 'median_income': 48000, 'median_age': 37.5, 'median_home_value': 135000, 'households': 3100, 'latitude': 39.7969, 'longitude': -94.8508},
        {'zip_code': '64506', 'city': 'Saint Joseph', 'state': 'MO', 'population': 5800, 'median_income': 62000, 'median_age': 40.2, 'median_home_value': 175000, 'households': 2400, 'latitude': 39.8056, 'longitude': -94.8333},
        {'zip_code': '64507', 'city': 'Saint Joseph', 'state': 'MO', 'population': 4200, 'median_income': 55000, 'median_age': 39.1, 'median_home_value': 155000, 'households': 1850, 'latitude': 39.7311, 'longitude': -94.8044},
    ]
    
    for data in demographics:
        demo = Demographic(**data)
        db.session.add(demo)
    
    db.session.commit()
    print(f"   ✓ Loaded {len(demographics)} ZIP codes")
    
    print("\n" + "="*60)
    print("✅ DATABASE READY!")
    print("="*60)
    print("\nLocations Available:")
    print("  📍 Leavenworth, KS - 4 ZIP codes")
    print("  📍 North Kansas City, MO - 2 ZIP codes")
    print("  📍 Saint Joseph, MO - 7 ZIP codes")
    print(f"\nTotal: {len(demographics)} ZIP codes across 3 locations")
    print("\nLogin credentials:")
    print("  Admin: admin / admin123")
    print("  User:  demo / demo123")
    print("="*60)