from django.db import models


class Product(models.Model):
    brand = models.CharField(max_length=155,verbose_name='Название Бренда')
    model = models.CharField(max_length=150,verbose_name="Моделька")
    title = models.CharField(max_length=100,verbose_name="Загаловак")
    description = models.TextField(verbose_name="Описание")
    price = models.CharField(max_length=20,verbose_name="Цена")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренд'



