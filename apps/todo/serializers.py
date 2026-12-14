from rest_framework import serializers
from apps.user.serializers import UserSerializer
from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Todo
        fields = "__all__"

class ToggleTodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ["is_done"]