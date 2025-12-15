from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/<int:job_id>/apply/', views.apply_job, name='apply_job'),
    path('jobs/<int:job_id>/success/', views.application_success, name='application_success'),
    path('jobs/<int:job_id>/already-applied/', views.already_applied, name='already_applied'),
    path('my-applications/', views.my_applications, name='my_applications'),
]

