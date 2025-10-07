from django.db import models
#


CHOISE = (
    ('Про_нас', 'Про_нас'),
    ('Контакти', 'Контакти'),
    ('Новини', 'Новини'),
)


class SimplePage(models.Model):
    title = models.CharField(max_length=150, db_index=True, verbose_name='Название',
    null=True, blank=True)
    kind = models.CharField(max_length=50, db_index=True, verbose_name='Вид',
    choices=CHOISE, default='Про_нас')
    only_text = models.BooleanField(db_index=True,
    verbose_name='только_iнфо', default=False)
    url = models.URLField(null=True, blank=True, max_length=300, verbose_name='URL')

    fon = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Задний фон')

    head = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Шапка')
    other = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Карусель1')
    other_link = models.CharField(max_length=150, db_index=True, verbose_name='link1',
    default='#')
    other2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Карусель2')
    other_link2 = models.CharField(max_length=150, db_index=True, verbose_name='link2',
    default='#')
    other3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Карусель3')
    other_link3 = models.CharField(max_length=150, db_index=True, verbose_name='link3',
    default='#')
    other4 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Карусель4')
    other_link4 = models.CharField(max_length=150, db_index=True, verbose_name='link4',
    default='#')
    other5 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='Карусель5')
    other_link5 = models.CharField(max_length=150, db_index=True, verbose_name='link5',
    default='#')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Про_нас'
        verbose_name = 'Про_нас'
        ordering = ['title',]


class AboutText(models.Model):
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

    simplepage = models.ForeignKey(SimplePage, on_delete=models.CASCADE,
                                related_name="text",
                                related_query_name="text",
                                verbose_name='Продукт')

    def __str__(self):
        return self.paragraph

    class Meta:
        verbose_name_plural = 'Текст'
        verbose_name = 'Текст'
