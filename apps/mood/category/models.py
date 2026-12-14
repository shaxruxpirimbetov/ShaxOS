from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"mood category {self.name}"

    class Meta:
        verbose_name = "Mood Categories"
        verbose_name_plural = "Mood Categories"
        ordering = ['-created_at']