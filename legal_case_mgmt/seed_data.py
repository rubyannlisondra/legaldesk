import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'legal_case_mgmt.settings')

from accounts.models import User
from cases.models import Case, CaseNote
from deadlines.models import Deadline
from parties.models import Party

print("Creating demo users...")

# Admin
admin, _ = User.objects.get_or_create(username='admin', defaults={
    'first_name': 'Admin', 'last_name': 'User', 'role': 'admin',
    'email': 'admin@legaldesk.com', 'department': 'IT'
})
admin.set_password('admin123')
admin.is_staff = True
admin.is_superuser = True
admin.save()

# Lawyers
lawyer1, _ = User.objects.get_or_create(username='jsmith', defaults={
    'first_name': 'James', 'last_name': 'Smith', 'role': 'lawyer',
    'email': 'jsmith@legaldesk.com', 'department': 'Litigation'
})
lawyer1.set_password('lawyer123')
lawyer1.save()

lawyer2, _ = User.objects.get_or_create(username='mreyes', defaults={
    'first_name': 'Maria', 'last_name': 'Reyes', 'role': 'lawyer',
    'email': 'mreyes@legaldesk.com', 'department': 'Litigation'
})
lawyer2.set_password('lawyer123')
lawyer2.save()

# Paralegal
para1, _ = User.objects.get_or_create(username='jcruz', defaults={
    'first_name': 'Juan', 'last_name': 'Cruz', 'role': 'paralegal',
    'email': 'jcruz@legaldesk.com', 'department': 'Litigation'
})
para1.set_password('para123')
para1.save()

# Intern
intern1, _ = User.objects.get_or_create(username='intern1', defaults={
    'first_name': 'Ana', 'last_name': 'Santos', 'role': 'intern',
    'email': 'asantos@legaldesk.com', 'department': 'Litigation'
})
intern1.set_password('intern123')
intern1.save()

print("Creating demo cases...")

today = date.today()

case1, _ = Case.objects.get_or_create(case_number='LIT-2024-001', defaults={
    'title': 'Santos vs. Metro Development Corp.',
    'description': 'Property dispute regarding illegal demolition of residential property.',
    'case_type': 'civil',
    'status': 'in_progress',
    'priority': 'high',
    'assigned_lawyer': lawyer1,
    'court_name': 'Regional Trial Court Branch 12',
    'court_case_number': 'RTC-12-2024-0123',
    'judge_name': 'Hon. Roberto Lim',
    'date_filed': date(2024, 3, 15),
    'created_by': admin,
})

case2, _ = Case.objects.get_or_create(case_number='LIT-2024-002', defaults={
    'title': 'People vs. Garcia - Tax Evasion',
    'description': 'Criminal case involving tax evasion amounting to ₱12.5M.',
    'case_type': 'criminal',
    'status': 'open',
    'priority': 'urgent',
    'assigned_lawyer': lawyer2,
    'court_name': 'Sandiganbayan',
    'court_case_number': 'SB-2024-0456',
    'judge_name': 'Hon. Elena Torres',
    'date_filed': date(2024, 5, 20),
    'created_by': admin,
})

case3, _ = Case.objects.get_or_create(case_number='LIT-2024-003', defaults={
    'title': 'Dela Cruz Family Estate Settlement',
    'description': 'Partition of estate properties among 5 heirs.',
    'case_type': 'family',
    'status': 'open',
    'priority': 'medium',
    'assigned_lawyer': lawyer1,
    'court_name': 'Regional Trial Court Branch 8',
    'date_filed': date(2024, 6, 10),
    'created_by': admin,
})

case4, _ = Case.objects.get_or_create(case_number='LIT-2023-045', defaults={
    'title': 'TechCorp Inc. vs. DataSys Philippines',
    'description': 'Breach of software development contract.',
    'case_type': 'corporate',
    'status': 'closed',
    'priority': 'low',
    'assigned_lawyer': lawyer2,
    'date_filed': date(2023, 8, 5),
    'date_closed': date(2024, 1, 20),
    'created_by': admin,
})

# Add parties
Party.objects.get_or_create(
    case=case1, first_name='Pedro', last_name='Santos',
    defaults={'party_type': 'plaintiff', 'email': 'pedro@email.com', 'phone': '09171234567'}
)
Party.objects.get_or_create(
    case=case1, first_name='Metro Development', last_name='Corp.',
    defaults={'party_type': 'defendant', 'organization': 'Metro Development Corp.'}
)
Party.objects.get_or_create(
    case=case2, first_name='Roberto', last_name='Garcia',
    defaults={'party_type': 'defendant', 'phone': '09281234567'}
)

# Add deadlines
Deadline.objects.get_or_create(
    case=case1, title='File Pre-Trial Brief',
    defaults={
        'deadline_type': 'filing',
        'due_date': today + timedelta(days=7),
        'description': 'Submit pre-trial brief with list of witnesses and exhibits.',
        'assigned_to': lawyer1,
    }
)
Deadline.objects.get_or_create(
    case=case1, title='Preliminary Hearing',
    defaults={
        'deadline_type': 'hearing',
        'due_date': today + timedelta(days=14),
        'location': 'RTC Branch 12, Hall of Justice',
        'assigned_to': lawyer1,
    }
)
Deadline.objects.get_or_create(
    case=case2, title='Response to Prosecution Motion',
    defaults={
        'deadline_type': 'response',
        'due_date': today + timedelta(days=3),
        'description': 'Urgent: File response to motion to dismiss appeal.',
        'assigned_to': lawyer2,
    }
)
Deadline.objects.get_or_create(
    case=case3, title='Inventory of Estate Assets',
    defaults={
        'deadline_type': 'filing',
        'due_date': today - timedelta(days=2),  # Overdue
        'assigned_to': para1,
    }
)

# Add notes
CaseNote.objects.get_or_create(
    case=case1, content='Initial consultation with client. Gathered all property documents.',
    defaults={'author': lawyer1, 'is_private': False}
)
CaseNote.objects.get_or_create(
    case=case1, content='Client has additional witnesses. Will coordinate schedules.',
    defaults={'author': para1, 'is_private': False}
)
CaseNote.objects.get_or_create(
    case=case2, content='CONFIDENTIAL: Client disclosed additional offshore accounts.',
    defaults={'author': lawyer2, 'is_private': True}
)

print("\n✅ Demo data created successfully!")
print("\n📋 Login credentials:")
print("  Admin:    admin / admin123")
print("  Lawyer:   jsmith / lawyer123")
print("  Lawyer:   mreyes / lawyer123")
print("  Paralegal: jcruz / para123")
print("  Intern:   intern1 / intern123")
print("\n🚀 Run: python manage.py runserver")
