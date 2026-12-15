from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=64)
    description = models.TextField(null=True, blank=True)
    html = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Game {self.title}"

    class Meta:
        verbose_name_plural = "Games"
        ordering = ["-created_at"]