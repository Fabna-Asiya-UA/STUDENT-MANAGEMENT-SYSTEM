from django import forms
from .models import AddStudent

class AddStudentForm(forms.ModelForm):
    class Meta:
        model = AddStudent
        fields = ['name', 'email', 'course', 'join_date']


        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
            'course' :forms.TextInput(attrs={'class':'form-control'}),
            'join_date' :forms.DateInput(attrs={'type':'date'}),
        }