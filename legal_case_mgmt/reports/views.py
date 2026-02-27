from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from cases.models import Case
from deadlines.models import Deadline
from documents.models import Document
from django.utils import timezone


@login_required
def reports_dashboard(request):
    cases = Case.objects.all()

    # Cases by status
    by_status = list(cases.values('status').annotate(count=Count('id')).order_by('status'))

    # Cases by type
    by_type = list(cases.values('case_type').annotate(count=Count('id')).order_by('-count')[:8])

    # Cases by priority
    by_priority = list(cases.values('priority').annotate(count=Count('id')))

    # Cases by lawyer
    by_lawyer = list(
        cases.filter(assigned_lawyer__isnull=False)
             .values('assigned_lawyer__first_name', 'assigned_lawyer__last_name', 'assigned_lawyer__username')
             .annotate(count=Count('id'))
             .order_by('-count')[:10]
    )

    today = timezone.now().date()
    overdue_deadlines = Deadline.objects.filter(is_completed=False, due_date__lt=today).count()
    upcoming_deadlines = Deadline.objects.filter(is_completed=False, due_date__gte=today).count()

    context = {
        'total_cases': cases.count(),
        'open_cases': cases.filter(status='open').count(),
        'closed_cases': cases.filter(status__in=['closed', 'dismissed', 'settled']).count(),
        'total_documents': Document.objects.count(),
        'overdue_deadlines': overdue_deadlines,
        'upcoming_deadlines': upcoming_deadlines,
        'by_status': by_status,
        'by_type': by_type,
        'by_priority': by_priority,
        'by_lawyer': by_lawyer,
    }
    return render(request, 'reports/dashboard.html', context)
