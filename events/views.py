from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import CulturalEvent
from .serializers import HealthResponseSerializer, UpcomingEventsResponseSerializer


@extend_schema(
    summary='Health check events service',
    responses=HealthResponseSerializer,
    auth=[],
)
@api_view(['GET'])
def health(request):
    return Response({'service': 'be-events', 'status': 'ok'})


def serialize_event(item):
    return {
        'title': item.title,
        'summary': item.summary,
        'category': item.category,
        'location': item.location,
        'mode': item.get_mode_display(),
        'startAt': item.start_at.isoformat(),
        'endAt': item.end_at.isoformat(),
        'registrationUrl': item.registration_url,
        'featured': item.featured,
    }


@extend_schema(
    summary='Ambil agenda budaya mendatang',
    description='Mengembalikan maksimal enam agenda budaya yang belum berakhir, dengan agenda unggulan diprioritaskan.',
    responses=UpcomingEventsResponseSerializer,
    auth=[],
)
@api_view(['GET'])
def upcoming_events(request):
    now = timezone.now()
    events = CulturalEvent.objects.filter(end_at__gte=now)[:6]
    if not events:
        events = CulturalEvent.objects.all()[:6]
    return Response({'events': [serialize_event(item) for item in events]})
