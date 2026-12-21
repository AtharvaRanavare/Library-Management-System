from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'full_name', 'email', 'contact_number', 'department', 'year_of_study', 'registration_date']
        widgets = {'registration_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'), 'contact_number': forms.TextInput(attrs={'type': 'tel', 'placeholder': '10–15 digits'})}
    def clean_student_id(self):
        return self.cleaned_data['student_id'].strip().upper()
