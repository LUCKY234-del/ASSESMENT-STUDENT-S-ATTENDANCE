"""
URL configuration for alinda project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from lucky.views import studentPage, listPage, deleteStudent, viewPage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',studentPage, name='student'),
    path('list/', listPage, name='list'),
    path('delete/<str:student_id>',deleteStudent, name='delete'),
    path('view/<int:student_id>/', viewPage, name="viewPage"),
]
