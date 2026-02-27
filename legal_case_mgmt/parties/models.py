from django.db import models


class Party(models.Model):
    PARTY_TYPE_CHOICES = [
        ('client', 'Client'),
        ('plaintiff', 'Plaintiff'),
        ('defendant', 'Defendant'),
        ('witness', 'Witness'),
        ('expert', 'Expert Witness'),
        ('opposing_counsel', 'Opposing Counsel'),
        ('judge', 'Judge'),
        ('other', 'Other'),
    ]

    case = models.ForeignKey('cases.Case', on_delete=models.CASCADE, related_name='parties')
    party_type = models.CharField(max_length=30, choices=PARTY_TYPE_CHOICES, default='client')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    organization = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['party_type', 'last_name']
        verbose_name_plural = 'Parties'

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_party_type_display()})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    @property
    def party_badge(self):
        badge_map = {
            'client': 'primary',
            'plaintiff': 'success',
            'defendant': 'danger',
            'witness': 'info',
            'expert': 'warning',
            'opposing_counsel': 'dark',
            'judge': 'secondary',
            'other': 'light',
        }
        return badge_map.get(self.party_type, 'secondary')
