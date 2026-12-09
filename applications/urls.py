from django.urls import path
from .import views

app_name = 'applications'

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_application, name='add_application'),
    path('edit/<int:application_id>/', views.edit_application, name='edit_application'),
    path('delete/<int:application_id>/', views.delete_application, name='delete_application'),
]