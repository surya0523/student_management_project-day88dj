from django.db import models

class Student(models.Model):
    """
    Defines the Student model with required fields.
    """
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

