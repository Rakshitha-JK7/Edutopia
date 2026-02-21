from django.urls import path
from . import views

urlpatterns = [
    path('admin/', views.admin_dashboard, name='crm_admin_dashboard'),
    path('admin/add-partner/', views.add_partner, name='crm_add_partner'),
    path('partner/', views.partner_dashboard, name='crm_partner_dashboard'),
]
