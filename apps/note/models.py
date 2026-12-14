from django.contrib.auth import get_user_model
from django.db import models
User = get_user_model()

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='note_user')

    title = models.CharField(max_length=255)
    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Note {self.title} by {self.user.username}"

    class Meta:
        verbose_name_plural = "Notes"
        ordering = ["-created_at"]