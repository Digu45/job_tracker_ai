import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

#Mac pe Python ka SSL certificate properly set nahi hota by default. Groq API secure connection maangti hai but Mac usse verify nahi kar pata

import ssl
ssl._create_default_https_context = ssl._create_unverified_context

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import JobApplication
from .forms import JobApplicationForm, RegisterForm, LoginForm
import urllib.request
import json
from datetime import date


# =====================
# REGISTER
# =====================
def register_view(request):
    # Agar pehle se logged in hai toh home pe bhejo
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   # Register ke baad auto login
            messages.success(request, f'Welcome {user.username}! Account created successfully.')
            return redirect('home')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = RegisterForm()

    return render(request, 'jobs/register.html', {'form': form})

#FLOW:
# register → GET request → Empty form
# User fills → POST → Validate → Save → Login → /home

# =====================
# LOGIN
# =====================
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()

    return render(request, 'jobs/login.html', {'form': form})

# FLOW:
# /login → POST → Check credentials →
# Create session → /home

# =====================
# LOGOUT
# =====================
def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully.')
    return redirect('login')


# =====================
# HOME — Dashboard
# =====================
@login_required(login_url='login')
def home(request):
    applications = JobApplication.objects.filter(user=request.user)

    stats = {
        'total': applications.count(),
        'applied': applications.filter(status='applied').count(),
        'interview': applications.filter(status='interview').count(),
        'offer': applications.filter(status='offer').count(),
        'rejected': applications.filter(status='rejected').count(),
    }

    # Status filter
    status_filter = request.GET.get('status', '')
    if status_filter:
        applications = applications.filter(status=status_filter)

    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        applications = applications.filter(
            company_name__icontains=search_query
        ) | JobApplication.objects.filter(
            user=request.user,
            job_role__icontains=search_query
        )

    # Sort
    sort_by = request.GET.get('sort', '-date_applied')
    applications = applications.order_by(sort_by)

    # List mein convert karo
    applications = list(applications)

    # Countdown loop
    today = date.today()
    for app in applications:
        if app.interview_date and app.status == 'interview':
            delta = (app.interview_date - today).days
            if delta > 0:
                app.countdown = f"🗓 Interview in {delta} day{'s' if delta > 1 else ''}"
                app.countdown_class = "countdown-soon"
            elif delta == 0:
                app.countdown = "🎯 Interview is TODAY!"
                app.countdown_class = "countdown-today"
            else:
                app.countdown = f"✅ Interview was {abs(delta)} day{'s' if abs(delta) > 1 else ''} ago"
                app.countdown_class = "countdown-past"
        else:
            app.countdown = None
            app.countdown_class = ""

    return render(request, 'jobs/home.html', {
        'applications': applications,
        'stats': stats,
        'status_filter': status_filter,
        'search_query': search_query,
        'sort_by': sort_by,
    })

# FLOW:
# /home → Check login → Get user's jobs →
# Calculate stats → Apply filters/search/sort →
# Calculate countdown → Send to template → Show dashboard


# =====================
# ADD Application
# =====================
@login_required(login_url='login')
def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user  # Current user assign karo
            application.save()
            messages.success(request, 'Application added successfully!')
            return redirect('home')
    else:
        form = JobApplicationForm()

    return render(request, 'jobs/add_application.html', {'form': form})

#FLOW:
# /add → GET → Empty form →
# User fills → POST → Validate →
# Assign user → Save → /home



# =====================
# DETAIL Page
# =====================
@login_required(login_url='login')
def detail_application(request, pk):
    # get_object_or_404 — agar id exist nahi karta toh 404 show karo
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    return render(request, 'jobs/detail.html', {'application': application})

# FLOW:
# /job/1/ → Get job with ID=1 →
# Check belongs to current user →
# Show detail page


# =====================
# EDIT Application
# =====================
@login_required(login_url='login')
def edit_application(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application updated!')
            return redirect('detail', pk=pk)
    else:
        form = JobApplicationForm(instance=application)

    return render(request, 'jobs/edit_application.html', {
        'form': form,
        'application': application
    })


# =====================
# DELETE Application
# =====================
@login_required(login_url='login')
def delete_application(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Application deleted.')
    return redirect('home')


# =====================
# UPDATE Status only
# =====================
@login_required(login_url='login')
def update_status(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        application.status = new_status
        application.save()
        messages.success(request, 'Status updated!')
    return redirect('home')


# =====================
# AI ANALYZE
# =====================
@login_required(login_url='login')
def analyze_job(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)

    if not application.job_description:
        messages.warning(request, 'Please add a job description first!')
        return redirect('detail', pk=pk)

    api_key = getattr(settings, 'GROQ_API_KEY', '')

    if not api_key or api_key == 'your-groq-api-key-here':
        messages.error(request, 'Please add your Groq API key in settings.py!')
        return redirect('detail', pk=pk)

    prompt = f"""
You are a career advisor. Analyze this job and provide:
1. Top 5 Required Skills
2. Experience Level needed
3. Resume Tips — 3 specific tips
4. Likely Interview Topics — 3 topics

Job Role: {application.job_role}
Company: {application.company_name}
Description: {application.job_description}

Be concise and practical. Use bullet points.
"""

    try:
        import requests as req
        response = req.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
               "model": "llama-3.3-70b-versatile",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 700,
                "temperature": 0.7
            },
            timeout=15,
            verify=False  # SSL fix for Mac
        )

        if response.status_code == 200:
            result = response.json()
            application.ai_suggestion = result['choices'][0]['message']['content']
            application.save()
            messages.success(request, 'AI analysis complete!')
        elif response.status_code == 401:
            messages.error(request, 'Invalid API key! Check your Groq API key.')
        elif response.status_code == 403:
            messages.error(request, 'API key forbidden! Generate a new key at console.groq.com')
        else:
            messages.error(request, f'API Error: {response.status_code} - {response.text}')

    except Exception as e:
        messages.error(request, f'Error: {str(e)}')

    return redirect('detail', pk=pk)

# FLOW:
# AI Analyze button → POST to /job/1/analyze/ →
# Get job description → Create prompt →
# POST to Groq API → Get AI response →
# Save to database → Show on detail page