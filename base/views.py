from django.http import HttpRequest, JsonResponse
from django.shortcuts import render, get_object_or_404, redirect

from .models import BioSection, Skill, Counter, MyService, JobTitle, Education, Experience, Project, Post, Certificate,ContactInfo
from .forms import ContactMessageForm


# Create your views here.

def home_views(request: HttpRequest):
    bio_section = BioSection.objects.first()
    skills = Skill.objects.all()
    my_services = MyService.objects.all()
    counters = Counter.objects.all()
    job_title = JobTitle.objects.first()
    educations = Education.objects.all().order_by('-id')
    experiences = Experience.objects.all().order_by('-id')
    projects = Project.objects.all()
    posts = Post.objects.all().order_by('-id')
    certificates = Certificate.objects.all().order_by('-id')
    contact_info = ContactInfo.objects.first()
    form = ContactMessageForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return JsonResponse({
            'success': True,
            'message': 'پیام شما با موفقیت ارسال شد',
            'redirect': '/'
        })

    context = {
        'bio_section': bio_section,
        'skills': skills,
        'my_services': my_services,
        'counters': counters,
        'job_title': job_title,
        'educations': educations,
        'experiences': experiences,
        'projects': projects,
        'posts': posts,
        'certificates': certificates,
        'contact_info': contact_info,
        'form': form,
    }

    return render(request, 'base/home.html', context)


def project_detail_view(request: HttpRequest, pk):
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
    return render(request, 'base/project_detail.html', context)


def blog_detail(request: HttpRequest, pk):
    bio_section = BioSection.objects.first()
    skills = Skill.objects.all()
    my_services = MyService.objects.all()
    post = get_object_or_404(Post, pk=pk)

    context = {
        'bio_section': bio_section,
        'skills': skills,
        'my_services': my_services,
        'post': post
    }
    return render(request, 'base/blog_detail.html', context)
