from django.db import models
from django.conf import settings


class Document(models.Model):
    DOC_TYPE_CHOICES = [
        ('pleading', 'Pleading'),
        ('motion', 'Motion'),
        ('order', 'Court Order'),
        ('contract', 'Contract'),
        ('evidence', 'Evidence'),
        ('correspondence', 'Correspondence'),
        ('report', 'Report'),
        ('other', 'Other'),
    ]

    case = models.ForeignKey('cases.Case', on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=255)
    doc_type = models.CharField(max_length=30, choices=DOC_TYPE_CHOICES, default='other')
    file = models.FileField(upload_to='documents/%Y/%m/')
    description = models.TextField(blank=True)
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_confidential = models.BooleanField(default=False)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} ({self.case.case_number})"

    @property
    def file_extension(self):
        return self.file.name.split('.')[-1].upper() if '.' in self.file.name else 'FILE'

    @property
    def file_icon(self):
        ext = self.file_extension.lower()
        icons = {
            'pdf': 'bi-file-pdf text-danger',
            'doc': 'bi-file-word text-primary',
            'docx': 'bi-file-word text-primary',
            'xls': 'bi-file-excel text-success',
            'xlsx': 'bi-file-excel text-success',
            'jpg': 'bi-file-image text-info',
            'jpeg': 'bi-file-image text-info',
            'png': 'bi-file-image text-info',
        }
        return icons.get(ext, 'bi-file-earmark text-secondary')
