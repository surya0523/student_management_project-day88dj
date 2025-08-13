from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    """
    A serializer for the Student model.
    """
    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'grade', 'email']
