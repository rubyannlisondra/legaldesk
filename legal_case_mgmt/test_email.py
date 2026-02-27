import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'legal_case_mgmt.settings')
django.setup()

from django.core.mail import send_mail

send_mail(
    'Test from LegalDesk',
    'This is a test email.',
    'pippa9046@gmail.com',
    ['arksandcrafts13@gmail.com'],
    fail_silently=False,
)
print('Email sent successfully!')