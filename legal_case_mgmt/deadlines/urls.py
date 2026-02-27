from django.urls import path
from . import views

urlpatterns = [
    path('', views.deadline_list, name='deadline_list'),
    path('case/<int:case_pk>/add/', views.deadline_create, name='deadline_create'),
    path('<int:pk>/toggle/', views.deadline_toggle, name='deadline_toggle'),
    path('<int:pk>/delete/', views.deadline_delete, name='deadline_delete'),
]
