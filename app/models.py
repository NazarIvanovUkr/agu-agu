from django.db import models
class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name
class User(models.Model):
    name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    groups = models.CharField(max_length=100, blank=True)
    def __str__(self):
        return f'{self.name}-{self.email}'



# Create your models here.
