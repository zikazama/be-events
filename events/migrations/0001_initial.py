from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='CulturalEvent',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('title', models.CharField(max_length=160)),
                ('summary', models.TextField()),
                ('category', models.CharField(max_length=80)),
                ('location', models.CharField(max_length=160)),
                ('mode', models.CharField(choices=[('offline', 'Luring'), ('online', 'Daring'), ('hybrid', 'Hibrida')], default='offline', max_length=20)),
                ('start_at', models.DateTimeField()),
                ('end_at', models.DateTimeField()),
                ('registration_url', models.CharField(blank=True, default='#daftar', max_length=200)),
                ('featured', models.BooleanField(default=False)),
                ('order', models.PositiveIntegerField(default=0)),
            ],
            options={'ordering': ['-featured', 'start_at', 'order', 'id']},
        ),
    ]
