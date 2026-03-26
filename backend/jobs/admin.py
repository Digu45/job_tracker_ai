from django.contrib import admin
from .models import JobApplication

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'job_role', 'status', 'user', 'date_applied']
    list_filter = ['status', 'date_applied']
    search_fields = ['company_name', 'job_role', 'user__username']
    readonly_fields = ['date_applied', 'ai_suggestion']