from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect,HttpResponse
from django.urls import reverse
from django.contrib import messages
#from django.utils import timezone
from django.utils.safestring import mark_safe
from django.utils.html import format_html
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
#from django.db.models import F, Q, Value, Func
#from django.db.models.functions import Coalesce, Concat

#import json
#import os,re
from .forms import ContactForm

from .models import *
from aboutus.models import SimplePage


def main_page(request):
    """ основная страница """

    bas_main = ProductGroups.objects.all().prefetch_related("tags")

    simple = SimplePage.objects.filter(kind='Про_нас')

    paige_us_text = []
    if simple.exists() and simple.last().text.all().exists():
        for el in simple.last().text.all():
            content = el.content or ""

            if "[img]" in content and el.cover1:
                img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
                content = content.replace("[img]", img_tag)

            # Списки
            content = content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
            content = content.replace("[li]", "<li>").replace("[/li]", "</li>")

            paige_us_text.append({
                "paragraph": el.paragraph,
                "content": mark_safe(content),
            })

    context = {
    'bas_main': bas_main,
    'us_text': paige_us_text,
    #'contacts': contacts_us_text,
              }

    return render(request, 'bas/base.html', context)


def bas_price(request):
    """ вывод групп прайса и самих эл прайса """

    bas_main = ProductGroups.objects.all().prefetch_related("tags")
    paige_list_bas = PriceGroups.objects.all(
    ).prefetch_related("tags") # из категорий потом tags.all достаем
    # (смотри бд)

    kind = {
    'price': True,
    'product': False,
    }

    context = {
    'bas_main': bas_main,
    'bas': paige_list_bas, # для левой таблицы категорий ( все PriceGroups)
    'current': paige_list_bas, # для правой таб категорий и эл-ов прайса Price
    # current - текущая категория пока не выбрана, поэтому все
    'kind': kind,
              }

    return render(request, 'bas/html_price.html', context)


def bas_groupprice_current(request, group_id):
    """ вывод текущей (выбранной)группы прайса и самих эл прайса этой группы/категории"""

    #paige_list_bas = PriceGroups.objects.all()
    bas_main = ProductGroups.objects.all().prefetch_related("tags")
    paige_current_bas = PriceGroups.objects.filter(pk=group_id).prefetch_related("tags")
    group_name = paige_current_bas.first(
    ).title if paige_current_bas.exists() else None

    # пробуем достать категории из кеша
    paige_list_bas = cache.get("pricegroups_all")
    if paige_list_bas is None:
        paige_list_bas = list(PriceGroups.objects.all())  # делаем list() чтобы
        # объект QuerySet был сериализуемый
        cache.set("pricegroups_all", paige_list_bas, 60*15)  # кешируем на 15 минут

    kind = {
    'price': True,
    'product': False,
    'group_name': group_name,
    }

    context = {
    'bas_main': bas_main,
    'bas': paige_current_bas, # для левой таблицы категорий, только выбр-я
    'current': paige_current_bas, # для правой таб категорий и эл-ов прайса Price
    'kind': kind,
    'color': True,
              }

    return render(request, 'bas/html_price.html', context)


def bas_products(request):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")

    kind = {
    'price': False,
    'product': True,
    }

    context = {
    'bas_main': paige_list_bas,
    'bas': paige_list_bas,
    'current': paige_list_bas,
    'kind': kind,
              }

    return render(request, 'bas/html_price.html', context)


def bas_products_current(request, group_id):
    """ """

    #paige_list_bas = ProductGroups.objects.all()
    paige_current_bas = ProductGroups.objects.filter(pk=group_id).prefetch_related("tags")
    group_name = paige_current_bas.first(
    ).title if paige_current_bas.exists() else None

    # пробуем достать категории из кеша
    paige_list_bas = cache.get("productgroups_all")
    if paige_list_bas is None:
        paige_list_bas = list(ProductGroups.objects.all())  # делаем list() чтобы
        # объект QuerySet был сериализуемый
        cache.set("productgroups_all", paige_list_bas, 60*15)  # кешируем на 15 минут

    kind = {
    'price': False,
    'product': True,
    'group_name': group_name,
    }

    context = {
    'bas_main': paige_list_bas,
    'bas': paige_current_bas,
    'current': paige_current_bas,
    'kind': kind,
    'color': True,
              }

    return render(request, 'bas/html_price.html', context)

@cache_page(60 * 15)  # 15 минут
def bas_products_text(request, prod_id, group_id):
    """
    получаем на выходе данные для шаблона:
    paragraph- название параграфа,
    content - сам текст параграфа,
    cover1 - фото подключаемое в админке для текста (место для фото в шаблоне всегда разное,
    нужно придумать метку внутри текста)
    """


    # кешируем список групп
    paige_list_bas = cache.get("productgroups_all")
    if paige_list_bas is None:
        paige_list_bas = list(ProductGroups.objects.all())
        cache.set("productgroups_all", paige_list_bas, 60 * 15)

    # сразу подтягиваем связанные тексты
    current_product = (
        Products.objects
        .prefetch_related("text")
        .get(pk=prod_id)
    ) # выбранный Products из таблицы
    # шаблона 'bas/html_price.html'
    #paige_current_bas = current_product.text.all()

    paige_current_bas = ProductGroups.objects.get(pk=group_id)
    group_name = paige_current_bas.title

    prod_name = current_product.name

    kind = {
    'price': False,
    'product': True,
    'group_name': group_name,
    'group_id': group_id,
    'prod_name': prod_name,
    }

    paige_current_bas = []
    for el in current_product.text.all():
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

        paige_current_bas.append({
            "paragraph": el.paragraph,
            "content": mark_safe(content),
        })

    context = {
    'bas_main': paige_list_bas,
    'bas': paige_list_bas,
    'current': paige_current_bas,
    'kind': kind,
              }

    return render(request, 'bas/products_text.html', context)


def modal_form(request):
    if request.method == "POST":
        contact_new = Contact.objects.create(
        name=request.POST['name'],
        phone=request.POST['phone'],
        email=request.POST['email'],
        message=request.POST['message'],
        )
        messages.success(request,f'Ваше повiдомлення надiслано')
        return  HttpResponseRedirect(reverse('main_page'))
    else:
        form = ContactForm()

    return render(request, "form.html", {"form": form})
