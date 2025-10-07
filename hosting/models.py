from django.db import models
#


class TariffPackage(models.Model):

    title = models.CharField(max_length=150, db_index=True, verbose_name='Название',
    null=True, blank=True)
    only_text = models.BooleanField(db_index=True, verbose_name='только_iнфо', default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Тарифные_пакеты'
        verbose_name = 'Тарифный_пакет'
        ordering = ['-only_text','title']


class HostingPrice(models.Model):

    title = models.CharField(max_length=150, db_index=True, verbose_name='Название',
    null=True, blank=True)
    short_descr = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Коротко')
    one = models.PositiveIntegerField(db_index=True, verbose_name='1_user', default=0)
    two = models.PositiveIntegerField(db_index=True, verbose_name='2_user', default=0)
    three = models.PositiveIntegerField(db_index=True, verbose_name='3_user', default=0)
    four = models.PositiveIntegerField(db_index=True, verbose_name='4_user', default=0)
    five = models.PositiveIntegerField(db_index=True, verbose_name='5_user', default=0)
    ten = models.PositiveIntegerField(db_index=True, verbose_name='less_than_10', default=0)

    only_title = models.BooleanField(db_index=True, verbose_name='iнфо_поле', default=False)
    main = models.BooleanField(db_index=True, verbose_name='головне', default=True)
    advanced = models.BooleanField(db_index=True, verbose_name='додаткове', default=False)

    package = models.ForeignKey( TariffPackage, on_delete=models.CASCADE,
                                related_name="tags",
                                related_query_name="tags",
                                verbose_name='Тарифный_пакет',
                                null=True, blank=True
                                )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Хостинг'
        verbose_name = 'Хостинг'
        ordering = ['only_title','title']


class PackageText(models.Model):
    paragraph = models.CharField(null=True, blank=True,max_length=300,
    db_index=True, verbose_name='Абзац')
    content = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Текст',
    help_text=  "Используйте метку [img] для вставки картинки из поля cover1."
                "Для списков используйте [ul]...[/ul] и [li]...[/li].")
    cover1 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото1')
    cover2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото2')
    cover3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото3')

    package = models.ForeignKey(TariffPackage, on_delete=models.CASCADE,
                                related_name="text",
                                related_query_name="text",
                                verbose_name='Продукт')

    def __str__(self):
        return self.paragraph

    class Meta:
        verbose_name_plural = 'Текст'
        verbose_name = 'Текст'
