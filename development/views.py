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

def dev_group(request):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    paige_list_develop = Develop.objects.all().prefetch_related("text")

    context = {
    'bas_main': paige_list_bas,
    'develop': paige_list_develop,
    'current': None,
              }

    return render(request, 'development/develop.html', context)


@cache_page(60 * 15)  # 15 минут
def current_dev(request, dev_id):
    """
    получаем на выходе данные для шаблона:
    paragraph- название параграфа,
    content - сам текст параграфа,
    """

    paige_list_bas = ProductGroups.objects.all()
    current = Develop.objects.prefetch_related("text").get(pk=dev_id)

    kind = {
    'dev': True,
    'current_name': current.name
    }


    paige_current_ss = []
    for el in current.text.all():
        content = el.content or ""

        # Метка [img]
        if "[img]" in content and el.cover1:
            img_tag = f"<div class='text-block'><img src='{el.cover1.url}' alt='{el.paragraph}'></div>"
            content = content.replace("[img]", img_tag)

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
