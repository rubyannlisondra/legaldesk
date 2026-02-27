from django.urls import path
from . import views

urlpatterns = [
    path('case/<int:case_pk>/add/', views.party_add, name='party_add'),
    path('<int:pk>/edit/', views.party_edit, name='party_edit'),
    path('<int:pk>/delete/', views.party_delete, name='party_delete'),
]
