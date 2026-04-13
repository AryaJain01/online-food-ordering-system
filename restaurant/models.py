from django.db import models
from accounts.models import User

class MenuItem(models.Model):
    restaurant = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'is_restaurant': True})
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)
    
    # Keeping it simple for college project, using URL or just keeping text
    image_url = models.URLField(blank=True, null=True, help_text="Optional external image URL")

    def __str__(self):
        return f"{self.name} - ${self.price}"
