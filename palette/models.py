from django.db import models
from .utils import extract_dominant_color_pil, soften_color, rgba_string

class UploadedImage(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='uploads/')
    # stored computed colors
    dominant_r = models.PositiveSmallIntegerField(null=True, blank=True)
    dominant_g = models.PositiveSmallIntegerField(null=True, blank=True)
    dominant_b = models.PositiveSmallIntegerField(null=True, blank=True)

    softened_r = models.PositiveSmallIntegerField(null=True, blank=True)
    softened_g = models.PositiveSmallIntegerField(null=True, blank=True)
    softened_b = models.PositiveSmallIntegerField(null=True, blank=True)

    softened_rgba = models.CharField(max_length=50, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def compute_and_store_colors(self):
        if not self.image:
            return
        # make sure file saved on disk (works with default storage)
        path = self.image.path
        dominant = extract_dominant_color_pil(path)
        softened = soften_color(dominant)
        self.dominant_r, self.dominant_g, self.dominant_b = dominant
        self.softened_r, self.softened_g, self.softened_b = softened
        self.softened_rgba = rgba_string(softened, alpha=0.9)
        return self

    def save(self, *args, **kwargs):
        created = self.pk is None
        super().save(*args, **kwargs)
        # compute when created or if explicitly forced by kwargs
        if created or kwargs.get('force_compute', False):
            self.compute_and_store_colors()
            super().save(update_fields=[
                'dominant_r','dominant_g','dominant_b',
                'softened_r','softened_g','softened_b','softened_rgba'
            ])

    def get_softened_color(self):
        return self.softened_rgba or "rgba(128,128,128,0.85)"

    def __str__(self):
        return self.title or f"Upload {self.pk}"
