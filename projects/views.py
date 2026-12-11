from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Project


# DinkUp, Fateful Night in Foster, and Delish Recipes, in display order.
FEATURED_PROJECT_IDS = (4, 2, 1)


def home(request):
    projects_by_id = Project.objects.in_bulk(FEATURED_PROJECT_IDS)
    featured_projects = [
        projects_by_id[project_id]
        for project_id in FEATURED_PROJECT_IDS
        if project_id in projects_by_id
    ]
    return render(request, 'projects/home.html', {
        'featured_projects': featured_projects,
    })


def about(request):
    return render(request, 'projects/about.html')


def project_list(request):
    projects = Project.objects.all()
    return render(request, 'projects/projects.html', {
        'projects': projects
    })


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/project_detail.html', {
        'project': project
    })


def skills(request):
    return render(request, 'projects/skills.html')


def resume(request):
    return render(request, 'projects/resume.html')


def contact(request):
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks for reaching out. Your message was sent.')
            return redirect('contact')

    return render(request, 'projects/contact.html', {'form': form})
