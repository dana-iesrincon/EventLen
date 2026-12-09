from django.db import models

from events.models import Event


class Resource(models.Model):
    TYPE_CHOICES = [
        ("room", "Sala"),
        ("court", "Cancha o pista deportiva"),
        ("instrument", "Instrumento"),
        ("equipment", "Equipamiento"),
        ("other", "Otro"),
    ]

    name = models.CharField(
        "Nombre",
        max_length=150,
    )

    resource_type = models.CharField(
        "Tipo de recurso",
        max_length=20,
        choices=TYPE_CHOICES,
    )

    description = models.TextField(
        "Descripción",
        blank=True,
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="resources",
        verbose_name="Evento",
    )

    active = models.BooleanField(
        "Activo",
        default=True,
    )

    class Meta:
        verbose_name = "Recurso"
        verbose_name_plural = "Recursos"

    def __str__(self):
        return self.name
    