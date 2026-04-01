print("✅✅✅ pages/urls.py LOADED! ✅✅✅")
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
]