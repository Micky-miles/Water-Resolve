from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


# -------------------------------------
#  CHOICE CONSTANTS
# -------------------------------------
ISSUE_TYPES = [
    ('water_leak', 'Water Leak'),
    ('burst_pipe', 'Burst Pipe'),
    ('no_water', 'No Water Supply'),
    ('low_pressure', 'Low Water Pressure'),
    ('contaminated_water', 'Contaminated/Dirty Water'),
    ('sewage_issue', 'Sewage Issue'),
    ('meter_problem', 'Water Meter Problem'),
    ('other', 'Other'),
]

PRIORITY_LEVELS = [
    ('emergency', 'Emergency (Immediate attention needed)'),
    ('high', 'High (Within 24 hours)'),
    ('medium', 'Medium (Within 2–3 days)'),
    ('low', 'Low (Within a week)'),
]

STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('In Progress', 'In Progress'),
    ('Completed', 'Completed'),
]


# -------------------------------------
#  WATER ISSUE REPORT MODEL
# -------------------------------------
class WaterIssueReport(models.Model):

    technician = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='assigned_issues'
    )

    # Personal Info
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    location = models.CharField(max_length=255)

    # Issue Info
    issue_type = models.CharField(max_length=50, choices=ISSUE_TYPES)
    priority = models.CharField(max_length=20, choices=PRIORITY_LEVELS)
    description = models.TextField()

    # Status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # Photo
    photo = models.ImageField(upload_to='issue_photos/', blank=True, null=True)

    # Timestamp
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.issue_type}"


# -------------------------------------
#  CUSTOM TECHNICIAN USER MODEL
# -------------------------------------
class YourCustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username
