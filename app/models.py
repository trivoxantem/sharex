from django.db import models

# Create your models here.

# transfer/models.py

import uuid
from datetime import timedelta
from django.db import models
from django.utils import timezone


class FileTransfer(models.Model):
    """Handles 6-digit one-time file sharing"""
    key = models.CharField(max_length=6, unique=True)
    file = models.FileField(upload_to='uploads/')
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(minutes=10)

    def __str__(self):
        return f"{self.key} ({'used' if self.is_used else 'active'})"


class SharedLink(models.Model):
    """Handles link-based sharing with UUID (valid for 48 hours)"""
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    file = models.FileField(upload_to='shared/')
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(hours=48)

    def __str__(self):
        return f"Link {self.uuid} (expires: {self.created_at + timedelta(hours=48)})"
