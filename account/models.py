from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from django.utils.text import slugify

# Create your models here.


from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15)
    age = models.PositiveIntegerField()
    bio = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    slug = models.SlugField(blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username