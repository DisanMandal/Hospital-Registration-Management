from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('register/', views.register_patient, name='register'),
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/<int:pk>/update/', views.update_patient, name='update_patient'),
    path('patients/<int:pk>/delete/', views.delete_patient, name='delete_patient'),
]
