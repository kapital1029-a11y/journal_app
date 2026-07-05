from django.db import models

class Request(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В работе'),
        ('closed', 'Закрыта'),
    ]
    
    full_name = models.CharField(max_length=200, verbose_name='ФИО')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    description = models.TextField(verbose_name='Описание проблемы')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Статус')
    
    def __str__(self):
        return f"{self.full_name} - {self.status}"
