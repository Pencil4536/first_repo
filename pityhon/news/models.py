from django.db import models

# Create your models here.
class Articles(models.Model):
    title = models.CharField('Название', max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Статья')
    date = models.DateTimeField("Дата публикации")

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'

class Review(models.Model):
    article = models.ForeignKey(Articles, on_delete=models.CASCADE, related_name='reviews')
    author_name = models.CharField('Имя:', max_length=15)
    message = models.CharField('Коментарий', max_length=50)

    def str(self):
        return f'{self.author_name} — {self.message[:30]}'
