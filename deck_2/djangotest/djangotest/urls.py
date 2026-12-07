from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from . import views

def home(request):
    return HttpResponse("Hello, Zignuts")
    
urlpatterns = [
    path('admin/', admin.site.urls),
    path("posts/<int:post_id>/", views.post_detail),      # int converter
    path("posts/<slug:slug>/", views.post_by_slug),          # slug converter
    path("posts/<uuid:token>/", views.post_by_token), 
    path('', home)
]
