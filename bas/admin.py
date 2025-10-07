from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.html import mark_safe
from django.utils.html import format_html
#
from .models import *
from django.db.models import Sum, Count
from django.contrib import messages
import re


admin.site.site_header = "Панель управления сайтом S&S"


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'created')
    list_filter = ('email',)
    search_fields = ['name','email',]
    date_hierarchy = 'created'


@admin.register(Price)
class PriceAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_descr', 'cash', 'groups')
    list_filter = ('groups',)
    search_fields = ['name','groups',]
    autocomplete_fields = ['groups']


@admin.register(PriceGroups)
class PriceGroupsAdmin(admin.ModelAdmin):
    list_display = ('title',)
    list_filter = ('title',)
    search_fields = ['title',]


class Text_Inline(admin.StackedInline):
    model = ElementsText
    extra = 0

@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_descr', 'cash', 'groups', 'get_html_photo')
    list_filter = ('groups',)
    search_fields = ['name','groups',]
    autocomplete_fields = ['groups', 'price']

    inlines = [
        Text_Inline,
    ]

    def get_html_photo(self, object):
        if object.cover1:
            return mark_safe(f"<img src='{object.cover1.url}' width=50>")

    get_html_photo.short_description = "Миниатюра"


@admin.register(ProductGroups)
class ProductGroupsAdmin(admin.ModelAdmin):
    list_display = ('title', 'descr',)
    list_filter = ('title','descr',)
    search_fields = ['title','descr',]
