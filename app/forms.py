from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Project, DailyReport, Labour, LabourAttendance

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'role', 'mobile')

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'target_completion_date': forms.DateInput(attrs={'type': 'date'}),
            'site_address': forms.Textarea(attrs={'rows': 3}),
            'neighbour_issues': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

class DailyReportForm(forms.ModelForm):
    class Meta:
        model = DailyReport
        fields = '__all__'
        widgets = {
            'report_date': forms.DateInput(attrs={'type': 'date'}),
            'work_done': forms.Textarea(attrs={'rows': 4}),
            'problems': forms.Textarea(attrs={'rows': 3}),
            'plan_for_tomorrow': forms.Textarea(attrs={'rows': 3}),
        }

class LabourForm(forms.ModelForm):
    class Meta:
        model = Labour
        fields = '__all__'

class LabourAttendanceForm(forms.ModelForm):
    class Meta:
        model = LabourAttendance
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }