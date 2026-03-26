from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Main pages
    path('', views.home, name='home'),
    path('add/', views.add_application, name='add_application'),
    path('job/<int:pk>/', views.detail_application, name='detail'),
    path('job/<int:pk>/edit/', views.edit_application, name='edit'),
    path('job/<int:pk>/delete/', views.delete_application, name='delete_application'),
    path('job/<int:pk>/status/', views.update_status, name='update_status'),
    path('job/<int:pk>/analyze/', views.analyze_job, name='analyze_job'),
]