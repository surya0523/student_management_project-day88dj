from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    """
    A ModelForm for the Student model, used to create a new student.
    """
    class Meta:
        model = Student
        fields = ['name', 'age', 'grade', 'email']
