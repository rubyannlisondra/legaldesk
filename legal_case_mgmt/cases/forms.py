from django import forms
from .models import Case, CaseNote


class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = [
            'case_number', 'title', 'description', 'case_type', 'status', 'priority',
            'assigned_lawyer', 'team_members', 'court_name', 'court_case_number',
            'judge_name', 'date_filed', 'notes'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 3}),
            'date_filed': forms.DateInput(attrs={'type': 'date'}),
            'team_members': forms.SelectMultiple(attrs={'size': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.SelectMultiple):
                field.widget.attrs['class'] = 'form-select'
            elif not isinstance(field.widget, (forms.CheckboxInput,)):
                field.widget.attrs['class'] = 'form-control'


class CaseNoteForm(forms.ModelForm):
    class Meta:
        model = CaseNote
        fields = ['content', 'is_private']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Add a note...'}),
        }


class CaseFilterForm(forms.Form):
    search = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control', 'placeholder': 'Search cases...'
    }))
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'All Statuses')] + Case.STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    case_type = forms.ChoiceField(
        required=False,
        choices=[('', 'All Types')] + Case.CASE_TYPE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    priority = forms.ChoiceField(
        required=False,
        choices=[('', 'All Priorities')] + Case.PRIORITY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
