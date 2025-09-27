# builder/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.pc_builder_view, name='pc_builder'),
]