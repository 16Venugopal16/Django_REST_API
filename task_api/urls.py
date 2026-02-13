from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from rest_framework.authtoken.views import obtain_auth_token

def home(request):
    return HttpResponse("API is running. Go to /api/tasks/")

urlpatterns = [
    path('', home),  # Home page
    path('admin/', admin.site.urls),

    # Task APIs
    path('api/', include('tasks.urls')),

    # Token Authentication (Login API)
    path('api/token/', obtain_auth_token),
]
