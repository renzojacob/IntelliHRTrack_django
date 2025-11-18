from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='admin_dashboard'),
    path('ai/', views.ai_final, name='admin_ai'),
    path('biometrics/', views.biometrics, name='admin_biometrics'),
    path('employees/', views.employees, name='admin_employees'),
    path('leave/', views.leave, name='admin_leave'),
    path('pay/', views.pay, name='admin_pay'),
    path('reports/', views.reports, name='admin_reports'),
    path('schedule/', views.schedule, name='admin_schedule'),
    path('system/', views.system, name='admin_system'),
]