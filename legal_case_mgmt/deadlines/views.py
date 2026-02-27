from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django import forms
from .models import Deadline


class DeadlineForm(forms.ModelForm):
    class Meta:
        model = Deadline
        fields = ['title', 'deadline_type', 'due_date', 'due_time', 'description', 'location', 'assigned_to']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'due_time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'


@login_required
def deadline_list(request):
    deadlines = Deadline.objects.all().select_related('case', 'assigned_to')
    today = timezone.now().date()
    return render(request, 'deadlines/deadline_list.html', {
        'deadlines': deadlines,
        'today': today,
    })


@login_required
def deadline_create(request, case_pk):
    from cases.models import Case
    case = get_object_or_404(Case, pk=case_pk)
    form = DeadlineForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        deadline = form.save(commit=False)
        deadline.case = case
        deadline.created_by = request.user
        deadline.save()
        messages.success(request, 'Deadline added.')
        return redirect('case_detail', pk=case_pk)
    return render(request, 'deadlines/deadline_form.html', {'form': form, 'case': case})


@login_required
def deadline_toggle(request, pk):
    deadline = get_object_or_404(Deadline, pk=pk)
    deadline.is_completed = not deadline.is_completed
    deadline.completed_at = timezone.now() if deadline.is_completed else None
    deadline.save()
    messages.success(request, 'Deadline status updated.')
    return redirect(request.META.get('HTTP_REFERER', 'deadline_list'))


@login_required
def deadline_delete(request, pk):
    deadline = get_object_or_404(Deadline, pk=pk)
    case_pk = deadline.case.pk
    if request.method == 'POST':
        deadline.delete()
        messages.success(request, 'Deadline deleted.')
    return redirect('case_detail', pk=case_pk)
