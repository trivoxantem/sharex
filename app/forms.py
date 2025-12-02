# transfer/forms.py

from django import forms
from .models import FileTransfer


class FileUploadForm(forms.ModelForm):
    """Form for uploading a file (6-digit key transfer)"""
    class Meta:
        model = FileTransfer
        fields = ['file']


class AccessCodeForm(forms.Form):
    """Form for entering a 6-digit key to download a file"""
    key = forms.CharField(
        max_length=6,
        min_length=6,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter 6-digit code',
            'class': 'form-input'
        })
    )
