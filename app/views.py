# Create your views here.
# app/views.py

import random
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.http import HttpResponse, Http404
from django.conf import settings
from django.core.files.storage import default_storage
from django.urls import reverse
from django.contrib import messages

from .models import FileTransfer, SharedLink
from .forms import FileUploadForm, AccessCodeForm


# Generate a random 6-digit code
def generate_six_digit_code():
    return ''.join(random.choices('0123456789', k=6))


# Home page
def home(request):
    x = 2.0
    return render(request, 'index.html')


# SEND: Upload file and generate 6-digit key
def send_file(request):
    generated_code = None

    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            key = generate_six_digit_code()
            while FileTransfer.objects.filter(key=key).exists():
                key = generate_six_digit_code()

            instance = form.save(commit=False)
            instance.key = key
            instance.save()
            generated_code = key
    else:
        form = FileUploadForm()

    return render(request, 'send.html', {
        'form': form,
        'random_code': generated_code
    })


# RECEIVE: Enter 6-digit code to download
def receive_file(request):
    file_url = None
    if request.method == 'POST':
        form = AccessCodeForm(request.POST)
        if form.is_valid():
            key = form.cleaned_data['key']
            try:
                transfer = FileTransfer.objects.get(key=key, is_used=False)
                if transfer.is_expired():
                    transfer.delete()
                    form.add_error(None, "Code expired")
                else:
                    file_url = transfer.file.url
                    transfer.is_used = True
                    transfer.save()
            except FileTransfer.DoesNotExist:
                form.add_error(None, "Invalid or used code")
    else:
        form = AccessCodeForm()

    return render(request, 'receive.html', {
        'form': form,
        'file_url': file_url
    })


# Generate a sharable link
def generate_link(request):
    file_url = None
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            shared = SharedLink.objects.create(file=request.FILES['file'])
            file_url = request.build_absolute_uri(
                reverse('transfer:download_link', args=[str(shared.uuid)])
            )
    else:
        form = FileUploadForm()

    return render(request, 'send.html', {
        'form': form,
        'link_url': file_url
    })


# Access the download link
def download_link(request, uuid):
    shared = get_object_or_404(SharedLink, uuid=uuid)
    if shared.is_expired():
        raise Http404("Link expired")
    return render(request, 'download.html', {
        'file': shared.file
    })

