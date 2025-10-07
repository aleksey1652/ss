from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('hosting/', views.ss_hosting, name='ss_hosting'),
    path('hosting_pack/<int:pack_id>/', views.hosting_pack, name='hosting_pack'),
    path('hosting_text/<int:pack_id>/', views.ss_hosting_text, name='ss_hosting_text'),
]
