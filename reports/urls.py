from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_list_view, name='report_list'),
]