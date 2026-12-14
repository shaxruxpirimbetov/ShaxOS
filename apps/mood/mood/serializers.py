from rest_framework import serializers
from apps.user.serializers import UserSerializer
from apps.mood.category.models import Category
from .models import Mood

class MoodSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    class Meta:
        model = Mood
        fields = "__all__"