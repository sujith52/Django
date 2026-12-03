from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"

    def to_dict(self):
        return{
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }