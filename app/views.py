import os
from datetime import datetime, timezone

from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse


def home_view(request):
    template_name = 'app/home.html'
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir'),
    }
    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    current_time = datetime.now(timezone.utc).strftime('%H:%M:%S %Z')
    msg = f'Текущее время: {current_time}'
    return HttpResponse(msg, content_type='text/plain; charset=utf-8')


def workdir_view(request):
    entries = sorted(os.listdir())
    return HttpResponse('\n'.join(entries), content_type='text/plain; charset=utf-8')
