from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'employee/dashboard.html')

@login_required
def analytics(request):
    return render(request, 'employee/analytics.html')

@login_required
def attendance(request):
    return render(request, 'employee/attendance.html')

@login_required
def leave(request):
    return render(request, 'employee/leave.html')

@login_required
def notification(request):
    return render(request, 'employee/notification.html')

@login_required
def payroll(request):
    return render(request, 'employee/payroll.html')

@login_required
def schedule(request):
    return render(request, 'employee/schedule.html')

@login_required
def user(request):
    return render(request, 'employee/user.html')