from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("", content_type="text/html")


urlpatterns = [
    path("", home, name="home"),
]
