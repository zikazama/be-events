from rest_framework import serializers


class HealthResponseSerializer(serializers.Serializer):
    service = serializers.CharField()
    status = serializers.CharField()


class CulturalEventSerializer(serializers.Serializer):
    title = serializers.CharField()
    summary = serializers.CharField()
    category = serializers.CharField()
    location = serializers.CharField()
    mode = serializers.CharField()
    startAt = serializers.DateTimeField()
    endAt = serializers.DateTimeField()
    registrationUrl = serializers.CharField()
    featured = serializers.BooleanField()


class UpcomingEventsResponseSerializer(serializers.Serializer):
    events = CulturalEventSerializer(many=True)
