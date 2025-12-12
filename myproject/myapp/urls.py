from django.urls import path
from .views import *

urlpatterns = [
    path("", student_form, name="student_form"),
    path("read/", read, name="read"),
    path("update/<int:id>/", update, name="update"),
    path("delete/<int:id>/", delete, name="delete"),
]
