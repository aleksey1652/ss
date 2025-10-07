from django.db import models



class ServiceGroups(models.Model):
    title = models.CharField(max_length=50, db_index=True, verbose_name='Имя раздела',
    default='Раздел',)
    descr = models.CharField(null=True, blank=True,max_length=300,
    db_index=True, verbose_name='Описание')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Списки_послуг'
        verbose_name = 'Список_послуг'


class Services(models.Model):

    CHOISE = (
        ('Список_послуг', 'Список_послуг'),
        ('Переваги', 'Переваги'),
        ('Нашi послуги', 'Нашi послуги'),
    )

    name = models.CharField(max_length=50, db_index=True, verbose_name='Название',
    null=True, blank=True)
    short_descr = models.TextField(null=True, blank=True,
    db_index=True, verbose_name='Коротко')
    cash = models.PositiveIntegerField(db_index=True, verbose_name='Цена', default=0)
    kind = models.CharField(max_length=50, db_index=True, verbose_name='Вид',
    choices=CHOISE, default='Список_послуг')
    cover1 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото1')
    cover2 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото2')
    cover3 = models.ImageField(null=True, blank=True, max_length=300,
    verbose_name='фото3')
    url = models.URLField(null=True, blank=True, max_length=300, verbose_name='URL')

    groups = models.ForeignKey( ServiceGroups, on_delete=models.CASCADE,
                                related_name="tags",
                                related_query_name="tags",
                                verbose_name='Раздел',
                                null=True, blank=True
                                )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Послуги'
        verbose_name = 'Послуга'


class ServicesText(models.Model):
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

    products = models.ForeignKey(   Services, on_delete=models.CASCADE,
                                    related_name="text",
                                    related_query_name="text",
                                    verbose_name='Послуга')

    def __str__(self):
        return self.paragraph

    class Meta:
        verbose_name_plural = 'Текст'
        verbose_name = 'Текст'

#
class ItcPrice(models.Model):
    """ Роздрібні ціни на ІТС """

    CHOISE = (
        ('Доступ до пакету онлайн-сервісів за тарифом "ІТС ПРОФ"',
        'Доступ до пакету онлайн-сервісів за тарифом "ІТС ПРОФ"'),
        ('Доступ до пакету онлайн-сервісів за тарифом "ІТС ТЕХНО"',
        'Доступ до пакету онлайн-сервісів за тарифом "ІТС ТЕХНО"'),
        ('"ІТС для віддаленого офісу" на 12 міс. (залежно від кількості дозволів)',
        '"ІТС для віддаленого офісу" на 12 міс. (залежно від кількості дозволів)'),
        ('Апгрейд з "ІТС ТЕХНО" на "ІТС ПРОФ"',
        'Апгрейд з "ІТС ТЕХНО" на "ІТС ПРОФ"'),
        ('Доступ до пакету онлайн-сервісів за тарифом "ІТС Ретро"',
        'Доступ до пакету онлайн-сервісів за тарифом "ІТС Ретро"'),
        ('"ІТС Ретро для віддаленого офісу" на 12 міс. (залежно від кількості дозволів)',
        '"ІТС Ретро для віддаленого офісу" на 12 міс. (залежно від кількості дозволів)'),
    )

    name = models.CharField(max_length=150, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів',
    choices=CHOISE, default='Доступ до пакету онлайн-сервісів за тарифом "ІТС ПРОФ"')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на ІТС')
    contract = models.CharField(max_length=100, db_index=True,
    verbose_name='Строк контракту', default='1 міс')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return f'{self.name}; {self.contract}'

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на ІТС'
        verbose_name = 'Роздрібні ціни на ІТС'


class ItcPriceLoyality(models.Model):
    """
    Роздрібна ціна доступу до пакету онлайн-сервісів ІТС ПРОФ за програмою
    лояльності, грн, з ПДВ 20%
    """

    CHOISE = (
        ('"ІТС ПРОФ" на 12 місяців', '"ІТС ПРОФ" на 12 місяців'),
        ('"ІТС ПРОФ" на 6 місяців', '"ІТС ПРОФ" на 6 місяців'),
        ('"ІТС ПРОФ" на 3 місяців', '"ІТС ПРОФ" на 3 місяців'),
        ('"ІТС ПРОФ" на 1 місяців', '"ІТС ПРОФ" на 1 місяців'),
    )

    name = models.CharField(max_length=100, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів',
    choices=CHOISE, default='"ІТС ПРОФ" на 12 місяців')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібна ціна доступу до пакету онлайн-сервісів ІТС ПРОФ\
    за програмою лояльності, грн, з ПДВ 20%')
    cash1 = models.PositiveIntegerField(db_index=True,
    verbose_name='24, 12 міс.або пільговий 8+4', default=0)
    cash2 = models.PositiveIntegerField(db_index=True,
    verbose_name='6 міс.', default=0)
    cash3 = models.PositiveIntegerField(db_index=True,
    verbose_name='3 міс.(у т.ч. пільговий)', default=0)
    cash4 = models.PositiveIntegerField(db_index=True,
    verbose_name='1 міс.', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на ІТС ПРОФ за програмою лояльності'
        verbose_name = 'Роздрібні ціни на ІТС ПРОФ за програмою лояльності'


class PriceTechSupport(models.Model):
    """ Роздрібні ціни на доступ до пакету онлайн-сервісів Тех.підтримка """

    name = models.CharField(max_length=100, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів',
    default='Доступ до пакету онлайн-сервісів "Тех.підтримка" на 12 міс.')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакету онлайн-сервісів Тех.підтримка')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на Тех.підтримку'
        verbose_name = 'Роздрібні ціни на Тех.підтримку'


class PriceBuh(models.Model):
    """Роздрібні ціни на доступ до пакету онлайн-сервісів Бухгалтерський """

    name = models.CharField(max_length=100, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів',
    default='Доступ до пакету онлайн-сервісів "Бухгалтерський" на 12 міс.')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакету онлайн-сервісів Бухгалтерський')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на Бухгалтерську'
        verbose_name = 'Роздрібні ціни на Бухгалтерську'


class PriceRdIService(models.Model):
    """ Роздрібні ціни на онлайн-сервіс RDI Service """

    CHOISE = (
        ('Доступ до онлайн-сервісу "RDI Service" на 12 міс',
         'Доступ до онлайн-сервісу "RDI Service" на 12 міс'),
        ('Доступ до онлайн-сервісу "RDI Service" на 3 міс. для користувачів базових версій',
        'Доступ до онлайн-сервісу "RDI Service" на 3 міс. для користувачів базових версій'),
    )

    name = models.CharField(max_length=150, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів', choices=CHOISE,
    default='Доступ до онлайн-сервісу "RDI Service" на 12 міс')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на онлайн-сервіс RDI Service')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на RDI Service'
        verbose_name = 'Роздрібні ціни на RDI Service'


class PriceFredo(models.Model):
    """ Роздрібні ціни на онлайн-сервіси FREDO """

    CHOISE = (
        ('Доступ до пакету онлайн-сервісу "FREDO" для юр. особи на 12міс',
        'Доступ до пакету онлайн-сервісу "FREDO" для юр. особи на 12міс'),
        ('Доступ до пакету онлайн-сервісів "FREDO" для юр. особи\
        (додаткове підключення) на 1 міс',
        'Доступ до пакету онлайн-сервісів "FREDO" для юр. особи\
        (додаткове підключення) на 1 міс'),
        ('Доступ до пакету онлайн-сервісів "FREDO" для ФОП на ССО на 12 міс',
        'Доступ до пакету онлайн-сервісів "FREDO" для ФОП на ССО на 12 міс'),
        ('Доступ до пакету онлайн-сервісів "FREDO" для ФОП на\
        ССО (додаткове підключення) на 1 міс',
        'Доступ до пакету онлайн-сервісів "FREDO" для ФОП на\
        ССО (додаткове підключення) на 1 міс'),
        ('Доступ до онлайн-сервісу "FREDO Звіт" для юр. особи\
        (додаткове підключення) на 1 міс',
        'Доступ до онлайн-сервісу "FREDO Звіт" для юр. особи\
        (додаткове підключення) на 1 міс'),
        ('Доступ до онлайн-сервісу "FREDO Звіт" для ФОП на\
        ССО (додаткове підключення) на 1 міс',
        'Доступ до онлайн-сервісу "FREDO Звіт" для ФОП на\
        ССО (додаткове підключення) на 1 міс'),
        ('Доступ до онлайн-сервісу "FREDO ДокМен" (додаткове підключення) на 1 міс',
        'Доступ до онлайн-сервісу "FREDO ДокМен" (додаткове підключення) на 1 міс'),
    )

    name = models.CharField(max_length=200, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів', choices=CHOISE,
    default='Доступ до пакету онлайн-сервісу "FREDO" для юр. особи на 12міс')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на онлайн-сервіси FREDO')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на FREDO'
        verbose_name = 'Роздрібні ціни на FREDO'


class PriceFredoAdv(models.Model):
    """ Роздрібні ціни на додаткові опції FREDO """

    CHOISE = (
        ('Оновлення програмної продукції "FREDO" до мережевої\
        версії (разовий платіж для кожного підприємства)',
        'Оновлення програмної продукції "FREDO" до мережевої\
        версії (разовий платіж для кожного підприємства)'),
        ('Модуль "Звітність до НБУ для небанківських установ"',
        'Модуль "Звітність до НБУ для небанківських установ"'),
    )

    name = models.CharField(max_length=200, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів', choices=CHOISE,
    default='Оновлення програмної продукції "FREDO" до мережевої\
    версії (разовий платіж для кожного підприємства)')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на додаткові опції FREDO')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на додаткові опції FREDO'
        verbose_name = 'Роздрібні ціни на додаткові опції FREDO'


class PriceAuditConsult(models.Model):
    """ Роздрібні ціни на доступ до пакетів онлайн-сервісу Консультації аудиторів """

    name = models.CharField(max_length=100, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів',
    default='Інформаційно-консультаційна послуга "Консультація аудитора"')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакетів онлайн-сервісу Консультації аудиторів')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на Консультації аудиторів'
        verbose_name = 'Роздрібні ціни на Консультації аудиторів'


class PricePactum(models.Model):
    """ Роздрібні ціни на доступ до пакетів онлайн-сервісу Пактум.Контрагент """

    CHOISE = (
        ('Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-2200 на 12 міс',
        'Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-2200 на 12 міс'),
        ('Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-1200 на 6 міс',
        'Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-1200 на 6 міс'),
        ('Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-300 на 3 міс',
        'Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-300 на 3 міс'),
        ('Доступ до пакету онлайн-сервісу Пактум.Контрагент для демонстрації\
        можливостей онлайн-сервісу (демо-пінкод діє 14 днів з дати активації\
        або до моменту списання з балансу 5 карток)',
        'Доступ до пакету онлайн-сервісу Пактум.Контрагент для демонстрації\
        можливостей онлайн-сервісу (демо-пінкод діє 14 днів з дати активації\
        або до моменту списання з балансу 5 карток)')
    )

    name = models.CharField(max_length=250, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів', choices=CHOISE,
    default='Доступ до пакету онлайн-сервісу Пактум.Контрагент Бізнес-2200 на 12 міс')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакетів онлайн-сервісу Пактум.Контрагент')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на Пактум.Контрагент'
        verbose_name = 'Роздрібні ціни на Пактум.Контрагент'


class PriceCloud(models.Model):
    """ Роздрібні ціни на доступ до пакетів онлайн-сервісу Хмаринка """

    CHOISE = (
        ('Доступ до пакету онлайн-сервісу "Хмаринка". Тариф DEMO на 1 місяць',
        'Доступ до пакету онлайн-сервісу "Хмаринка". Тариф DEMO на 1 місяць'),
        ('Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 1 місяць',
        'Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 1 місяць'),
        ('Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 6 місяців',
        'Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 6 місяців'),
        ('Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 12 місяців',
        'Доступ до пакету онлайн-сервісу "Хмаринка". Тариф Small на 12 місяців'),
        ('Опція тарифу Small онлайн-сервісу "Хмаринка". Додатковий сеанс на 1 місяць',
        'Опція тарифу Small онлайн-сервісу "Хмаринка". Додатковий сеанс на 1 місяць'),
        ('Опція тарифу Small онлайн-сервісу "Хмаринка". Додаткова інтернет-програма на 1 місяць',
        'Опція тарифу Small онлайн-сервісу "Хмаринка". Додаткова інтернет-програма на 1 місяць'),
    )

    name = models.CharField(max_length=150, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів', choices=CHOISE,
    default='Доступ до пакету онлайн-сервісу "Хмаринка". Тариф DEMO на 1 місяць')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакетів онлайн-сервісу Хмаринка')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на Хмаринка'
        verbose_name = 'Роздрібні ціни на Хмаринка'


class ItcPriceGaluseviy(models.Model):
    """ Роздрібні ціни на доступ до пакетів онлайн-сервісів ІТС Галузевий """

    CHOISE = (
        ('Доступ до пакету онлайн-сервісів "ІТС Галузевий" 1-ї категорії',
        'Доступ до пакету онлайн-сервісів "ІТС Галузевий" 1-ї категорії'),
        ('Доступ до пакету онлайн-сервісів "ІТС Галузевий" 2-ї категорії',
        'Доступ до пакету онлайн-сервісів "ІТС Галузевий" 2-ї категорії'),
        ('Доступ до пакету онлайн-сервісів "ІТС Галузевий" 3-ї категорії',
        'Доступ до пакету онлайн-сервісів "ІТС Галузевий" 3-ї категорії'),
        ('Доступ до пакету онлайн-сервісів "ІТС Галузевий" 4-ї категорії',
        'Доступ до пакету онлайн-сервісів "ІТС Галузевий" 4-ї категорії'),
    )

    name = models.CharField(max_length=150, db_index=True,
    verbose_name='Вид доступу до онлайн-сервісів "ІТС Галузевий"',
    choices=CHOISE, default='Доступ до пакету\
    онлайн-сервісів "ІТС Галузевий" 1-ї категорії')
    descr = models.CharField(max_length=300, db_index=True,
    verbose_name='Опис',
    default='Роздрібні ціни на доступ до пакетів онлайн-сервісів ІТС Галузевий')
    contract = models.CharField(max_length=100, db_index=True,
    verbose_name='Строк контракту', default='1 міс')
    cash = models.PositiveIntegerField(db_index=True,
    verbose_name='Роздрібна ціна, грн, з ПДВ 20', default=0)

    def __str__(self):
        return f'{self.name}; {self.contract}'

    class Meta:
        verbose_name_plural = 'Роздрібні ціни на ІТС Галузевий'
        verbose_name = 'Роздрібні ціни на ІТС Галузевий'
