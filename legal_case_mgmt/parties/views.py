from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django import forms
from .models import Party


class PartyForm(forms.ModelForm):
    class Meta:
        model = Party
        fields = ['party_type', 'first_name', 'last_name', 'organization', 'email', 'phone', 'address', 'notes']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 2}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'


@login_required
def party_add(request, case_pk):
    from cases.models import Case
    case = get_object_or_404(Case, pk=case_pk)
    form = PartyForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        party = form.save(commit=False)
        party.case = case
        party.save()
        messages.success(request, 'Party added successfully.')
        return redirect('case_detail', pk=case_pk)
    return render(request, 'parties/party_form.html', {'form': form, 'case': case})


@login_required
def party_edit(request, pk):
    party = get_object_or_404(Party, pk=pk)
    form = PartyForm(request.POST or None, instance=party)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Party updated.')
        return redirect('case_detail', pk=party.case.pk)
    return render(request, 'parties/party_form.html', {'form': form, 'case': party.case, 'party': party})


@login_required
def party_delete(request, pk):
    party = get_object_or_404(Party, pk=pk)
    case_pk = party.case.pk
    if request.method == 'POST':
        party.delete()
        messages.success(request, 'Party removed.')
    return redirect('case_detail', pk=case_pk)
