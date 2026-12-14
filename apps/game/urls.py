from django.urls import path
from . import views

urlpatterns = [
    path("", views.GameListCreateAPIView.as_view()),
    path("<int:pk>/", views.GameDetailAPIView.as_view()),
]