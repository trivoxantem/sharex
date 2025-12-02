from django.contrib import admin
from .models import FileTransfer, SharedLink

# Register your models here.

admin.site.register(FileTransfer)
admin.site.register(SharedLink)