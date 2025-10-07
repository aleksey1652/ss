from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect,HttpResponse
from django.urls import reverse
#from django.contrib import messages
#from django.utils import timezone
from django.utils.safestring import mark_safe
from django.views.decorators.cache import cache_page
from django.core.cache import cache

from .models import *
from bas.models import *


def kbs_pructs(request):
    """ """

    paige_list_bas = ProductGroups.objects.all().prefetch_related("tags")
    paige_kbs = KbsProduct.objects.all().prefetch_related("text")
    current_name = paige_kbs.first().name if paige_kbs.exists() else None

    context = {
    'bas_main': paige_list_bas,
    'kbs_prod': paige_kbs,
    'current_name': current_name,
              }

    return render(request, 'kbs/kbs_tab.html', context)

#
@cache_page(60 * 15)  # 15 минут
def kbs_text(request, kb_id):
    """
    получаем на выходе данные для шаблона:
    paragraph- название параграфа,
    content - сам текст параграфа,
    """

    kind = {
    'kbs': True,
    }

    paige_list_bas = ProductGroups.objects.all()
    current = KbsProduct.objects.prefetch_related("text").get(pk=kb_id)
    current_name = current.name


    paige_current_kbs = []
    for el in current.text.all():
        content = el.content or ""

        # Списки
        content = content.replace("[ul]", "<ul>").replace("[/ul]", "</ul>")
        content = content.replace("[li]", "<li>").replace("[/li]", "</li>")

        paige_current_kbs.append({
            "paragraph": el.paragraph,
            "content": mark_safe(content),
        })

    context = {
    'bas_main': paige_list_bas,
    'current': paige_current_kbs,
    'current_name': current_name,
    'kind': kind,
              }

    return render(request, 'bas/products_text.html', context)
