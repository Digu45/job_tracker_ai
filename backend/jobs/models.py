from django.db import models
from django.contrib.auth.models import User  #→ Django ka built-in User model import kar. Registration/Login ke liye ready-made model

class JobApplication(models.Model):

    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('interview', 'Interview'),
        ('offer', 'Offer'),
        ('rejected', 'Rejected'),
    ]

    # Har application ek user se linked hogi
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    company_name = models.CharField(max_length=200)
    job_role = models.CharField(max_length=200)
    job_description = models.TextField(blank=True) #blank=True mtlb ye field optional hai
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='applied'
    )
    date_applied = models.DateField(auto_now_add=True)
    interview_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    ai_suggestion = models.TextField(blank=True)

    class Meta:
        ordering = ['-date_applied'] #Newest job pehle dikhegi by default

    def __str__(self):
        return f"{self.company_name} - {self.job_role}"