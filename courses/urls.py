from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('<slug:dept_slug>/<int:sem>/<slug:subject_slug>/', views.subject_detail, name='subject_detail'),
    path('<slug:dept_slug>/<int:sem>/<slug:subject_slug>/module/<int:module_number>/', views.module_options, name='module_options'),
    path('<slug:dept_slug>/<int:sem>/<slug:subject_slug>/module/<int:module_number>/<str:content_type>/', views.content_view, name='content_view'),
]
