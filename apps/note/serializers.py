from rest_framework import serializers
from apps.user.serializers import UserSerializer
from .models import Note

class NoteSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Note
        fields = "__all__"