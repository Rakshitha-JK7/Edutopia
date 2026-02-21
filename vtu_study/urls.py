from django.contrib import admin
from django.urls import path, include
from vtu_study import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('subject/', views.subject_detail, name='subject_detail'),
    path('accounts/', include('accounts.urls')),
    path('blogs/', include('blogs.urls')),
    path('subscriptions/', include('subscriptions.urls')),
    path('payments/', include('payments.urls')),
    path('courses/', include('courses.urls')),
    path('crm/', include('crm.urls')),
]
