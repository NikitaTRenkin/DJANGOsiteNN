from django.shortcuts import render, redirect
from .forms import SightForm
from .models import Sight
from django.db.models import Avg, Sum, Count, Min, Max
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404


def index(request):
    """Главная страница со списком и фильтрацией"""
    sights = Sight.objects.all()

    # Фильтрация
    type_filter = request.GET.get('type')
    min_rating = request.GET.get('min_rating')
    free_only = request.GET.get('free_only')
    sort_by = request.GET.get('sort', 'name')  # По умолчанию сортировка по названию
    order = request.GET.get('order', 'asc')  # По умолчанию по возрастанию

    if type_filter and type_filter != 'all':
        sights = sights.filter(type=type_filter)

    if min_rating:
        sights = sights.filter(rating__gte=float(min_rating))

    if free_only:
        sights = sights.filter(entrance_fee=0)

    # Сортировка
    if sort_by:
        if order == 'desc':
            sort_by = '-' + sort_by
        sights = sights.order_by(sort_by)

    # Сохраняем параметры для ссылок пагинации
    query_params = request.GET.copy()
    if 'page' in query_params:
        del query_params['page']
    query_string = query_params.urlencode()

    # Пагинация
    paginator = Paginator(sights, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'title': 'Достопримечательности Нижнего Новгорода',
        'page_obj': page_obj,
        'types': Sight.TYPES,
        'current_type': type_filter,
        'sort_by': sort_by.replace('-', '') if sort_by.startswith('-') else sort_by,
        'order': order,
        'query_string': query_string,
    }
    return render(request, 'main/index.html', context)


def about(request):
    return render(request, 'main/about.html')


def create(request):
    error = ''
    if request.method == 'POST':
        form = SightForm(request.POST, request.FILES)  # ДОБАВЛЕНО request.FILES
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            error = 'Пожалуйста, проверьте введенные данные'

    form = SightForm()
    context = {
        'form': form,
        'error': error,
        'title': 'Добавить достопримечательность'
    }
    return render(request, 'main/create.html', context)


def statistics(request):
    """Статистика в агрегированном виде"""
    stats = Sight.objects.aggregate(
        total_sights=Count('id'),
        avg_rating=Avg('rating'),
        total_visitors=Sum('visitors_per_year'),
        avg_entrance_fee=Avg('entrance_fee'),
        min_year=Min('year_built'),
        max_year=Max('year_built'),
    )

    # Статистика по типам
    stats_by_type = Sight.objects.values('type').annotate(
        count=Count('id'),
        avg_rating=Avg('rating'),
        total_visitors=Sum('visitors_per_year'),
        avg_fee=Avg('entrance_fee')
    )

    # Дополнительные вычисления
    high_rating_count = Sight.objects.filter(rating__gte=4.0).count()
    medium_rating_count = Sight.objects.filter(rating__gte=2.0, rating__lt=4.0).count()
    low_rating_count = Sight.objects.filter(rating__lt=2.0).count()

    context = {
        'title': 'Статистика',
        'stats': stats,
        'stats_by_type': stats_by_type,
        'types': Sight.TYPES,
        'high_rating_count': high_rating_count,
        'medium_rating_count': medium_rating_count,
        'low_rating_count': low_rating_count,
    }
    return render(request, 'main/statistics.html', context)


def calculations(request):
    """Вычисления и представление результатов"""
    sights = Sight.objects.all()

    calculations_data = []
    for sight in sights:
        # Расчет отношения рейтинга к стоимости
        if sight.entrance_fee > 0:
            value_for_money = sight.rating / float(sight.entrance_fee)
        else:
            value_for_money = sight.rating * 2

        calculations_data.append({
            'sight': sight,
            'value_for_money': round(value_for_money, 3),
            'popularity': sight.get_popularity(),
            'age': 2024 - sight.year_built if sight.year_built else 'Неизвестно',
        })

    # Сортировка по ценности
    calculations_data.sort(key=lambda x: x['value_for_money'], reverse=True)

    context = {
        'title': 'Расчеты и анализ',
        'calculations': calculations_data,
    }
    return render(request, 'main/calculations.html', context)

def cards_view(request):
    """Простой вид в карточках"""
    sights = Sight.objects.all()
    return render(request, 'main/cards_simple.html', {
        'title': 'Достопримечательности',
        'tasks': sights
    })