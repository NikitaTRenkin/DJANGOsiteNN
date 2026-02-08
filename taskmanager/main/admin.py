# taskmanager/main/admin.py
from django.contrib import admin
from django.utils.html import format_html, mark_safe
from .models import Sight


@admin.register(Sight)
class SightAdmin(admin.ModelAdmin):
    # Используем только реальные поля модели + безопасные кастомные поля
    list_display = (
        'name',
        'type_display',
        'rating',
        'address_short',
        'year_built',
        'entrance_fee_display',
        'visitors_per_year',
        'image_preview_small',
        'created_at'
    )

    list_filter = ('type', 'year_built', 'created_at')
    search_fields = ('name', 'address', 'description')

    # Убираем list_editable пока
    readonly_fields = ('created_at', 'updated_at', 'image_preview')

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'description', 'type', 'image')
        }),
        ('Рейтинг и статистика', {
            'fields': ('rating', 'visitors_per_year')
        }),
        ('Местоположение и время', {
            'fields': ('address', 'year_built')
        }),
        ('Стоимость', {
            'fields': ('entrance_fee',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def type_display(self, obj):
        return obj.get_type_display()

    type_display.short_description = 'Тип'

    def address_short(self, obj):
        if obj.address and len(obj.address) > 30:
            return f"{obj.address[:30]}..."
        return obj.address or '-'

    address_short.short_description = 'Адрес'

    def entrance_fee_display(self, obj):
        if obj.entrance_fee == 0:
            return mark_safe('<span style="color: green; font-weight: bold;">Бесплатно</span>')
        return f'{obj.entrance_fee} руб.'

    entrance_fee_display.short_description = 'Стоимость'

    def image_preview_small(self, obj):
        if obj.image:
            try:
                return mark_safe(
                    f'<img src="{obj.image.url}" style="max-height: 50px; max-width: 50px; border-radius: 5px;" />')
            except:
                return "Ошибка"
        return "Нет"

    image_preview_small.short_description = 'Изображение'

    def image_preview(self, obj):
        if obj.image:
            try:
                return mark_safe(
                    f'<img src="{obj.image.url}" style="max-height: 300px; max-width: 100%; border-radius: 10px;" />')
            except:
                return "Ошибка загрузки изображения"
        return "Нет изображения"

    image_preview.short_description = 'Превью'

    ordering = ('name',)
    list_per_page = 20