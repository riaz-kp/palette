from django.shortcuts import render, redirect, get_object_or_404
from .forms import UploadForm
from .models import UploadedImage

def upload_view(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()  # model's save will compute colors
            return redirect('palette:detail', pk=obj.pk)
    else:
        form = UploadForm()
    items = UploadedImage.objects.order_by('-uploaded_at')[:8]
    return render(request, "palette/upload.html", {"form": form, "items": items})

def detail_view(request, pk):
    item = get_object_or_404(UploadedImage, pk=pk)
    return render(request, "palette/detail.html", {"item": item})
