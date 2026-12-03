from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CulturalEvent(TimeStampedModel):
    class Mode(models.TextChoices):
        OFFLINE = 'offline', 'Luring'
        ONLINE = 'online', 'Daring'
        HYBRID = 'hybrid', 'Hibrida'

    title = models.CharField(max_length=160)
    summary = models.TextField()
    category = models.CharField(max_length=80)
    location = models.CharField(max_length=160)
    mode = models.CharField(max_length=20, choices=Mode.choices, default=Mode.OFFLINE)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    registration_url = models.CharField(max_length=200, blank=True, default='#daftar')
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-featured', 'start_at', 'order', 'id']

    def __str__(self):
        return self.title
