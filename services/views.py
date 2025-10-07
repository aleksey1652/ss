from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect,HttpResponse
from django.urls import reverse
#from django.contrib import messages
#from django.utils import timezone
from django.utils.safestring import mark_safe
from django.views.decorators.cache import cache_page
from django.core.cache import cache

#from django.db.models import F, Q, Value, Func
#from django.db.models.functions import Coalesce, Concat

#import json
#import os,re

from .models import *
from bas.models import *


def service_list(request, kind_id):
    """ """
    # доработать список текста и возм рисунки

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")

    service_pack = Services.objects.filter(
    kind=kind_id #'Список_послуг'
    ).prefetch_related("text")

    paige_current = []
    for cur in service_pack:
        temp = {'name': cur.name, 'list_': []}
        if cur.text.all().exists():
            for el in cur.text.all():
                content = el.content or ""

                # Метка [img]
                if "[img]" in content and el.cover1:
                    img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
                    content = content.replace("[img]", img_tag)

                # Списки
                content = (
                    content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
                           .replace("[li]", "<li>").replace("[/li]", "</li>")
                )

                temp['list_'].append({
                    "paragraph": el.paragraph,
                    "content": mark_safe(content),
                })
            paige_current.append(temp)

    context = {
    'bas_main': paige_list_bas,
    #'hosting': paige_list_hosting,
    'services': service_pack,
    'current': paige_current,
    'current_name': '',
    'kind_id': kind_id,
              }

    return render(request, 'services/services.html', context)


def current_serv(request, serv_pk):
    """ """
    # доработать список текста и возм рисунки

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    #service_pack = Services.objects.filter(
    #kind='Список_послуг'
    #).prefetch_related("text")
    current_serv = Services.objects.filter(pk=serv_pk).prefetch_related("text")
    current_name = current_serv.first().name if current_serv.exists() else None
    kind_id = current_serv.first().kind if current_serv.exists() else None

    temp = {'name': current_name, 'list_': []}
    if current_serv.first().text.all().exists():
        for el in current_serv.first().text.all():
            content = el.content or ""

            # Метка [img]
            if "[img]" in content and el.cover1:
                img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
                content = content.replace("[img]", img_tag)

            # Списки
            content = (
                content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
                       .replace("[li]", "<li>").replace("[/li]", "</li>")
            )

            temp['list_'].append({
                "paragraph": el.paragraph,
                "content": mark_safe(content),
            })

    paige_current = [temp,]


    context = {
    'bas_main': paige_list_bas,
    'services': current_serv,
    'current': paige_current,
    'current_name': current_name,
    'color': True,
    'kind_id': kind_id,
              }

    return render(request, 'services/services.html', context)


def advantages(request):
    """ Переваги"""
    # доработать список текста и возм рисунки

    kind = {
    'serv': True,
    }

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    service_pack = Services.objects.filter(
    kind='Переваги'
    ).prefetch_related("text")
    current = service_pack.last().text.all() if service_pack.exists() else []

    paige_current = []
    if service_pack.last().text.all().exists():
        for el in service_pack.last().text.all():
            content = el.content or ""

            # Метка [img]
            if "[img]" in content and el.cover1:
                img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
                content = content.replace("[img]", img_tag)

            # Списки
            content = (
                content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
                       .replace("[li]", "<li>").replace("[/li]", "</li>")
            )

            paige_current.append({
                "paragraph": el.paragraph,
                "content": mark_safe(content),
            })

    context = {
    'bas_main': paige_list_bas,
    'current': paige_current, # раньше было service_pack.last().text.all(),
    'kind': kind,
    #'group_id': 1,
              }

    return render(request, 'bas/products_text.html', context)

dict_price = {
'itc': ItcPrice.objects.all(),
'itc_loyality': ItcPriceLoyality.objects.all(),
'tech_support': PriceTechSupport.objects.all(),
'buh': PriceBuh.objects.all(),
'rdi': PriceRdIService.objects.all(),
'fredo': PriceFredo.objects.all(),
'fredo_adv': PriceFredoAdv.objects.all(),
'audit': PriceAuditConsult.objects.all(),
'pactum': PricePactum.objects.all(),
'cloud': PriceCloud.objects.all(),
'galus': ItcPriceGaluseviy.objects.all(),
}


dict_tuple = (
{'name': 'Всі прайси',
'id_tab': 'all'},
{'name': 'Роздрібні ціни на ІТС',
'id_tab': 'itc'},
{'name': "Роздрібна ціна доступу до пакету онлайн-сервісів ІТС ПРОФ за\
програмою лояльності, грн, з ПДВ 20",
'id_tab': 'itc_loyality'},
{'name': 'Роздрібні ціни на доступ до пакету онлайн-сервісів Тех.підтримка',
'id_tab': 'tech_support'},
{'name': 'Роздрібні ціни на доступ до пакету онлайн-сервісів Бухгалтерський',
'id_tab': 'buh'},
{'name': 'Роздрібні ціни на онлайн-сервіс RDI Service',
'id_tab': 'rdi'},
{'name': 'Роздрібні ціни на онлайн-сервіси FREDO',
'id_tab': 'fredo'},
{'name': 'Роздрібні ціни на додаткові опції FREDO',
'id_tab': 'fredo_adv'},
{'name': 'Роздрібні ціни на доступ до пакетів онлайн-сервісу Консультації аудиторів',
'id_tab': 'audit'},
{'name': 'Роздрібні ціни на доступ до пакетів онлайн-сервісу Пактум.Контрагент',
'id_tab': 'pactum'},
{'name': 'Роздрібні ціни на доступ до пакетів онлайн-сервісу Хмаринка',
'id_tab': 'cloud'},
{'name': 'Роздрібні ціни на доступ до пакетів онлайн-сервісів ІТС Галузевий',
'id_tab': 'galus'},
)


def price_itc(request):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")

    context = {
    'bas_main': paige_list_bas,
    'dict_tuple': dict_tuple,
    'itc': None, #dict_price['itc'],
    'current_table': '',
              }

    return render(request, 'services/html_tables.html', context)


def current_table(request, key_table):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")


    try:
        current_table = dict_price[key_table]
        table_name = current_table.first().descr if current_table.exists() else ''
        dict_ = (
        {'name': 'Всі прайси',
        'id_tab': 'all'},
        {'name': table_name,
        'id_tab': key_table,
        'color': True},
        )
        context = {
        'bas_main': paige_list_bas,
        'dict_tuple': dict_,
        key_table: current_table,
        'current_table': table_name,
                  }
    except KeyError:
        context = {
        'bas_main': paige_list_bas,
        'dict_tuple': dict_tuple,
        key_table: None,
        'current_table': '',
                  }

    return render(request, 'services/html_tables.html', context)


def our_services(request):
    """ """

    pass

    #return render(request, 'services/html_tables.html', context)
