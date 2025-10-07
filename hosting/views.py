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

def ss_hosting(request):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    paige_list_hosting = TariffPackage.objects.all().prefetch_related("tags")

    context = {
    'bas_main': paige_list_bas,
    'hosting': paige_list_hosting,
    'current': None,
              }

    return render(request, 'hosting/hosting_price.html', context)

#
def hosting_pack(request, pack_id):
    """ """

    current = TariffPackage.objects.prefetch_related("tags").get(pk=pack_id)
    main_hosting = current.tags.filter(main=True)
    advanced_hosting = current.tags.filter(advanced=True)
    only_title = current.tags.filter(only_title=True)

    current_name = current.title

    dict_current = {
    'main_hosting': main_hosting,
    'advanced_hosting': advanced_hosting,
    'only_title': only_title,
    }

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    paige_list_hosting = TariffPackage.objects.filter(pk=pack_id
    ).prefetch_related("tags")

    context = {
    'bas_main': paige_list_bas,
    'hosting': paige_list_hosting,
    'current': dict_current,
    'current_name': current_name,
    'color': True,
              }

    return render(request, 'hosting/hosting_price.html', context)

@cache_page(60 * 15)  # 15 минут
def ss_hosting_text(request, pack_id):
    """
    получаем на выходе данные для шаблона:
    paragraph- название параграфа,
    content - сам текст параграфа,
    """

    kind = {
    'ss': True,
    }

    paige_list_bas = ProductGroups.objects.all()
    current = TariffPackage.objects.prefetch_related("tags").get(pk=pack_id)


    paige_current_ss = []
    for el in current.text.all():
        content = el.content or ""

        # Списки
        content = content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
        content = content.replace("[li]", "<li>").replace("[/li]", "</li>")

        paige_current_ss.append({
            "paragraph": el.paragraph,
            "content": mark_safe(content),
        })

    context = {
    'bas_main': paige_list_bas,
    'current': paige_current_ss,
    'kind': kind,
              }

    return render(request, 'bas/products_text.html', context)
