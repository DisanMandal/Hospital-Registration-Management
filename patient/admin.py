from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'gender', 'blood_group', 'doctor', 'disease', 'phone', 'created_at')
    search_fields = ('name', 'doctor', 'disease', 'phone')
    list_filter = ('gender', 'blood_group', 'doctor')
    ordering = ('-created_at',)
    list_per_page = 20
