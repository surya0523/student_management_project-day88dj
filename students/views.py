from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy

from rest_framework import viewsets
from .models import Student
from .forms import StudentForm
from .serializers import StudentSerializer

class StudentListView(ListView):
    """
    View to display a list of all students.
    """
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'

class StudentCreateView(CreateView):
    """
    View to create a new student.
    """
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

# DRF API ViewSet
class StudentViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for viewing and editing student instances.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
