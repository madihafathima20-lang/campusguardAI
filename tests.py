
from django.urls import path
from . import views

urlpatterns = [
    path('staff-request/', views.staff_request, name='staff_request'),
    path('request-success/', views.request_success, name='request_success'),
    path('staff-login/', views.staff_login, name='staff_login'),
    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('upload-video/', views.upload_video, name='upload_video'),

    path(
        'notification/read/<int:notification_id>/',
        views.mark_notification_read,
        name='mark_notification_read'
    ),
]
