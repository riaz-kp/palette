from django import forms
from .models import UploadedImage

class UploadForm(forms.ModelForm):
    class Meta:
        model = UploadedImage
        fields = ['title', 'image']

    def clean_image(self):
        img = self.cleaned_data.get('image')
        if img:
            # Basic validation
            if img.size > 6 * 1024 * 1024:
                raise forms.ValidationError("Image file too large ( >6MB )")
            return img
        return img
