from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django import forms
from django.urls import path
from .models import Document


class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['title', 'doc_type', 'file', 'description', 'is_confidential']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'


@login_required
def document_upload(request, case_pk):
    from cases.models import Case
    case = get_object_or_404(Case, pk=case_pk)
    if not request.user.can_manage_documents:
        messages.error(request, 'Permission denied.')
        return redirect('case_detail', pk=case_pk)
    form = DocumentForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        doc = form.save(commit=False)
        doc.case = case
        doc.uploaded_by = request.user
        doc.save()
        messages.success(request, 'Document uploaded successfully.')
        return redirect('case_detail', pk=case_pk)
    return render(request, 'documents/upload.html', {'form': form, 'case': case})


@login_required
def document_delete(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    case_pk = doc.case.pk
    if request.user.role not in ['admin', 'lawyer']:
        messages.error(request, 'Permission denied.')
        return redirect('case_detail', pk=case_pk)
    if request.method == 'POST':
        doc.file.delete(save=False)
        doc.delete()
        messages.success(request, 'Document deleted.')
    return redirect('case_detail', pk=case_pk)


@login_required
def document_list(request):
    from django.db.models import Q
    docs = Document.objects.all().order_by('-uploaded_at')
    search = request.GET.get('search', '')
    if search:
        docs = docs.filter(Q(title__icontains=search) | Q(case__title__icontains=search))
    return render(request, 'documents/document_list.html', {'documents': docs, 'search': search})


urlpatterns = [
    path('', document_list, name='document_list'),
    path('case/<int:case_pk>/upload/', document_upload, name='document_upload'),
    path('<int:pk>/delete/', document_delete, name='document_delete'),
]
