from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='employee_dashboard'),
    path('analytics/', views.analytics, name='employee_analytics'),
    path('attendance/', views.attendance, name='employee_attendance'),
    path('leave/', views.leave, name='employee_leave'),
    path('notification/', views.notification, name='employee_notification'),
    path('payroll/', views.payroll, name='employee_payroll'),
    path('schedule/', views.schedule, name='employee_schedule'),
    path('user/', views.user, name='employee_user'),
]