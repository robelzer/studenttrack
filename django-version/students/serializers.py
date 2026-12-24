from rest_framework import serializers
 
from .models import Student
 
 
class StudentSerializer(serializers.ModelSerializer):
    status = serializers.CharField(read_only=True)
 
    class Meta:
        model = Student
        fields = ["id", "name", "hours", "attendance", "previous", "status"]
