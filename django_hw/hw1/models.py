from django.db import models
from django.utils.text import slugify

# Create your models here.
class Phone(models.Model):
    id = models.AutoField(primary_key=True)  # Основной ключ
    name = models.CharField(max_length=100)  # Название телефона
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Цена
    image = models.URLField()  # Ссылка на изображение
    release_date = models.DateField()  # Дата выпуска
    lte_exists = models.BooleanField()  # Наличие LTE
    slug = models.SlugField(unique=True, blank=True)  # Slug, уникальный, генерируется из name
    def save(self, *args, **kwargs):
        # Автоматическая генерация slug из name, если он не задан
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name