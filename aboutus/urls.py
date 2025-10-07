from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('us/<str:kind_id>/', views.us, name='us'),
]
