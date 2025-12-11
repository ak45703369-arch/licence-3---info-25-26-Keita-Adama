from django.urls import path
from .views import process_php

urlpatterns = [
    path("process.php", process_php),
]

