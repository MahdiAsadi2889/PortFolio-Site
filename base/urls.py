from django.contrib import admin
from django.urls import path
from . import views
from .views import project_detail_view

urlpatterns = [
path('',views.home_views),
path('project-detail/<int:pk>/', project_detail_view, name='project_detail')
]