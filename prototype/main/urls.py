from django.urls import path
from .views import dashboard

urlpatterns = [
    
    path('dashboard/', dashboard, name='dashboard'),  # Home page shows the dashboard
]
