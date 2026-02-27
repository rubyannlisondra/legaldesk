from django.db import models
from django.conf import settings


class Deadline(models.Model):
    DEADLINE_TYPE_CHOICES = [
        ('hearing', 'Court Hearing'),
        ('filing', 'Filing Deadline'),
        ('response', 'Response Due'),
        ('trial', 'Trial Date'),
        ('meeting', 'Client Meeting'),
        ('deposition', 'Deposition'),
        ('mediation', 'Mediation'),
        ('other', 'Other'),
    ]

    case = models.ForeignKey('cases.Case', on_delete=models.CASCADE, related_name='deadlines')
    title = models.CharField(max_length=255)
    deadline_type = models.CharField(max_length=20, choices=DEADLINE_TYPE_CHOICES, default='other')
    due_date = models.DateField()
    due_time = models.TimeField(null=True, blank=True)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='deadlines'
    )
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    reminder_sent = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_deadlines'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['due_date', 'due_time']

    def __str__(self):
        return f"{self.title} - {self.due_date}"

    @property
    def is_overdue(self):
        from django.utils import timezone
        today = timezone.now().date()
        return not self.is_completed and self.due_date < today

    @property
    def urgency_class(self):
        from django.utils import timezone
        from datetime import timedelta
        today = timezone.now().date()
        if self.is_completed:
            return 'success'
        if self.due_date < today:
            return 'danger'
        if self.due_date <= today + timedelta(days=3):
            return 'warning'
        return 'primary'
