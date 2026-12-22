from .models import VideoIncident
from django import forms
from .models import StaffAccessRequest


class StaffAccessForm(forms.ModelForm):

    class Meta:
        model = StaffAccessRequest
        fields = [
            'full_name',
            'email',
            'employee_id',
            'department',
            'designation'
        ]
class VideoUploadForm(forms.ModelForm):

    class Meta:
        model = VideoIncident
        fields = ['video', 'camera_name', 'building', 'floor']