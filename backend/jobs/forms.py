from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm  #Ye Django ne already banaya hai
from django.contrib.auth.models import User
from .models import JobApplication


# =====================
# REGISTER FORM
# =====================
class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Choose a username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Create password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Confirm password'
        })


# =====================
# LOGIN FORM
# =====================
class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):  #LoginForm banate waqt Django internally kuch values bhejta hai — request, data, etc. Hume pata nahi kitni values aayengi → *args  = Jo bhi positional values aayein → **kwargs = Jo bhi named values aayein
        super().__init__(*args, **kwargs)   
        self.fields['username'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Your username'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Your password'
        })


# =====================
# JOB APPLICATION FORM
# =====================
class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['company_name', 'job_role', 'job_description', 'status', 'interview_date','notes']
        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'e.g. Google, Amazon, TCS'
            }),
            'job_role': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'e.g. Software Engineer, Data Analyst'
            }),
            'job_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Paste full job description here — AI will analyze it!'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select form-select-lg'
            }),
            'interview_date': forms.DateInput(attrs={
    'class': 'form-control',
    'type': 'date',
    'placeholder': 'Interview date (optional)'
}),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any personal notes...'
            }),

        }