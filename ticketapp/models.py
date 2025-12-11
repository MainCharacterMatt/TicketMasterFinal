from django.db import models

class FavoriteEvent(models.Model):
    event_id = models.CharField(max_length=200, unique=True)
    event_name = models.CharField(max_length=300)
    is_favorite = models.BooleanField(default=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.event_name
