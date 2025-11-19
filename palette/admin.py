from django.contrib import admin
from .models import UploadedImage

@admin.register(UploadedImage)
class UploadedImageAdmin(admin.ModelAdmin):
    list_display = ('id','title','uploaded_at')
    readonly_fields = ('dominant_r','dominant_g','dominant_b','softened_rgba')
