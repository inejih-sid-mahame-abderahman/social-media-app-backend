from django.db import models
from django.contrib.auth.models import User
class Feature(models.Model):
  name=models.CharField(max_length=50, unique=True)
  def __str__(self):
        return self.name
class Interaction(models.Model):
   user = models.ForeignKey(User, on_delete=models.CASCADE)
   feature = models.ForeignKey(Feature, on_delete=models.CASCADE)
   timestamp = models.DateTimeField(auto_now_add=True)
   feedback = models.TextField(blank=True, null=True)
   def __str__(self):
        return f"{self.user.username} -> {self.feature.name}"
   