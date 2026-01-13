from django.urls import path
from .views import student_list, student_details

urlpatterns = [
    path('student/',student_list),
    path('students/<int:id>/', student_details),
]