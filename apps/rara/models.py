from django.db import models

# Create your models here.

class Todo(models.Model):

    PRIORITY_CHOICES = [('low', 'Low'),('medium', 'Medium'),('high', 'High'),]
    title = models.CharField(max_length=255,verbose_name="Название")
    description = models.TextField(blank=True,null=True, verbose_name="Описание")
    is_done = models.BooleanField(default=False,verbose_name="Выполнено")
    priority = models.CharField( max_length=10,choices=PRIORITY_CHOICES, default='medium',verbose_name="Приоритет")
    due_date = models.DateTimeField(blank=True, null=True, verbose_name="Дедлайн")
    created_at = models.DateTimeField( auto_now_add=True)
    updated_at = models.DateTimeField( auto_now=True)
    is_deleted = models.BooleanField(default=False)



    def __str__(self):
        return self.title