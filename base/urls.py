from django.contrib import admin
from django.urls import path
from . import views
from .views import project_detail_view,blog_detail
app_name = 'base'
urlpatterns = [
    path('', views.home_views, name='home'),
    path('project-detail/<int:pk>/', project_detail_view, name='project_detail'),
    path('blog_detail/<int:pk>/',blog_detail, name='blog_detail')
]
