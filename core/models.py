import uuid
from django.db import models

class SymptomSession(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    risk_level = models.CharField(max_length=10, blank=True)  # green/yellow/red
    result = models.TextField(blank=True)
    processed = models.BooleanField(default=False)