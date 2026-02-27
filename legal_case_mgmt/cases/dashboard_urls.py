from django.urls import path
from cases.views import dashboard

urlpatterns = [
    path('', dashboard, name='dashboard'),
]
