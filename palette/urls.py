from django.urls import path
from . import views

app_name = "palette"

urlpatterns = [
    path('', views.upload_view, name='upload'),
    path('detail/<int:pk>/', views.detail_view, name='detail'),
]
