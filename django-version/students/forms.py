from django import forms
 
from .models import Student
 
 
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "hours", "attendance", "previous"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Student name"}),
            "hours": forms.NumberInput(attrs={
                "placeholder": "Study hours / week", "step": "0.5"}),
            "attendance": forms.NumberInput(attrs={
                "placeholder": "Attendance %"}),
            "previous": forms.NumberInput(attrs={
                "placeholder": "Previous score"}),
        }
