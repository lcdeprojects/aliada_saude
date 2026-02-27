from django.contrib import admin
from .models import PatientRecord, MedicalRecord

@admin.register(PatientRecord)
class PatientRecordAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'weight', 'height', 'alergical', 'created_at']
    search_fields = ['name']
    list_filter = ['alergical', 'created_at']

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['patient', 'date', 'description', 'created_at']
    search_fields = ['patient__name', 'description']
    list_filter = ['date', 'created_at']

