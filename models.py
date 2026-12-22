
from django.db import models
from django.conf import settings


class StaffAccessRequest(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    employee_id = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class VideoIncident(models.Model):

    REVIEW_CHOICES = [
        ('Pending Review', 'Pending Review'),
        ('Confirmed Fight', 'Confirmed Fight'),
        ('False Alarm', 'False Alarm'),
    ]

    video = models.FileField(upload_to='campus_videos/')
    camera_name = models.CharField(max_length=100)
    building = models.CharField(max_length=100)
    floor = models.CharField(max_length=50)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    result = models.CharField(
        max_length=50,
        default='Pending'
    )

    review_status = models.CharField(
        max_length=30,
        choices=REVIEW_CHOICES,
        default='Pending Review'
    )

    def __str__(self):
        return self.camera_name


class Notification(models.Model):

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    incident = models.ForeignKey(
        VideoIncident,
        on_delete=models.CASCADE
    )

    message = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.message
