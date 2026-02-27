from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Case, CaseNote
from .forms import CaseForm, CaseNoteForm, CaseFilterForm
from documents.models import Document
from deadlines.models import Deadline
from parties.models import Party


@login_required
def dashboard(request):
    cases = Case.objects.all()
    context = {
        'total_cases': cases.count(),
        'open_cases': cases.filter(status='open').count(),
        'in_progress_cases': cases.filter(status='in_progress').count(),
        'closed_cases': cases.filter(status='closed').count(),
        'urgent_cases': cases.filter(priority='urgent').count(),
        'recent_cases': cases[:5],
        'upcoming_deadlines': Deadline.objects.filter(is_completed=False).order_by('due_date')[:5],
    }
    return render(request, 'cases/dashboard.html', context)


@login_required
def case_list(request):
    form = CaseFilterForm(request.GET)
    cases = Case.objects.all()

    if form.is_valid():
        search = form.cleaned_data.get('search')
        status = form.cleaned_data.get('status')
        case_type = form.cleaned_data.get('case_type')
        priority = form.cleaned_data.get('priority')

        if search:
            cases = cases.filter(
                Q(case_number__icontains=search) |
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(court_name__icontains=search)
            )
        if status:
            cases = cases.filter(status=status)
        if case_type:
            cases = cases.filter(case_type=case_type)
        if priority:
            cases = cases.filter(priority=priority)

    return render(request, 'cases/case_list.html', {'cases': cases, 'form': form})


@login_required
def case_detail(request, pk):
    case = get_object_or_404(Case, pk=pk)
    note_form = CaseNoteForm()

    if request.method == 'POST':
        note_form = CaseNoteForm(request.POST)
        if note_form.is_valid():
            note = note_form.save(commit=False)
            note.case = case
            note.author = request.user
            note.save()
            messages.success(request, 'Note added.')
            return redirect('case_detail', pk=pk)

    notes = case.case_notes.all()
    if not request.user.can_edit_cases:
        notes = notes.filter(is_private=False)

    context = {
        'case': case,
        'note_form': note_form,
        'notes': notes,
        'documents': Document.objects.filter(case=case),
        'deadlines': Deadline.objects.filter(case=case).order_by('due_date'),
        'parties': Party.objects.filter(case=case),
    }
    return render(request, 'cases/case_detail.html', context)


@login_required
def case_create(request):
    if not request.user.can_edit_cases:
        messages.error(request, 'You do not have permission to create cases.')
        return redirect('case_list')
    form = CaseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        case = form.save(commit=False)
        case.created_by = request.user
        case.save()
        form.save_m2m()
        messages.success(request, f'Case {case.case_number} created successfully.')
        return redirect('case_detail', pk=case.pk)
    return render(request, 'cases/case_form.html', {'form': form, 'title': 'Create New Case'})


@login_required
def case_edit(request, pk):
    case = get_object_or_404(Case, pk=pk)
    if not request.user.can_edit_cases:
        messages.error(request, 'You do not have permission to edit cases.')
        return redirect('case_detail', pk=pk)
    form = CaseForm(request.POST or None, instance=case)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Case updated successfully.')
        return redirect('case_detail', pk=pk)
    return render(request, 'cases/case_form.html', {'form': form, 'case': case, 'title': 'Edit Case'})


@login_required
def case_delete(request, pk):
    case = get_object_or_404(Case, pk=pk)
    if request.user.role != 'admin':
        messages.error(request, 'Only admins can delete cases.')
        return redirect('case_detail', pk=pk)
    if request.method == 'POST':
        case.delete()
        messages.success(request, 'Case deleted.')
        return redirect('case_list')
    return render(request, 'cases/case_confirm_delete.html', {'case': case})
