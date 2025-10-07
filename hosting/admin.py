from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
#from django.utils.html import mark_safe
#from django.utils.html import format_html
#
from .models import *
#from django.db.models import Sum, Count
#from django.contrib import messages
#import re


@admin.register(HostingPrice)
class HostingPriceAdmin(admin.ModelAdmin):
    list_display = ('title', 'one', 'two', 'three', 'four', 'five', 'ten', 'only_title', 'package')
    list_filter = ('only_title', 'package')
    search_fields = ['title',]


class Text_Inline(admin.StackedInline):
    model = PackageText
    extra = 0

@admin.register(TariffPackage)
class TariffPackageAdmin(admin.ModelAdmin):
    list_display = ('title', 'only_text')
    list_filter = ('only_text',)
    search_fields = ['title',]

    inlines = [
        Text_Inline,
    ]
