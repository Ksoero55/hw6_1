from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Phone

class PhoneListView(ListView):
    model = Phone
    template_name = 'catalog/catalog_list.html'  # Шаблон списка
    context_object_name = 'phones'
    paginate_by = 10  # Опционально: пагинация, если много телефонов

    def get_queryset(self):
        queryset = super().get_queryset()
        sort = self.request.GET.get('sort', 'name')  # По умолчанию по имени (алфавитно)

        if sort == 'name':
            queryset = queryset.order_by('name')  # Алфавитный порядок
        elif sort == 'price_asc':
            queryset = queryset.order_by('price')  # Цена по возрастанию
        elif sort == 'price_desc':
            queryset = queryset.order_by('-price')  # Цена по убыванию

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_sort'] = self.request.GET.get('sort', 'name')  # Для подсветки активной сортировки
        return context

class PhoneDetailView(DetailView):
    model = Phone
    template_name = 'catalog/catalog_detail.html'  # Шаблон детали
    context_object_name = 'phone'
    slug_field = 'slug'  # Используем slug для URL
    slug_url_kwarg = 'slug'
