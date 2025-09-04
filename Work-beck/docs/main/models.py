from django.db import models


class Note(models.Model):
    subject = models.CharField(max_length=100, verbose_name="Предмет")
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject}: {self.title}"