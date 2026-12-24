from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
 
 
class Student(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True,
        on_delete=models.CASCADE, related_name="students")
    name = models.CharField(max_length=60)
    hours = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(60)])
    attendance = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)])
    previous = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)])
    created_at = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        ordering = ["-id"]
 
    def __str__(self):
        return self.name
 
    @property
    def status(self):
        if self.attendance < 75 or self.previous < 50:
            return "At risk"
        return "On track"
