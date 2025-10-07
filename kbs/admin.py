from django.contrib import admin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
#
from .models import *


class Text_Inline(admin.StackedInline):
    model = KbsProductText
    extra = 0

@admin.register(KbsProduct)
class KbsProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'cash',)
    search_fields = ['name',]

    inlines = [
        Text_Inline,
    ]


