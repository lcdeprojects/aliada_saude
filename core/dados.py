#!/usr/bin/env python
"""
Database Reader Program for Aliada Saúde Medical Records
This program provides various functions to read and analyze the medical database.
"""

import os
import sys

import django

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'newproject.settings')
django.setup()

from core.models import MedicalRecord, PatientRecord, User


class DatabaseReader:
    """Main class for reading and analyzing the medical database."""
    
    def __init__(self):
        self.patient_count = PatientRecord.objects.count()
        self.medical_record_count = MedicalRecord.objects.count()
        self.user_count = User.objects.count()
    
    def show_summary(self):
        """Display database summary statistics."""
        print("=" * 60)
        print("ALIADA SAÚDE - DATABASE SUMMARY")
        print("=" * 60)
        print(f"Total Patients: {self.patient_count}")
        print(f"Total Medical Records: {self.medical_record_count}")
        print(f"Total Users: {self.user_count}")
        print("Database: SQLite")
        print("=" * 60)
    

if __name__ == "__main__":
    DatabaseReader().show_summary()