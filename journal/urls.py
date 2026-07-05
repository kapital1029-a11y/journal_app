from django.contrib import admin
from django.urls import path
from requests import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.request_list, name='home'),
]