from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender', 'blood_group', 'doctor', 'disease', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter full name'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter age', 'min': 1
            }),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'blood_group': forms.Select(attrs={'class': 'form-control'}),
            'doctor': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Attending doctor name'
            }),
            'disease': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Diagnosis / disease'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': '10-digit phone number'
            }),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and age <= 0:
            raise forms.ValidationError('Age must be a positive number.')
        return age

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError('Phone number must be exactly 10 digits.')
        return phone
