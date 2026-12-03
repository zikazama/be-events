from django.utils import timezone
from drf_spectacular.utils import OpenApiExample, extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import CulturalEvent
from .serializers import HealthResponseSerializer, UpcomingEventsResponseSerializer

HEALTH_EXAMPLE = OpenApiExample(
    'Contoh response health',
    value={'service': 'be-events', 'status': 'ok'},
    response_only=True,
    status_codes=['200'],
)

UPCOMING_EVENTS_EXAMPLE = OpenApiExample(
    'Contoh response agenda mendatang',
    value={
        'events': [
            {
                'title': 'Festival Harmoni Nusantara',
                'summary': 'Pentas lintas budaya, pasar komunitas, dan pertunjukan musik tradisi-kontemporer.',
                'category': 'Festival',
                'location': 'Jakarta',
                'mode': 'Hibrida',
                'startAt': '2026-12-10T09:00:00+07:00',
                'endAt': '2026-12-10T21:00:00+07:00',
                'registrationUrl': '#kolaborasi',
                'featured': True,
            },
            {
                'title': 'Lokakarya Digitalisasi Koleksi Museum',
                'summary': 'Pelatihan praktik dokumentasi, metadata, dan publikasi digital untuk pengelola museum.',
                'category': 'Pelatihan',
                'location': 'Yogyakarta',
                'mode': 'Luring',
                'startAt': '2026-12-15T08:30:00+07:00',
                'endAt': '2026-12-15T16:00:00+07:00',
                'registrationUrl': '#kolaborasi',
                'featured': False,
            },
        ],
    },
    response_only=True,
    status_codes=['200'],
)


@extend_schema(
    summary='Health check events service',
    description=(
        'Memeriksa apakah events service aktif.\n\n'
        'Contoh request:\n\n'
        '```http\n'
        'GET /api/events/health/ HTTP/1.1\n'
        'Host: localhost:8002\n'
        '```\n\n'
        'Endpoint publik ini tidak memiliki query parameter atau request body.'
    ),
    responses=HealthResponseSerializer,
    examples=[HEALTH_EXAMPLE],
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
    description=(
        'Mengembalikan maksimal enam agenda budaya yang belum berakhir, dengan agenda unggulan diprioritaskan.\n\n'
        'Contoh request:\n\n'
        '```http\n'
        'GET /api/events/upcoming/ HTTP/1.1\n'
        'Host: localhost:8002\n'
        'Accept: application/json\n'
        '```\n\n'
        'Endpoint publik ini tidak memiliki query parameter atau request body.'
    ),
    responses=UpcomingEventsResponseSerializer,
    examples=[UPCOMING_EVENTS_EXAMPLE],
    auth=[],
)
@api_view(['GET'])
def upcoming_events(request):
    now = timezone.now()
    events = CulturalEvent.objects.filter(end_at__gte=now)[:6]
    if not events:
        events = CulturalEvent.objects.all()[:6]
    return Response({'events': [serialize_event(item) for item in events]})
