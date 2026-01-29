from django.http import HttpRequest
from django.shortcuts import render, get_object_or_404

from .models import BioSection, Skill, Counter, MyService, JobTitle, Education, Experience, Project


# Create your views here.

def home_views(request:HttpRequest):
    bio_section = BioSection.objects.first()
    skills = Skill.objects.all()
    my_services = MyService.objects.all()
    counters = Counter.objects.all()
    job_title = JobTitle.objects.first()
    educations = Education.objects.all().order_by('-id')
    experiences = Experience.objects.all().order_by('-id')
    projects = Project.objects.all()

    context = {
        'bio_section': bio_section,
        'skills': skills,
        'my_services': my_services,
        'counters': counters,
        'job_title': job_title,
        'educations':educations,
        'experiences': experiences,
        'projects': projects
    }

    return render(request, 'base/home.html',context)

def project_detail_view(request:HttpRequest, pk):
    bio_section = BioSection.objects.first()
    skills = Skill.objects.all()
    my_services = MyService.objects.all()
    project = get_object_or_404(Project, pk=pk)

    context = {
        'bio_section': bio_section,
        'skills': skills,
        'my_services': my_services,
        'project': project
    }
    return render(request,'base/project_detail.html', context)