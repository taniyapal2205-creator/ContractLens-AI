from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_contracts, name='upload_contracts'),
]