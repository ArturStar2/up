from django.db import models

class ProductType(models.Model):
    # Первичный ключ с автоматическим увеличением
    id_product_type = models.AutoField(primary_key=True, verbose_name='ID тип продукции')
    # Наименование типа продукции
    name = models.CharField(max_length=255, verbose_name='Наименование')
    # Коэффициент для расчета материала
    coefficient = models.FloatField(verbose_name='Коэффициент')

    def __str__(self):
        """Строковое представление объекта"""
        return self.name

    class Meta:
        """Метаданные модели"""
        verbose_name = 'Тип продукции'
        verbose_name_plural = 'Типы продукции'


class Region(models.Model):
    """Модель для хранения регионов"""
    id_region = models.AutoField(primary_key=True, verbose_name='ID региона')
    name = models.CharField(max_length=255, verbose_name='Наименование')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Регион'
        verbose_name_plural = 'Регионы'


class City(models.Model):
    """Модель для хранения городов"""
    id_city = models.AutoField(primary_key=True, verbose_name='ID города')
    name = models.CharField(max_length=255, verbose_name='Наименование')
    # Связь с регионом (многие-к-одному)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, verbose_name='Регион')

    def __str__(self):
        return f"{self.name} ({self.region})"

    class Meta:
        verbose_name = 'Город'
        verbose_name_plural = 'Города'


class Street(models.Model):
    """Модель для хранения улиц"""
    id_street = models.AutoField(primary_key=True, verbose_name='ID улицы')
    name = models.CharField(max_length=255, verbose_name='Наименование')
    # Связь с городом (многие-к-одному)
    city = models.ForeignKey(City, on_delete=models.CASCADE, verbose_name='Город')

    def __str__(self):
        return f"{self.name}, {self.city}"

    class Meta:
        verbose_name = 'Улица'
        verbose_name_plural = 'Улицы'


class Index(models.Model):
    """Модель для хранения почтовых индексов"""
    id_index = models.AutoField(primary_key=True, verbose_name='ID индекса')
    name = models.CharField(max_length=20, verbose_name='Наименование')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Индекс'
        verbose_name_plural = 'Индексы'


class Address(models.Model):
    """Модель для хранения адресов"""
    id_address = models.AutoField(primary_key=True, verbose_name='ID адреса')
    # Связь с индексом (многие-к-одному)
    index = models.ForeignKey(Index, on_delete=models.CASCADE, verbose_name='Индекс')
    # Связь с улицей (многие-к-одному)
    street = models.ForeignKey(Street, on_delete=models.CASCADE, verbose_name='Улица')
    # Номер дома
    house = models.CharField(max_length=10, verbose_name='Дом')

    def __str__(self):
        return f"{self.index}, {self.street}, д. {self.house}"

    class Meta:
        verbose_name = 'Адрес'
        verbose_name_plural = 'Адреса'


class PartnerType(models.Model):
    """Модель для хранения типов партнеров"""
    id_partner_type = models.AutoField(primary_key=True, verbose_name='ID тип партнера')
    name = models.CharField(max_length=255, verbose_name='Наименование')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тип партнера'
        verbose_name_plural = 'Типы партнеров'


class Director(models.Model):
    """Модель для хранения информации о директорах"""
    id_director = models.AutoField(primary_key=True, verbose_name='ID директора')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    # Отчество может быть пустым
    middle_name = models.CharField(max_length=100, blank=True, null=True, verbose_name='Отчество')

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name or ''}"

    class Meta:
        verbose_name = 'Директор'
        verbose_name_plural = 'Директоры'


class Product(models.Model):
    """Модель для хранения информации о продукции"""
    id_product = models.AutoField(primary_key=True, verbose_name='ID продукции')
    # Связь с типом продукции (многие-к-одному)
    product_type = models.ForeignKey(ProductType, on_delete=models.CASCADE, verbose_name='Тип продукции')
    name = models.CharField(max_length=255, verbose_name='Наименование')
    # Уникальный артикул продукции
    article = models.CharField(max_length=100, unique=True, verbose_name='Артикул')
    # Минимальная стоимость с точностью до 2 знаков после запятой
    min_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Минимальная стоимость')

    def __str__(self):
        return f"{self.article} - {self.name}"

    class Meta:
        verbose_name = 'Продукция'
        verbose_name_plural = 'Продукция'


class Partner(models.Model):
    """Основная модель для хранения информации о партнерах"""
    id_partner = models.AutoField(primary_key=True, verbose_name='ID партнера')
    # Связь с типом партнера (многие-к-одному)
    partner_type = models.ForeignKey(PartnerType, on_delete=models.CASCADE, verbose_name='Тип партнера')
    name = models.CharField(max_length=255, verbose_name='Наименование')
    # Связь с директором (многие-к-одному)
    director = models.ForeignKey(Director, on_delete=models.CASCADE, verbose_name='Директор')
    # Телефон и email могут быть пустыми
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Телефон')
    email = models.EmailField(blank=True, null=True, verbose_name='Электронная почта')
    # Связь с адресом (многие-к-одному)
    address = models.ForeignKey(Address, on_delete=models.CASCADE, verbose_name='Адрес')
    # ИНН может быть пустым
    inn = models.CharField(max_length=10, blank=True, null=True, verbose_name='ИНН')
    # Рейтинг партнера
    rating = models.IntegerField(default=0, verbose_name='Рейтинг')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Партнер'
        verbose_name_plural = 'Партнеры'


class PartnerProduct(models.Model):
    """Модель для хранения истории продаж продукции партнерами"""
    id_product = models.AutoField(primary_key=True, verbose_name='ID продукта')
    # Связь с продуктом (многие-к-одному)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Продукт')
    # Связь с партнером (многие-к-одному)
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, verbose_name='Партнер')
    # Количество проданной продукции
    product_quantity = models.PositiveIntegerField(verbose_name='Количество продукции')
    # Дата продажи
    sale_date = models.DateField(verbose_name='Дата продажи')

    def __str__(self):
        return f"{self.partner} - {self.product} ({self.product_quantity})"

    class Meta:
        verbose_name = 'Продукт партнера'
        verbose_name_plural = 'Продукты партнеров'

class MaterialType(models.Model):
    """Модель для хранения типов материалов"""
    id_material_type = models.AutoField(primary_key=True, verbose_name='ID тип материала')
    name = models.CharField(max_length=255, verbose_name='Наименование')
    defect = models.FloatField(verbose_name='Процент брака')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тип материала'
        verbose_name_plural = 'Типы материалов'
        db_table = 'pril_materialtype'