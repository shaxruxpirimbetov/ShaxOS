from django.contrib.auth import get_user_model
from django.db import models
from apps.mood.category.models import Category
User = get_user_model()

class Mood(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mood_user")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="mood_category")
    title = models.CharField(max_length=100)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Mood {self.title}"

    class Meta:
        verbose_name_plural = "Moods"
        ordering = ["-created_at"]