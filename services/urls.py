from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('service_list/<str:kind_id>/', views.service_list, name='service_list'),
    path('current_serv/<int:serv_pk>/', views.current_serv, name='current_serv'),
    path('advantages/', views.advantages, name='advantages'),
    path('price_itc/', views.price_itc, name='price_itc'),
    path('current_table/<str:key_table>/', views.current_table, name='current_table'),
    path('our_services/', views.our_services, name='our_services'),

]
