from django.urls import path
from . import views

urlpatterns = [
    path("", views.TodoListCreateAPIView.as_view()),
    path("<int:pk>/", views.TodoDetailAPIView.as_view()),
    path("toggle/<int:pk>/", views.ToggleTodoAPIView.as_view()),
]