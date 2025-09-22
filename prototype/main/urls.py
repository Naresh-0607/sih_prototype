from django.urls import path
from .views import dashboard, high_risk

urlpatterns = [
    path('highRisk/', high_risk, name='high_risk'),
    path('dashboard/', dashboard, name='dashboard'), 
]
