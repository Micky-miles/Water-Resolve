from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Landing Page
    path('', views.landingpage, name='landingpage'),

    # User report CRUD
    path('reportuser/', views.report, name='report'),
    path('reports/', views.report_list, name='report_list'),
    path('reports/update/<int:id>/', views.report_update, name='report_update'),
    path('reports/delete/<int:id>/', views.report_delete, name='report_delete'),

    # Technician Authentication
    path('tech/login/', views.techlogin, name='techlogin'),
    path('tech/register/', views.techregister, name='techregister'),

    # Technician Dashboard
    path('tech_dashboard/', views.techdashboard, name='techdashboard'),

    # Technician Issue Actions (VERY IMPORTANT)
    path('tech/issue/start/<int:id>/', views.start_issue, name='start_issue'),
    path('tech/issue/complete/<int:id>/', views.complete_issue, name='complete_issue'),


]
