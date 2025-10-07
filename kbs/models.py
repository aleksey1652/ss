from django.db import models
#


class KbsProduct(models.Model):


    name = models.CharField(max_length=50, db_index=True, verbose_name='Название',
    null=True, blank=True)
    short_descr = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Коротко')
    cash = models.PositiveIntegerField(db_index=True, verbose_name='Цена', default=0)
    cover1 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото1')
    cover2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото2')
    cover3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото3')
    url = models.URLField(null=True, blank=True, max_length=300, verbose_name='URL')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'КБС продукти'
        verbose_name = 'КБС продукт'


class KbsProductText(models.Model):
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

    products = models.ForeignKey(   KbsProduct, on_delete=models.CASCADE,
                                    related_name="text",
                                    related_query_name="text",
                                    verbose_name='Послуга')

    def __str__(self):
        return self.paragraph

    class Meta:
        verbose_name_plural = 'Текст'
        verbose_name = 'Текст'

#
