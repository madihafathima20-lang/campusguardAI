
from django.contrib import admin
from django.contrib.auth.models import User
from .models import StaffAccessRequest, VideoIncident, Notification


@admin.register(StaffAccessRequest)
class StaffAccessRequestAdmin(admin.ModelAdmin):

    list_display = (
        'full_name',
        'email',
        'employee_id',
        'department',
        'designation',
        'status',
        'requested_at'
    )

    list_filter = ('status', 'department')

    search_fields = (
        'full_name',
        'email',
        'employee_id'
    )

    def save_model(self, request, obj, form, change):

        super().save_model(request, obj, form, change)

        if obj.status == 'Approved':

            User.objects.get_or_create(
                username=obj.employee_id,
                defaults={
                    'email': obj.email,
                    'first_name': obj.full_name
                }
            )


@admin.register(VideoIncident)
class VideoIncidentAdmin(admin.ModelAdmin):

    list_display = (
        'camera_name',
        'building',
        'floor',
        'uploaded_by',
        'uploaded_at',
        'result',
        'review_status'
    )

    list_filter = (
        'result',
        'review_status',
        'building',
        'floor'
    )

    list_editable = ('review_status',)

    search_fields = (
        'camera_name',
        'building',
        'floor'
    )


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        'recipient',
        'incident',
        'message',
        'created_at',
        'is_read'
    )

    list_filter = ('is_read', 'created_at')

    search_fields = ('message', 'recipient__username')
admin.site.site_header = "CampusGuard AI - Administrator"
admin.site.site_title = "CampusGuard AI Admin"
admin.site.index_title = "Administrator Dashboard"