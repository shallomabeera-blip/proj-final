"""
URL configuration for NyondoGeneralHardware project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
     path('stock/', views.stock_list_view, name='stock_list'),
    path('stock/<int:pk>/', views.stock_detail_view, name='stock_detail'),
    path('stock/add/', views.stock_add_view, name='stock_add'),
    path('stock/<int:pk>/edit/', views.stock_edit_view, name='stock_edit'),
    path('stock/<int:pk>/delete/', views.stock_delete_view, name='stock_delete'),
    path('stock/report/', views.stock_report_view, name='stock_report'),
     # Supplier URLs
    path('suppliers/', views.supplier_list_view, name='supplier_list'),
    path('suppliers/<int:pk>/', views.supplier_detail_view, name='supplier_detail'),
    path('suppliers/add/', views.supplier_add_view, name='supplier_add'),
    path('suppliers/<int:pk>/edit/', views.supplier_edit_view, name='supplier_edit'),
    path('suppliers/<int:pk>/delete/', views.supplier_delete_view, name='supplier_delete'),
    path('sales/', views.sales_list, name='sales_list'),
    path('sales/add/', views.sale_add, name='sale_add'),
    path('sales/<int:pk>/', views.sale_detail, name='sale_detail'),
    path('sales/<int:pk>/edit/', views.sale_edit, name='sale_edit'),
    path('sales/<int:pk>/delete/', views.sale_delete, name='sale_delete'),
    path('sales/<int:pk>/receipt/', views.sales_receipt, name='sales_receipt'),
    path('members/', views.members_list, name='members_list'),
    path('members/<int:pk>/', views.member_detail, name='member_detail'),
    path('register/', views.register_member, name='register_member'),
    path('deposit/', views.record_deposit, name='record_deposit'),
    path('pickup/', views.record_pickup, name='record_pickup'),
    path('deposit/<int:pk>/receipt/', views.deposit_receipt, name='deposit_receipt'),
    path('pickup/<int:pk>/receipt/', views.pickup_receipt, name='pickup_receipt'),

]
