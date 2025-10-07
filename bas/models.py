from django.db import models
#


class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    message = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Повiдомлення')
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"


CHOISE = (
    ('Продукт_BAS', 'Продукт_BAS'),
    ('Услуги', 'Услуги'),
    ('Про нас', 'Про нас'),
    ('Хостинг', 'Хостинг'),
    ('Наши_разработки', 'Наши_разработки'),
    ('Вчасно', 'Вчасно'),
    ('Лицензия', 'Лицензия'),
    ('Контакти', 'Контакти'),
)


class PriceGroups(models.Model):
    title = models.CharField(max_length=50, db_index=True, verbose_name='Имя раздела',
    default='Раздел',)
    descr = models.CharField(null=True, blank=True,max_length=300,
    db_index=True, verbose_name='Описание')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Прайс_BAS_разделы'
        verbose_name = 'Прайс_BAS_раздел'


class Price(models.Model):

    name = models.CharField(max_length=50, db_index=True, verbose_name='Название',
    null=True, blank=True)
    short_descr = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Коротко')
    cash = models.PositiveIntegerField(db_index=True, verbose_name='Цена', default=0)

    groups = models.ForeignKey( PriceGroups, on_delete=models.CASCADE,
                                related_name="tags",
                                related_query_name="tags",
                                verbose_name='Раздел_прайса'
                                )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Прайс_BAS'
        verbose_name = 'Прайс_BAS'


class ProductGroups(models.Model):
    title = models.CharField(max_length=50, db_index=True, verbose_name='Имя раздела',
    default='Раздел',)
    descr = models.CharField(null=True, blank=True,max_length=300,
    db_index=True, verbose_name='Описание')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Продукты_BAS_разделы'
        verbose_name = 'Продукт_BAS_раздел'


class Products(models.Model):

    name = models.CharField(max_length=50, db_index=True, verbose_name='Название',
    null=True, blank=True)
    short_descr = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Коротко')
    cash = models.PositiveIntegerField(db_index=True, verbose_name='Цена', default=0)
    #kind = models.CharField(max_length=50, db_index=True, verbose_name='Вид',
    #choices=CHOISE, default='Продукт_BAS')
    cover1 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото1')
    cover2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото2')
    cover3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото3')
    url = models.URLField(null=True, blank=True, max_length=300, verbose_name='URL')

    price = models.ForeignKey(
                               Price, on_delete=models.PROTECT,
                               related_name="products",
                               related_query_name="products",
                               null=True, blank=True, verbose_name='Связь с прайсом'
                               )

    groups = models.ForeignKey( ProductGroups, on_delete=models.CASCADE,
                                related_name="tags",
                                related_query_name="tags",
                                verbose_name='Раздел'
                                )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Продукты_BAS'
        verbose_name = 'Продукт_BAS'


class ElementsText(models.Model):
    paragraph = models.CharField(null=True, blank=True,max_length=300,
    db_index=True, verbose_name='Абзац')
    content = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Текст',
    help_text=  "Используйте метку [img] для вставки картинки из поля cover1."
                "Для списков используйте <ul>...</ul> и <li>...</li>.")
    cover1 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото1')
    cover2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото2')
    cover3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото3')

    products = models.ForeignKey(   Products, on_delete=models.CASCADE,
                                    related_name="text",
                                    related_query_name="text",
                                    verbose_name='Продукт')

    def __str__(self):
        return self.paragraph

    class Meta:
        verbose_name_plural = 'Текст'
        verbose_name = 'Текст'
