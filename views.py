import csv
from django.http import HttpResponse
import sys
from pathlib import Path

from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.decorators import login_required

from .forms import StaffAccessForm, VideoUploadForm
from .models import StaffAccessRequest, VideoIncident, Notification


# Connect the main project folder to Python
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from predict_activity import predict_activity


# Staff access request
def staff_request(request):

    if request.method == 'POST':
        form = StaffAccessForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('request_success')

    else:
        form = StaffAccessForm()

    return render(request, 'core/staff_request.html', {'form': form})


# Request success page
def request_success(request):
    return render(request, 'core/request_success.html')


# Staff login
def staff_login(request):

    error = ''

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            approved = StaffAccessRequest.objects.filter(
                email=user.email,
                status='Approved'
            ).exists()

            if approved:
                login(request, user)
                return redirect('staff_dashboard')

        error = 'Invalid login or your access is not approved.'

    return render(request, 'core/staff_login.html', {'error': error})


# Staff dashboard with all campus incidents and notifications
@login_required
def staff_dashboard(request):

    approved = StaffAccessRequest.objects.filter(
        email=request.user.email,
        status='Approved'
    ).exists()

    if not approved:
        return redirect('staff_login')

    # Display all campus incidents to approved staff
    incidents = VideoIncident.objects.all().order_by('-uploaded_at')

    # Display notifications for the logged-in staff member
    notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by('-created_at')

    return render(
        request,
        'core/staff_dashboard.html',
        {
            'incidents': incidents,
            'notifications': notifications
        }
    )


# Upload and analyse surveillance video
@login_required
def upload_video(request):

    approved = StaffAccessRequest.objects.filter(
        email=request.user.email,
        status='Approved'
    ).exists()

    if not approved:
        return redirect('staff_login')

    if request.method == 'POST':

        form = VideoUploadForm(request.POST, request.FILES)

        if form.is_valid():

            incident = form.save(commit=False)
            incident.uploaded_by = request.user
            incident.save()

            try:
                video_path = incident.video.path

                result, score = predict_activity(video_path)

                if result is not None:
                    incident.result = result
                else:
                    incident.result = 'Analysis Failed'

            except Exception as e:
                print("AI Analysis Error:", e)
                incident.result = 'Analysis Failed'

            incident.save()

            # Create notifications when a fight is detected
            if incident.result == 'FIGHT DETECTED':

                User = get_user_model()

                approved_emails = StaffAccessRequest.objects.filter(
                    status='Approved'
                ).values_list('email', flat=True)

                approved_staff = User.objects.filter(
                    email__in=approved_emails,
                    is_active=True
                )

                notifications = []

                for staff in approved_staff:

                    notifications.append(
                        Notification(
                            recipient=staff,
                            incident=incident,
                            message=(
                                f"SECURITY ALERT: Fight detected at "
                                f"{incident.camera_name}, "
                                f"{incident.building}, "
                                f"Floor {incident.floor}."
                            )
                        )
                    )

                Notification.objects.bulk_create(notifications)

            return redirect('staff_dashboard')

    else:
        form = VideoUploadForm()

    return render(
        request,
        'core/upload_video.html',
        {'form': form}
    )


# Mark notification as read
@login_required
@require_POST
def mark_notification_read(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        recipient=request.user
    )

    notification.is_read = True
    notification.save()

    return redirect('staff_dashboard')
# Staff incident review
@login_required
@require_POST
def review_incident(request, incident_id):

    approved = StaffAccessRequest.objects.filter(
        email=request.user.email,
        status='Approved'
    ).exists()

    if not approved:
        return redirect('staff_login')

    incident = get_object_or_404(VideoIncident, id=incident_id)

    status = request.POST.get('review_status')

    if status in ['Confirmed Fight', 'False Alarm']:
        incident.review_status = status
        incident.save()

    return redirect('staff_dashboard')
# Download campus incident report
@login_required
def download_incident_report(request):

    approved = StaffAccessRequest.objects.filter(
        email=request.user.email,
        status='Approved'
    ).exists()

    if not approved:
        return redirect('staff_login')

    incidents = VideoIncident.objects.all().order_by('-uploaded_at')

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename="CampusGuard_Incident_Report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Camera',
        'Building',
        'Floor',
        'Uploaded By',
        'Date',
        'AI Result',
        'Human Verification'
    ])

    for incident in incidents:
        writer.writerow([
            incident.camera_name,
            incident.building,
            incident.floor,
            incident.uploaded_by.username,
            incident.uploaded_at,
            incident.result,
            incident.review_status
        ])

    return response
# CampusGuard AI Homepage
def home(request):
    return render(request, 'core/home.html')