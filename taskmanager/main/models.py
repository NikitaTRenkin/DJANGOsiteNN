# taskmanager/main/models.py
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Sight(models.Model):
    TYPES = [
        ('arch', 'Архитектура'),
        ('museum', 'Музей'),
        ('park', 'Парк'),
        ('church', 'Храм'),
        ('monument', 'Памятник'),
        ('other', 'Другое'),
    ]

    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    address = models.CharField('Адрес', max_length=300, blank=True)
    type = models.CharField('Тип', max_length=20, choices=TYPES, default='other')
    rating = models.FloatField(
        'Рейтинг',
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        default=0
    )
    year_built = models.IntegerField('Год постройки', null=True, blank=True)
    entrance_fee = models.DecimalField(
        'Стоимость входа (руб.)',
        max_digits=8,
        decimal_places=2,
        default=0
    )
    visitors_per_year = models.IntegerField(
        'Посетителей в год',
        default=0,
        validators=[MinValueValidator(0)]
    )
    image = models.ImageField(
        'Изображение',
        upload_to='sights/',
        blank=True,
        null=True,
        help_text='Загрузите изображение достопримечательности'
    )
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # Добавьте, если нет

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Достопримечательность'
        verbose_name_plural = 'Достопримечательности'
        ordering = ['name']

    def get_popularity(self):
        """Вычисление популярности"""
        if self.visitors_per_year > 1000000:
            return "Очень высокая"
        elif self.visitors_per_year > 500000:
            return "Высокая"
        elif self.visitors_per_year > 100000:
            return "Средняя"
        else:
            return "Низкая"