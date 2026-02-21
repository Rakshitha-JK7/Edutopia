from django.shortcuts import render, get_object_or_404
from .models import Department, Subject, Module, Content

def subject_detail(request, dept_slug, sem, subject_slug):
    subject = get_object_or_404(Subject, department__slug=dept_slug, semester=sem, slug=subject_slug)
    modules = subject.modules.all().order_by('number')
    return render(request, 'courses/subject_detail.html', {'subject': subject, 'modules': modules})

def module_options(request, dept_slug, sem, subject_slug, module_number):
    subject = get_object_or_404(Subject, department__slug=dept_slug, semester=sem, slug=subject_slug)
    module = get_object_or_404(Module, subject=subject, number=module_number)
    return render(request, 'courses/module_options.html', {'subject': subject, 'module': module})

def content_view(request, dept_slug, sem, subject_slug, module_number, content_type):
    subject = get_object_or_404(Subject, department__slug=dept_slug, semester=sem, slug=subject_slug)
    module = get_object_or_404(Module, subject=subject, number=module_number)
    contents = Content.objects.filter(module=module, content_type=content_type)
    
    type_display = dict(Content.TYPE_CHOICES).get(content_type, content_type.title())
    
    return render(request, 'courses/content_view.html', {
        'subject': subject,
        'module': module,
        'contents': contents,
        'content_type': content_type,
        'type_display': type_display
    })
