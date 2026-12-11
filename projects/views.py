from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import permission_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache

from .forms import ContactForm
from .models import ContactMessage, Project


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


@never_cache
@staff_member_required(login_url='inbox_login')
@permission_required('projects.view_contactmessage', raise_exception=True)
def inbox(request):
    submissions = ContactMessage.objects.order_by('-received_at', '-pk')
    page = Paginator(submissions, 20).get_page(request.GET.get('page'))
    return render(request, 'projects/inbox.html', {'page': page})
