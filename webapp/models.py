from django.db import models

class Guestbook(models.Model):
    STATUS_CHOICES = [
    ('active', 'Активно'),
    ('blocked', 'Заблокировано'),
    ]

    user_name = models.CharField(max_length=100,
                                 verbose_name='Имя автора')
    user_email = models.EmailField(max_length=100,
                                   verbose_name='Почта автора')
    user_text = models.TextField(verbose_name='Текст записи')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20,
                              choices=STATUS_CHOICES,
                              default='active',
                              verbose_name='Статус')

    def __str__(self):
        return self.user_name


