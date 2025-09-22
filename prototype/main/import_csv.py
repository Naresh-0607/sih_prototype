import csv
import os
import sys
import django

# Add project root to sys.path
sys.path.append(r"D:/Django 2.0/SIH Prototype/prototype")

# Change working directory to project root
os.chdir(r"D:/Django 2.0/SIH Prototype/prototype")

# Set Django settings module and setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prototype.settings')
django.setup()

from main.models import Report

# Path to your CSV
CSV_PATH = os.path.join(os.path.dirname(__file__), 'villages_new.csv')

# Import CSV into database
with open(CSV_PATH, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            Report.objects.create(
                village=row['village'],
                mean_prob=float(row['mean_prob']),
                max_cases=float(row['max_cases']),
                total_cases=float(row['total_cases']),
                risk=row['risk'],  # String field
                lat=float(row['lat']),
                lon=float(row['lon'])
            )
        except Exception as e:
            print(f"Skipping row {row['village']}: {e}")

print("CSV imported successfully!")
