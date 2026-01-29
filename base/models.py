from datetime import date

from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models


# Create your models here.

class MyService(models.Model):
    title = models.CharField(max_length=255, verbose_name='عنوان خدمت')
    description = models.TextField(verbose_name='توضیحات')
    svg_icon = models.TextField()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "خدمت"
        verbose_name_plural = "خدمات"


class JobTitle(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان شغل')

    class Meta:
        verbose_name = "شغل"
        verbose_name_plural = "شغل ها"

    def __str__(self):
        return self.title


class BioSection(models.Model):
    fullName = models.CharField(max_length=150, verbose_name='نام کامل')
    country = models.CharField(max_length=100, verbose_name='کشور')
    city = models.CharField(max_length=100, verbose_name='شهر')
    birth_date = models.DateField()
    jobs_title = models.ManyToManyField(JobTitle)
    introduction = models.TextField(verbose_name='معرفی')
    aboutme = models.TextField(verbose_name='درباره من')
    email = models.EmailField(verbose_name='ایمیل', blank=True)
    tel_url = models.URLField(verbose_name='تلگرام', blank=True)
    linkedin_url = models.URLField(verbose_name='لینکدین', blank=True)
    instagram_url = models.URLField(verbose_name='اینستاگرام', blank=True)
    avatar = models.ImageField(upload_to='avatar/', verbose_name='تصویر آواتار')
    phone_validator = RegexValidator(
        regex=r'^\+?\d{10,15}$',
        message="شماره موبایل معتبر وارد کنید. مثال: 989132220190+"
    )
    phone_number = models.CharField(
        max_length=11,
        validators=[phone_validator],
        blank=True
    )

    @property
    def age(self):
        today = date.today()
        return today.year - self.birth_date.year - (
                (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )

    class Meta:
        verbose_name = "اطلاعات شخصی"
        verbose_name_plural = "اطلاعات شخصی"

    def __str__(self):
        return self.fullName


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام مهارت')
    percentage = models.PositiveIntegerField(verbose_name='درصد مهارت',
                                             validators=[MinValueValidator(0), MaxValueValidator(100)])
    skill_icon = models.ImageField(upload_to='skill/', verbose_name='تصویر مهارت')

    class Meta:
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت ها"

    def __str__(self):
        return self.name


class Counter(models.Model):
    title = models.CharField(max_length=100, verbose_name='عنوان')
    value = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True, null=True, verbose_name='پسوند')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'شمارنده ها'
        verbose_name_plural = 'ماژول شمارنده ها'


class Experience(models.Model):
    name_company = models.CharField(max_length=200, verbose_name='نام شرکت')
    work_of_year = models.CharField(max_length=300, verbose_name='مدت کار')
    name_service = models.CharField(max_length=200, verbose_name='عنوان کاری')
    description = models.TextField(verbose_name='توضیحات')

    class Meta:
        verbose_name = "تجربه کاری"
        verbose_name_plural = "تجربه کاری"

    def __str__(self):
        return self.name_company


class Education(models.Model):
    name_degree = models.CharField(max_length=200, verbose_name='نام مدرک')
    study_period = models.CharField(max_length=200, verbose_name='مدت تحصیل')
    name_university = models.CharField(max_length=200, verbose_name='نام دانشگاه')
    description = models.TextField(verbose_name='توضیحات')

    class Meta:
        verbose_name = "تحصیل"
        verbose_name_plural = "تحصیلات"

    def __str__(self):
        return self.name_degree


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان پروژه')
    main_image = models.ImageField(verbose_name='عکس اصلی')
    client_name = models.CharField(max_length=200, verbose_name='نام مشتری')
    duration = models.CharField(max_length=200, verbose_name='مدت زمان پروژه')
    description = models.TextField(verbose_name='توضیحات')
    created_at = models.DateTimeField(auto_now_add=True)
    service = models.ForeignKey(
        MyService,
        on_delete=models.SET_NULL,
        verbose_name='سرویس',
        related_name='projects_by_service',
        null=True,
        blank=True,
    )

    technologies = models.ManyToManyField(
        Skill,
        verbose_name='تکنولوژی های استفاده شده',
        related_name="projects_by_technology",
    )

    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery"
    )
    image = models.ImageField("عکس گالری", upload_to="projects/gallery/")

    def __str__(self):
        return self.project.title


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان مقاله')
    image = models.ImageField(upload_to="posts/", verbose_name='عکس مقاله')
    author = models.CharField(max_length=200, verbose_name='نویسنده')
    category = models.CharField(max_length=200, verbose_name='دسته بندی')
    content = models.TextField(verbose_name='متن مقاله')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "مقاله"
        verbose_name_plural = "مقاله ها"

    def __str__(self):
        return self.title


class Certificate(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان گواهی نامه')
    image = models.ImageField(upload_to='Certificates/', verbose_name='عکس گواهی')
    institute = models.CharField(max_length=200, blank=True, null=True, verbose_name='محل صدور')
    date = models.DateField(blank=True, null=True, verbose_name='تاریخ صدور')
    url = models.URLField(blank=True, null=True, verbose_name='لینک گواهی نامه')

    class Meta:
        verbose_name = "گواهی نامه"
        verbose_name_plural = "گواهی نامه ها"

    def __str__(self):
        return self.title

class ContactInfo(models.Model):
    address = models.CharField(max_length=100,verbose_name='آدرس')
    email = models.EmailField(verbose_name='ایمیل')
    phone = models.CharField(max_length=11,verbose_name='تلفن')

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'اطلاعات تماس'
        verbose_name_plural = 'اطلاعات تماس با من'

class ContactMessage(models.Model):
    name = models.CharField(max_length=150,verbose_name='نام ')
    email = models.EmailField(verbose_name='ایمیل')
    phone = models.CharField(max_length=11,verbose_name='تلفن')
    subject = models.CharField(max_length=100,verbose_name='موضوع')
    message = models.TextField(verbose_name='پیام')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.subject}'

    class Meta:
        verbose_name = 'پیام ها'
        verbose_name_plural = 'اطلاعات پیام'