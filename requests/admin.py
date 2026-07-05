from django.contrib import admin
from .models import Request

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'created_at', 'status']
    list_filter = ['status']
    search_fields = ['full_name']