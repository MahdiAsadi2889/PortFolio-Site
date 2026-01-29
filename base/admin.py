from django.contrib import admin

from .models import BioSection, Skill, MyService, Counter, JobTitle, Education, Experience, Project, ProjectImage, Post, \
    Certificate, ContactInfo, ContactMessage

# Register your models here.

admin.site.register(BioSection)
admin.site.register(MyService)
admin.site.register(Counter)
admin.site.register(JobTitle)
admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Post)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'percentage')


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 8
    max_num = 8


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'client_name', 'service', 'duration')
    inlines = [ProjectImageInline]


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "institute", "date")


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('address', 'email', 'phone')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
