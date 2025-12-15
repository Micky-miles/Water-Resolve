from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.decorators import login_required
from .models import WaterIssueReport

User = get_user_model()



# ---------------------------------------------------------
# LANDING PAGE
# ---------------------------------------------------------
def landingpage(request):
    return render(request, "landingpage.html")



# ---------------------------------------------------------
# USER REPORT SUBMISSION
# ---------------------------------------------------------
def report(request):
    if request.method == "POST":
        WaterIssueReport.objects.create(
            first_name=request.POST.get("first_name"),
            last_name=request.POST.get("last_name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            location=request.POST.get("location"),
            issue_type=request.POST.get("issue_type"),
            priority=request.POST.get("priority"),
            description=request.POST.get("description"),
            photo=request.FILES.get("photo")
        )
        messages.success(request, "Issue reported successfully!")
        return redirect("landingpage")

    return render(request, "reportuser.html")



# ---------------------------------------------------------
# TECHNICIAN REGISTRATION
# ---------------------------------------------------------
def techregister(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect("techregister")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("techregister")

        user = User.objects.create_user(
            username=username,
            password=password1
        )

        messages.success(request, "Technician registered successfully!")
        return redirect("techlogin")

    return render(request, "techregister.html")



# ---------------------------------------------------------
# TECHNICIAN LOGIN
# ---------------------------------------------------------
def techlogin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Authenticate using Django's built-in method
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("techdashboard")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("techlogin")

    return render(request, "techlogin.html")


# ---------------------------------------------------------
# ADMIN / SUPERVISOR REPOR LIST (FULL CRUD)
# ---------------------------------------------------------
def report_list(request):
    reports = WaterIssueReport.objects.all().order_by("-submitted_at")
    return render(request, "report_list.html", {"reports": reports})



# ---------------------------------------------------------
# UPDATE REPORT (ADMIN)
# ---------------------------------------------------------
def report_update(request, id):
    report = get_object_or_404(WaterIssueReport, id=id)

    if request.method == "POST":
        report.status = request.POST.get("status")
        report.priority = request.POST.get("priority")
        report.description = request.POST.get("description")
        report.save()

        messages.success(request, "Report updated successfully!")
        return redirect("report_list")

    return render(request, "report_update.html", {"report": report})



# ---------------------------------------------------------
# DELETE REPORT (ADMIN)
# ---------------------------------------------------------
def report_delete(request, id):
    report = get_object_or_404(WaterIssueReport, id=id)
    report.delete()
    messages.success(request, "Report deleted!")
    return redirect("report_list")



# ---------------------------------------------------------
# TECHNICIAN START ISSUE
# ---------------------------------------------------------
@login_required
def start_issue(request, id):
    issue = get_object_or_404(WaterIssueReport, id=id)

    issue.status = "In Progress"
    issue.technician = request.user
    issue.save()

    return redirect("techdashboard")



# ---------------------------------------------------------
# TECHNICIAN COMPLETE ISSUE
# ---------------------------------------------------------
@login_required
def complete_issue(request, id):
    issue = get_object_or_404(WaterIssueReport, id=id)

    issue.status = "Completed"
    issue.save()

    return redirect("techdashboard")



# ---------------------------------------------------------
# TECHNICIAN DASHBOARD (FINAL CORRECT VERSION)
# ---------------------------------------------------------
@login_required
def techdashboard(request):
    technician = request.user

    # Only show issues assigned to this particular technician
    issues = WaterIssueReport.objects.filter(technician=technician)

    # Dashboard statistics
    stats = {
        "total": issues.count(),
        "progress": issues.filter(status="In Progress").count(),
        "completed": issues.filter(status="Completed").count(),
    }

    return render(request, "techdashboard.html", {
        "technician": technician,
        "issues": issues,
        "stats": stats,
    })
