from django.contrib import admin
from django.urls import path
from pril import views

urlpatterns = [
    path('', views.partners_list, name='partners_list'),
    path('partner/add/', views.partner_edit, name='partner_add'),
    path('partner/edit/<int:partner_id>/', views.partner_edit, name='partner_edit'),
    path('partner/sales/<int:partner_id>/', views.sales_history, name='sales_history'),
]