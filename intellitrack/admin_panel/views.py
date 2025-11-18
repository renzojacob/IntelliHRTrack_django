from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test

def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def dashboard(request):
    return render(request, 'admin/dashboard_final.html')

@login_required
@user_passes_test(is_admin)
def ai_final(request):
    return render(request, 'admin/ai_final.html')

@login_required
@user_passes_test(is_admin)
def biometrics(request):
    return render(request, 'admin/BiometricsAndAttendance_final.html')

@login_required
@user_passes_test(is_admin)
def employees(request):
    return render(request, 'admin/employee_final.html')

@login_required
@user_passes_test(is_admin)
def leave(request):
    return render(request, 'admin/leave_final.html')

@login_required
@user_passes_test(is_admin)
def pay(request):
    return render(request, 'admin/pay.html')

@login_required
@user_passes_test(is_admin)
def reports(request):
    return render(request, 'admin/report_final.html')

@login_required
@user_passes_test(is_admin)
def schedule(request):
    return render(request, 'admin/schedule_final.html')

@login_required
@user_passes_test(is_admin)
def system(request):
    return render(request, 'admin/system_final.html')