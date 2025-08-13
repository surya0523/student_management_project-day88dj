from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentListView, StudentCreateView, StudentViewSet

# Create a router and register our ViewSets with it.
router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = [
    # HTML views
    path('', StudentListView.as_view(), name='student_list'),
    path('add/', StudentCreateView.as_view(), name='student_add'),

    # DRF API views
    path('api/', include(router.urls)),
]
