from django.http import HttpResponse
from django.urls import path, re_path
from django.views.generic.base import RedirectView


def home(request):
    return HttpResponse("", content_type="text/html")


NOVO_SITE = "https://confeitaria.sopihub.com.br"

urlpatterns = [
    path("", home, name="home"),
    # As páginas da confeitaria mudaram para a Hostinger (confeitaria.sopihub.com.br).
    re_path(r"^confeitaria/?$", RedirectView.as_view(url=NOVO_SITE + "/", permanent=True, query_string=True)),
    re_path(r"^confeitaria/(?P<resto>.*)$", RedirectView.as_view(url=NOVO_SITE + "/%(resto)s", permanent=True, query_string=True)),
]
