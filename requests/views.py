from django.shortcuts import render
from .models import Request

def request_list(request):
    all_requests = Request.objects.all().order_by('-created_at')
    return render(request, 'requests/request_list.html', {'requests': all_requests})