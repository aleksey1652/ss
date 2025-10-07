from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('kbs_pructs/', views.kbs_pructs, name='kbs_pructs'),
     path('kbs_text/<int:kb_id>/', views.kbs_text, name='kbs_text'),
]
