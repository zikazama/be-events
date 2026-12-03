from django.urls import path
from .views import health, upcoming_events

urlpatterns = [
    path('health/', health, name='events-health'),
    path('upcoming/', upcoming_events, name='upcoming-events'),
]
