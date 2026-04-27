from django.db import models

from users.models import User

# Create your models here. == таблицы

class ProductCategory(models.Model):  # унаследовали модел
    name = models.CharField(max_length=128, unique=True)
    description = models.TextField(null=True, blank=True)

    class Meta: # доп насторойки
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class Products(models.Model):
    name = models.CharField(max_length=256)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2) # макс число цифр до запят и после
    quantity =models.PositiveIntegerField(default=0) # колво товаров
    image = models.ImageField(upload_to="products_images/", null=True, blank=True)
    category = models.ForeignKey(to=ProductCategory, on_delete=models.CASCADE)

    class Meta: # доп насторойки
        verbose_name = 'product'
        verbose_name_plural = 'products'

    def __str__(self):
        return f'Продукт: {self.name} | Категория: {self.category.name}'
    

class BasketQuerySet(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self) #второй сум мной создан
    
    def total_quantity(self):
        return sum(basket.quantity for basket in self)

    
class Basket(models.Model):                                                 # класс
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    product = models.ForeignKey(to=Products, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=0)
    created_timestamp = models.DateTimeField(auto_now_add=True)

    objects = BasketQuerySet.as_manager()

    def __str__(self):                                                        # метод
        return f'Корзина для {self.user.username} | Продукт: {self.product.name}'
    
    def sum(self):                                                          # Метод
        return self.product.price * self.quantity




#class Sum:
#    def __init__(self, a, b):      объект
#        self.a = a
#        self.b = b
#sum = Sum(1, 2)        объект
#total = sum.a + sum.b