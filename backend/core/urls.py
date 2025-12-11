from django.urls import path
from .views import home, team

urlpatterns = [
    path("", home, name="home"),
    path("team.html", team, name="team"),
]

