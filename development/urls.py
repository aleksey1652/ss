from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('dev_group/', views.dev_group, name='dev_group'),
    path('current_dev/<int:dev_id>/', views.current_dev,
    name='current_dev'),
 ]
