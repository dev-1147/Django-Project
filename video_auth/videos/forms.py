from django import forms
from .models import Video

class VideoUploadForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['title', 'description', 'file']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Video Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Video Description'}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
        }
