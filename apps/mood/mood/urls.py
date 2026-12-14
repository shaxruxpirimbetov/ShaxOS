from django.urls import path
from . import views

urlpatterns = [
    path("", views.MoodListCreateAPIView.as_view()),
    path("<int:pk>/", views.MoodDetailAPIView.as_view()),
]