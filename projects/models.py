from django.conf import settings
from django.db import models

STATUS_ACTIVE = "active"
STATUS_COMPLETED = "completed"
STATUS_FROZEN = "frozen"

STATUS_CHOICES = [
    (STATUS_ACTIVE, "Активен"),
    (STATUS_COMPLETED, "Завершён"),
    (STATUS_FROZEN, "Заморожен"),
]

MAX_TITLE_LENGTH = 200
MAX_STATUS_LENGTH = 20


class Project(models.Model):
    title = models.CharField(max_length=MAX_TITLE_LENGTH, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="projects"
    )
    status = models.CharField(
        max_length=MAX_STATUS_LENGTH, choices=STATUS_CHOICES, default=STATUS_ACTIVE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name="participating_projects", blank=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
