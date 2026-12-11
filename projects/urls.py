from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views
from .forms import InboxLoginForm

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.project_list, name='projects'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('skills/', views.skills, name='skills'),
    path('resume/', views.resume, name='resume'),
    path('contact/', views.contact, name='contact'),
    path('login/', LoginView.as_view(
        template_name='projects/login.html',
        authentication_form=InboxLoginForm,
        next_page='inbox',
    ), name='inbox_login'),
    path('inbox/', views.inbox, name='inbox'),
    path('logout/', LogoutView.as_view(next_page='home'), name='inbox_logout'),
]
