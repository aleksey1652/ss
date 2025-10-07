from django.urls import path
from . import views

#!!! потом переделать <str:which> например в slug(см test_foto urls.py)

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('bas_price/', views.bas_price, name='bas_price'),
    path('bas_current_price/<int:group_id>/', views.bas_groupprice_current,
    name='bas_groupprice_current'),
    path('bas_prod/', views.bas_products, name='bas_products'),
    path('bas_products_current/<int:group_id>/', views.bas_products_current,
    name='bas_products_current'),
    path('bas_products_text/<int:prod_id>/<int:group_id>/', views.bas_products_text,
    name='bas_products_text'),
    path("modal-form/", views.modal_form, name="modal_form"),
]
