from django.db import models
import uuid

class Wallet(models.Model):
    uuid = models.UUIDField(primary_key=True, unique=True, default=uuid.uuid4)
    balance = models.IntegerField(default=0)
