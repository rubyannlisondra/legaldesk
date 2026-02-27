from django.db import models
from django.conf import settings


class Case(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('on_hold', 'On Hold'),
        ('closed', 'Closed'),
        ('dismissed', 'Dismissed'),
        ('settled', 'Settled'),
    ]

    CASE_TYPE_CHOICES = [
        ('civil', 'Civil'),
        ('criminal', 'Criminal'),
        ('family', 'Family'),
        ('corporate', 'Corporate'),
        ('labor', 'Labor'),
        ('immigration', 'Immigration'),
        ('intellectual_property', 'Intellectual Property'),
        ('real_estate', 'Real Estate'),
        ('tax', 'Tax'),
        ('other', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    case_number = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    case_type = models.CharField(max_length=50, choices=CASE_TYPE_CHOICES, default='civil')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')

    assigned_lawyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='assigned_cases',
        limit_choices_to={'role__in': ['lawyer', 'admin']}
    )
    team_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='case_team',
        blank=True
    )

    court_name = models.CharField(max_length=255, blank=True)
    court_case_number = models.CharField(max_length=100, blank=True)
    judge_name = models.CharField(max_length=100, blank=True)

    date_filed = models.DateField(null=True, blank=True)
    date_opened = models.DateField(auto_now_add=True)
    date_closed = models.DateField(null=True, blank=True)

    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_cases'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.case_number} - {self.title}"

    @property
    def status_badge(self):
        badge_map = {
            'open': 'success',
            'in_progress': 'primary',
            'on_hold': 'warning',
            'closed': 'secondary',
            'dismissed': 'danger',
            'settled': 'info',
        }
        return badge_map.get(self.status, 'secondary')

    @property
    def priority_badge(self):
        badge_map = {
            'low': 'secondary',
            'medium': 'info',
            'high': 'warning',
            'urgent': 'danger',
        }
        return badge_map.get(self.priority, 'secondary')


class CaseNote(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='case_notes')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    content = models.TextField()
    is_private = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Note on {self.case.case_number} by {self.author}"
